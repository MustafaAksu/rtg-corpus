#!/usr/bin/env python3
"""SESSION K5 B: one immutable 2640-row, no-split candidate pass; no adoption."""
import argparse
import base64
import contextlib
import hashlib
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import types
import zipfile

N = 2640
CUT = '43c07ebe6ffb9ee2b7706189d7465e0aaef847cf'
ROOT = 'evidence/dyad/open20-an/cpp-review/'
A_DIR = ROOT+'k5-contraction-proposal-v1/'
A_SHA = '014c78811a9d111049976c5f08f1b2c64bc203cd2c0a99a637fb3c35d7ae89b6'
A_LEDGER_SHA = 'aa07a7300f0a482b3cd78b9b786b6180062640c8151d53b0aa59bbe65c0e2125'
A_DRIVER_SHA = 'd2372d6b3875ed3621c4ccc8ae02bb97aad2e061d6c8f6961e120ec8740dbe6d'
A_LIB_SHA = 'a160dd01a8cef720efc5199124f7fe29d628f4738003c58a0ccb64f1dbfe5725'
B_DRIVER_SHA = '786bc3a35dd61e6847520aa28165c9fda93f8c1ed2f8d481a939dc1094646e2b'
B_LIB_SHA = 'd86d7b867288379f3ea462626b03fa85be5462ca4eb3ab4b6ff67d709ff41c4d'
POP_SHA = '44dd224a7b05402364a4e5c8359aba23cad8efab0aa555b025eee77ae10d8d83'
POP_HULL = 3714523421042452277742559632711178737172657526167195841067591670835648596
S = 1 << 256
SCOPE = 'SESSION_CONDITIONAL_PROPOSAL_ONLY_NO_EXCLUSION_NO_STAGE_INPUT'


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def pinned(raw, digest, name):
    need(sha(raw)==digest, 'SHA-256 mismatch: '+name)
    return raw


def patch(raw, old, new):
    need(raw.count(old)==1, 'nonunique patch marker')
    return raw.replace(old,new)


def load(name, raw):
    mod=types.ModuleType(name)
    exec(compile(raw,name+'.py','exec'),mod.__dict__)
    return mod


def get(repo,ref,path):
    return subprocess.check_output(['git','-C',str(repo),'show',f'{ref}:{path}'])


def lines(raw):
    need(raw.endswith(b'\n') and b'\r' not in raw,'LF record grammar')
    return raw[:-1].decode('ascii').split('\n')


def encode(obj):
    return (json.dumps(obj,sort_keys=True,separators=(',',':'),ensure_ascii=True)+'\n').encode('ascii')


def box_hull(boxes):
    if not boxes:
        return None
    h=[min(b[0] for b in boxes),max(b[1] for b in boxes),min(b[2] for b in boxes),max(b[3] for b in boxes)]
    x,y=(h[0]+h[1])//2,(h[2]+h[3])//2
    return {'bbox_256':h,'L1_radius_256':max(x-h[0],h[1]-x)+max(y-h[2],h[3]-y)}


def proposal(q, centre=None, radius=None):
    need(len(q)==4 and q[0]<=q[1] and q[2]<=q[3],'input rectangle')
    if centre is None:
        return {'state':'UNRESOLVED_KEEP_ORIGINAL','intersection_256':None,'candidate_256':list(q)}
    need(radius is not None and radius>=0,'radius')
    x,y=centre
    hit=[max(q[0],x-radius),min(q[1],x+radius),max(q[2],y-radius),min(q[3],y+radius)]
    if hit[0]>hit[1] or hit[2]>hit[3]:
        return {'state':'CONDITIONALLY_EMPTY_NOT_APPLIED','intersection_256':None,'candidate_256':None}
    return {'state':'CONDITIONAL_INTERSECTION_NOT_APPLIED','intersection_256':hit,'candidate_256':hit}


def prepare(repo):
    """Only pinned-source extraction and arithmetic checks, no orbit evaluation."""
    ag=pinned(get(repo,CUT,A_DIR+'geometry_a.py'),A_SHA,'A helper')
    A=load('frozen_a',ag)
    sources={k:pinned(get(repo,A.CUT,A.DIR+k),v,k) for k,v in A.PINS.items()}
    Q=load('frozen_sample',sources['run_sample.py'])
    Q.unit_tests();A.selftest()
    population=pinned(get(repo,Q.POP,Q.FRONTIER),POP_SHA,'population')
    sample,selection=Q.select(population) # checks exact population size, hash and blob
    need(sample==sources['sample.tsv'] and selection==sources['selection.tsv'],'sample freeze mismatch')
    pop=Q.read_rows(population,N); boxes=[r['line'].decode('ascii').rstrip('\n').split(' ') for r in pop]
    need(box_hull([list(map(int,b[2:])) for b in boxes])['L1_radius_256']==POP_HULL,'population hull pin')
    a_ledger=pinned(get(repo,CUT,A_DIR+'geometry-a-owner-run-cld/geometry.tsv'),A_LEDGER_SHA,'A ledger')
    al,ol,sl=lines(a_ledger),lines(sources['owner-run-cld/sample_ledger.tsv']),lines(sample)
    need(len(al)==len(ol)==len(sl)==56 and al[0]==A.OLD+' '+A.EXTRA and ol[0]==A.OLD,'A shapes')
    ids={b[0]:i for i,b in enumerate(boxes)};anchors={}
    for i in range(55):
        b=sl[i+1].split(' '); j=ids[b[0]]
        need(b==boxes[j] and j not in anchors,'A population join')
        Q.validate_line(ol[i+1],i,Q.read_rows(Q.HEADER+sample.splitlines(keepends=True)[i+1],1)[0])
        A.validate(al[i+1],ol[i+1],b)
        anchors[j]=str(j)+' '+al[i+1].split(' ',1)[1]
    need(len(anchors)==55,'anchor count')
    driver=pinned(A.instrument(sources['jet2_sample_driver.cpp']),A_DRIVER_SHA,'A driver')
    for old,new in [(b'i>=55)',b'i>=2640)'),(b'selector must be canonical 0..54',b'selector must be canonical 0..2639'),(b'Usage: jet2_sample TRANSFER SAMPLE55 INDEX',b'Usage: jet2_b TRANSFER FRONTIER2640 INDEX')]:
        driver=patch(driver,old,new)
    pinned(driver,B_DRIVER_SHA,'B driver')
    raw=pinned(get(repo,Q.PACKAGE_COMMIT,Q.PACKAGE_PATH),Q.PACKAGE_SHA,'jet2 ZIP')
    need(Q.blob(raw)==Q.PACKAGE_BLOB,'jet2 blob')
    prefix='DYAD_CPP_JET2_FOUR_BOX_20261204/'
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist();need(len(names)==len(set(names))==8,'ZIP member count')
        pins={}
        for line in lines(z.read(prefix+'SHA256SUMS.txt')):
            h,name=line.split(None,1);need(name not in pins,'duplicate manifest name');pins[name]=h
        need(len(pins)==7 and set(names)=={prefix+'SHA256SUMS.txt',*(prefix+n for n in pins)},'ZIP manifest coverage')
        for name,h in pins.items():pinned(z.read(prefix+name),h,name)
        lib=pinned(Q.adapt(z.read(prefix+'jet2_probe.cpp')),A_LIB_SHA,'A library')
    lib=patch(lib,b'if(v.size()!=55)throw std::runtime_error("expected frozen 55 sample rows");',b'if(v.size()!=2640)throw std::runtime_error("expected frozen 2640 population rows");')
    pinned(lib,B_LIB_SHA,'B library')
    files={'input_frontier.tsv':population,'geometry_driver.cpp':driver,'jet2_library.cpp':lib,'frozen_geometry_a.py':ag,'frozen_run_sample.py':sources['run_sample.py'],'anchor_geometry.tsv':a_ledger}
    for name,pin,members in Q.ARCHIVES:
        raw=get(repo,Q.BASE,Q.ROOT+name+'.zip');need(Q.blob(raw)==pin,'archive blob '+name)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            for path,h in members.items():
                b=pinned(z.read(name+'/'+path),h,path);fn=Path(path).name
                need(fn not in files,'duplicate source destination');files[fn]=b
    files['transfer.txt']=pinned(get(repo,Q.BASE,Q.TRANSFER),Q.TRANSFER_SHA,'transfer')
    return A,Q,pop,boxes,anchors,files


def process(A,Q,pop,boxes,anchors,i,rc,stdout):
    """Reconstruct one proposal from raw subprocess result. No input mutation."""
    b=boxes[i];q=list(map(int,b[2:]));status=None;g=None;line=None;matched=False
    need(rc=='TIMEOUT' or (type(rc) is int and rc in (0,2)),'unexpected child exit; stop')
    if rc=='TIMEOUT':status='TIMEOUT'
    elif not stdout:status='MISSING_RESULT'
    else:
        ls=lines(stdout);need(len(ls)==1,'unexpected stdout; stop');line=ls[0]
        f=line.split(' ');need(len(f)>=4,'short result; stop')
        status=f[3];prefix=' '.join(f[:21])
        Q.validate_line(prefix,i,pop[i])
        if rc==0:
            need(status=='JET_VALID' and len(f)==41,'valid exit/status')
            g=A.validate(line,prefix,b)
            if i in anchors:
                need(line==anchors[i],'A anchor mismatch; stop');matched=True
        else:
            need(status in ('OLD_DOMAIN','JET_DOMAIN_FALLBACK') and len(f)==21,'unresolved exit/status')
    primary=proposal(q,g['centre'],g['R_new']) if g else proposal(q)
    ell2=proposal(q,g['centre'],g['R_ell2']) if g else proposal(q)
    if g:
        for result,diagnostic in [(primary,g['diagnostic_new']),(ell2,g['diagnostic_ell2'])]:
            need(result['intersection_256']==diagnostic['intersection_256'],'independent intersection mismatch')
        x,y=primary['candidate_256'],ell2['candidate_256']
        need(y is None or (x is not None and x[0]<=y[0]<=y[1]<=x[1] and x[2]<=y[2]<=y[3]<=x[3]),'variant nesting')
    else:
        need(primary['candidate_256']==q==ell2['candidate_256'],'unresolved must keep original')
    return {'index':i,'id':b[0],'input_256':q,'status':status,'A_anchor':i in anchors,'A_exact_match':matched,'primary':primary,'ell2_comparison':ell2,'scope':SCOPE},line if g else None


def summarize(rows, raw_sha, proposal_sha, geo_sha):
    need(len(rows)==N and [r['index'] for r in rows]==list(range(N)) and len({r['id'] for r in rows})==N,'incomplete or duplicate population')
    counts={s:sum(r['status']==s for r in rows) for s in ('JET_VALID','JET_DOMAIN_FALLBACK','OLD_DOMAIN','TIMEOUT','MISSING_RESULT')}
    need(sum(counts.values())==N,'unknown status')
    def variant(k):
        states={s:sum(r[k]['state']==s for r in rows) for s in ('CONDITIONALLY_EMPTY_NOT_APPLIED','CONDITIONAL_INTERSECTION_NOT_APPLIED','UNRESOLVED_KEEP_ORIGINAL')}
        need(sum(states.values())==N and states['UNRESOLVED_KEEP_ORIGINAL']==N-counts['JET_VALID'],'variant accounting')
        bs=[r[k]['candidate_256'] for r in rows if r[k]['candidate_256'] is not None]
        h=box_hull(bs);need(h is None or h['L1_radius_256']<=POP_HULL,'candidate hull expanded')
        return {'counts':states,'candidate_hull_only':h}
    primary,ell2=variant('primary'),variant('ell2_comparison')
    incident=primary['candidate_hull_only'] is None or ell2['candidate_hull_only'] is None
    state='INCONCLUSIVE_EMPTY_CONDITIONAL_PROPOSAL' if incident else ('COMPLETE_WITH_UNRESOLVED' if counts['JET_VALID']<N else 'COMPLETE_CONDITIONAL_PROPOSAL_ONLY')
    return {'scope':SCOPE,'state':state,'population':N,'counts':counts,'A_anchor_expected':55,'A_anchor_exact_matches':sum(r['A_exact_match'] for r in rows),'primary':primary,'ell2_comparison':ell2,'input_L1_radius_256':POP_HULL,'raw_jobs_sha256':raw_sha,'candidate_rows_sha256':proposal_sha,'valid_geometry_sha256':geo_sha,'operational_exclusions_applied':0,'next_stage_input_emitted':False,'requires_full_owner_replay_and_separate_PI_acceptance':True}


def selftest():
    q=[0,4,0,4]
    for centre,r,hit in [([2,2],3,q),([2,2],1,[1,3,1,3]),([6,2],2,[4,4,0,4]),([6,6],2,[4,4,4,4]),([7,2],2,None)]:
        need(proposal(q,centre,r)['candidate_256']==hit,'closed rectangle fixture')
    need(proposal(q)['candidate_256']==q and proposal(q)['state']=='UNRESOLVED_KEEP_ORIGINAL','unresolved fixture')
    need(box_hull([[0,4,0,4],[5,7,2,6]])=={'bbox_256':[0,7,0,6],'L1_radius_256':7},'hull fixture')
    need(box_hull([]) is None,'empty hull fixture')
    need(q==[0,4,0,4],'input mutated')
    for f in (lambda:proposal(q,[0,0],-1),lambda:proposal([4,0,0,4]),lambda:patch(b'aa',b'a',b'b'),lambda:pinned(b'x','bad','negative'),lambda:lines(b'no newline')):
        try:f()
        except RuntimeError:continue
        raise RuntimeError('negative fixture accepted')
    # Synthetic process tests isolate scheduling/retention from the frozen kernel.
    class MockQ:
        @staticmethod
        def validate_line(line,i,box):
            f=line.split(' ');need(f[:3]==[str(i),'toy','5'] and len(f)==21,'mock prefix')
    class MockA:
        OLD = "synthetic21"
        EXTRA = "synthetic20"
        @staticmethod
        def validate(line,expected,box):
            p=proposal(q,[2,2],2)['intersection_256'];e=proposal(q,[2,2],1)['intersection_256']
            return {'centre':[2,2],'R_new':2,'R_ell2':1,'diagnostic_new':{'intersection_256':p},'diagnostic_ell2':{'intersection_256':e}}
    pop=[{}];boxes=[['toy','1','0','4','0','4']]
    prefix='0 toy 5 JET_VALID '+' '.join(['0']*17);valid=prefix+' '+' '.join(['0']*20)
    for rc,raw in [('TIMEOUT',b'partial'),(0,b''),(2,b''),(2,(prefix.replace('JET_VALID','OLD_DOMAIN')+'\n').encode()),(2,(prefix.replace('JET_VALID','JET_DOMAIN_FALLBACK')+'\n').encode())]:
        row,g=process(MockA,MockQ,pop,boxes,{},0,rc,raw);need(g is None and row['primary']['candidate_256']==q==row['ell2_comparison']['candidate_256'],'unresolved process fixture')
    row,g=process(MockA,MockQ,pop,boxes,{0:valid},0,0,(valid+'\n').encode());need(row['A_exact_match'] and g==valid and row['ell2_comparison']['candidate_256']==[1,3,1,3],'valid process fixture')
    for rc,raw,anchors in [(3,b'',{}),(0,b'broken\n',{}),(0,(valid+'\n').encode(),{0:'wrong'}),(2,(valid+'\n').encode(),{})]:
        try:process(MockA,MockQ,pop,boxes,anchors,0,rc,raw)
        except RuntimeError:continue
        raise RuntimeError('negative process fixture accepted')
    # Full-cardinality synthetic raw-job ledger: one valid and 2639 unresolved.
    # No subprocess evaluates a map here. Use the same offline finish path.
    allboxes=[boxes[0]]+[[f'toy{i}','1','0','4','0','4'] for i in range(1,N)]
    allpop=[{}]*N; anchor={0:valid}
    data=b''.join([encode(job(0,allboxes[0],0,(valid+'\n').encode(),b''))]+[encode(job(i,b,'TIMEOUT',b'',b'')) for i,b in enumerate(allboxes[1:],1)])
    with tempfile.TemporaryDirectory() as tmp:
        out=Path(tmp);(out/'raw_jobs.jsonl').write_bytes(data)
        with contextlib.redirect_stdout(io.StringIO()):
            need(finish(MockA,MockQ,allpop,allboxes,anchor,out)==2,'complete unresolved accounting')
            need(finish(MockA,MockQ,allpop,allboxes,anchor,out,verify=True)==2,'offline byte replay')
        summary=json.loads((out/'summary.json').read_bytes())
        need(summary['counts']['TIMEOUT']==N-1 and summary['counts']['JET_VALID']==1 and summary['A_anchor_exact_matches']==1,'complete counts')
        need(summary['primary']['counts']['UNRESOLVED_KEEP_ORIGINAL']==N-1 and summary['ell2_comparison']['counts']['UNRESOLVED_KEEP_ORIGINAL']==N-1,'complete unresolved retention')
        def refused(raw):
            (out/'raw_jobs.jsonl').write_bytes(raw)
            try:finish(MockA,MockQ,allpop,allboxes,anchor,out,verify=True)
            except RuntimeError:return
            raise RuntimeError('invalid raw coverage accepted')
        rr=lines(data);refused(('\n'.join(rr[:-1])+'\n').encode());refused(('\n'.join([rr[0],rr[0],*rr[2:]])+'\n').encode())
        (out/'raw_jobs.jsonl').write_bytes(data);(out/'candidate_rows.jsonl').write_bytes(b'tampered\n')
        try:finish(MockA,MockQ,allpop,allboxes,anchor,out,verify=True)
        except RuntimeError:pass
        else:raise RuntimeError('tampered candidate accepted')
    all_empty=[{'index':i,'id':b[0],'status':'JET_VALID','A_exact_match':False,'primary':proposal(q,[20,20],1),'ell2_comparison':proposal(q,[20,20],0)} for i,b in enumerate(allboxes)]
    e=summarize(all_empty,'raw','candidate','geometry')
    need(e['state']=='INCONCLUSIVE_EMPTY_CONDITIONAL_PROPOSAL' and e['primary']['candidate_hull_only'] is None and not e['next_stage_input_emitted'],'empty proposal incident')
    print('B_UNIT_PASS: 20 positive, 12 negative synthetic controls; full cardinality offline; no dynamics')


def job(i,b,rc,out,err):
    return {'index':i,'id':b[0],'rc':rc,'stdout_b64':base64.b64encode(out).decode('ascii'),'stderr_b64':base64.b64encode(err).decode('ascii')}


def finish(A,Q,pop,boxes,anchors,out,verify=False):
    """Offline exact re-derivation of all candidate rows from retained raw jobs."""
    raw=(out/'raw_jobs.jsonl').read_bytes();ls=lines(raw);need(len(ls)==N,'raw job coverage')
    rows=[];geo=[A.OLD+' '+A.EXTRA+'\n']
    for i,line in enumerate(ls):
        j=json.loads(line);need(j['index']==i and j['id']==boxes[i][0],'raw job order/id')
        stdout=base64.b64decode(j['stdout_b64'],validate=True);stderr=base64.b64decode(j['stderr_b64'],validate=True)
        need(encode(job(i,boxes[i],j['rc'],stdout,stderr))==line.encode('ascii')+b'\n','raw job canonical bytes')
        row,g=process(A,Q,pop,boxes,anchors,i,j['rc'],stdout);rows.append(row)
        if g is not None:geo.append(g+'\n')
    candidates=b''.join(map(encode,rows));geometry=''.join(geo).encode('ascii')
    summary=summarize(rows,sha(raw),sha(candidates),sha(geometry));result={'candidate_rows.jsonl':candidates,'valid_geometry.tsv':geometry,'summary.json':encode(summary)}
    for name,data in result.items():
        if verify:need((out/name).read_bytes()==data,'offline mismatch '+name)
        else:(out/name).write_bytes(data)
    print(json.dumps(summary,indent=2));return 0 if summary['state']=='COMPLETE_CONDITIONAL_PROPOSAL_ONLY' else 2


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',nargs='?');p.add_argument('out',nargs='?')
    mode=p.add_mutually_exclusive_group();mode.add_argument('--selftest',action='store_true');mode.add_argument('--run',action='store_true');mode.add_argument('--verify',action='store_true')
    p.add_argument('--pi-authorization');p.add_argument('--owner-review');a=p.parse_args();selftest()
    if a.selftest:need(not any((a.repo,a.out,a.pi_authorization,a.owner_review)),'selftest scope');return 0
    need(a.repo and a.out,'repo and output required')
    if a.run:need(a.pi_authorization and a.owner_review,'actual PI B authorization and exact-head owner review receipts required')
    else:need(not a.pi_authorization and not a.owner_review,'receipts only for run')
    repo,out=Path(a.repo).resolve(),Path(a.out).resolve();need(repo!=out and repo not in out.parents,'output outside clone')
    A,Q,pop,boxes,anchors,files=prepare(repo)
    if a.verify:
        for name,b in files.items():need((out/name).read_bytes()==b,'run source mismatch '+name)
        env=json.loads((out/'environment.json').read_text());need(env['scope']==SCOPE and env['mode']=='run' and env['cut']==CUT and env['A_anchor_count']==55 and env['timeout_seconds_per_row']==180 and env['script_sha256']==sha(Path(__file__).read_bytes()) and env['sources']=={k:sha(v) for k,v in files.items()} and env['pi_authorization_reported'] and env['owner_review_reported'],'environment identity')
        return finish(A,Q,pop,boxes,anchors,out,verify=True)
    out.mkdir(parents=True,exist_ok=False)
    for name,b in files.items():(out/name).write_bytes(b)
    env={'scope':SCOPE,'mode':'run' if a.run else 'prepare','cut':CUT,'script_sha256':sha(Path(__file__).read_bytes()),'sources':{k:sha(v) for k,v in files.items()},'pi_authorization_reported':a.pi_authorization,'owner_review_reported':a.owner_review,'A_anchor_count':len(anchors),'timeout_seconds_per_row':180}
    if a.run:env['compiler']=subprocess.check_output(['g++','--version']).decode().splitlines()[0]
    (out/'environment.json').write_bytes(encode(env));print('B_PREPARED_PINNED_SOURCES; 2640 inputs; 55 anchors',flush=True)
    if not a.run:return 0
    # Receipt strings are provenance, not authentication. Run only after owner review.
    exe=out/'geometry_b'
    subprocess.run(['g++','-std=c++17','-O2','-Wall','-Wextra','-Werror','-pedantic','-I',str(out),str(out/'geometry_driver.cpp'),'-o',str(exe)],check=True)
    subprocess.run([str(exe),'selftest'],check=True)
    with (out/'raw_jobs.jsonl').open('wb') as f:
        for i,b in enumerate(boxes):
            try:
                v=subprocess.run([str(exe),str(out/'transfer.txt'),str(out/'input_frontier.tsv'),str(i)],capture_output=True,timeout=180);rc,stdout,stderr=v.returncode,v.stdout,v.stderr
            except subprocess.TimeoutExpired as e:rc,stdout,stderr='TIMEOUT',e.stdout or b'',e.stderr or b''
            f.write(encode(job(i,b,rc,stdout,stderr)));f.flush()
            row,_=process(A,Q,pop,boxes,anchors,i,rc,stdout) # halt on unexpected error, raw row retained
            if (i+1)%25==0 or i+1==N:print(f'B {i+1}/{N} {row["status"]}',flush=True)
    need((out/'input_frontier.tsv').read_bytes()==files['input_frontier.tsv'],'input mutated')
    return finish(A,Q,pop,boxes,anchors,out)


if __name__=='__main__':
    try:sys.exit(main())
    except (RuntimeError,ValueError,OSError,subprocess.SubprocessError) as e:
        print('B_STOP_INCOMPLETE:',e,file=sys.stderr);sys.exit(3)
