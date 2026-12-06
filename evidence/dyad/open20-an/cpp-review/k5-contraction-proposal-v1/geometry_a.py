#!/usr/bin/env python3
"""SESSION: gated readout of the accepted same-55 K5 geometry. No cover update."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import subprocess
import sys

CUT = '261592ef04d13fa2c48a87ce37eeedb3fab2b457'
DIR = 'evidence/dyad/open20-an/cpp-review/jet2-k5-sample-v1/'
PINS = {
    'run_sample.py': '0fa657ac2b9b58f2989169d8424cedaab27678bc68e0ec9aa373dc647a911b8c',
    'jet2_sample_driver.cpp': 'abd2b7c8e9b4736b796681f09561f3daea70ab82ce9ee454328c22736e9fd019',
    'sample.tsv': '61c65b5e0a9699afd2e3b37800809c3b95067dbfdaaeb208c4b1ca1a378a0b0d',
    'selection.tsv': '146b2f1611b9aed80d81fac0564b7af031d87f075c1664aa5b91cf99b6dde9ad',
    'owner-run-cld/sample_ledger.tsv': '1d5a2edb0d6d86524dee4f838486f562ca11bc05093a027447da3921abfdf998',
}
S = 1 << 256
OLD = 'box source_id k status r D_old delta H D_jet D_used M lb err R_old R_new H_re_lo H_re_hi H_im_lo H_im_hi old_high new_high'
EXTRA = 'input_re input_im centre_re centre_im slope_re slope_im ell2 R_ell2 fv_re_lo fv_re_hi fv_im_lo fv_im_hi fd_re_lo fd_re_hi fd_im_lo fd_im_hi shift_re_lo shift_re_hi shift_im_lo shift_im_hi'


def need(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def cd(n, d):
    need(d > 0, 'nonpositive denominator')
    return -((-n)//d)


def instrument(raw):
    need(sha(raw) == PINS['jet2_sample_driver.cpp'], 'driver SHA')
    old = b"            std::cout<<' '<<int(high_old)<<' '<<int(high_new)<<'\\n';\n            return 0;"
    new = b"""            // A readout: no change to the inherited contractor or output prefix.
            if(!slope.exact()||!same(Rnew.c,mid(shift)))
                throw std::runtime_error("A centre/slope identity");
            const Z br=slope.re.l,bi=slope.im.l,ell2=isqrt(br*br+bi*bi);
            if(ell2!=ce::abs_lower(slope)||ell2<lb||ell2<=0)throw std::runtime_error("A slope lower bound");
            const Z R2=err+cd((M+cd(Dused*di.r,SCALE))*SCALE,ell2);
            if(R2>Rnew.r)throw std::runtime_error("A radius increased");
            std::cout<<' '<<int(high_old)<<' '<<int(high_new)
                     <<' '<<di.c.re.l<<' '<<di.c.im.l<<' '<<Rnew.c.re.l<<' '<<Rnew.c.im.l
                     <<' '<<br<<' '<<bi<<' '<<ell2<<' '<<R2<<' ';
            print_box(std::cout,point.b.v);std::cout<<' ';
            print_box(std::cout,point.b.d);std::cout<<' ';
            print_box(std::cout,shift);std::cout<<'\\n';
            return 0;"""
    need(raw.count(old) == 1, 'unique success-output patch')
    return raw.replace(old, new)


def pair_mid(q):
    return (q[0]+q[1])//2, (q[2]+q[3])//2


def rect(q):
    need(len(q)==4 and q[0]<=q[1] and q[2]<=q[3], 'rectangle order')
    return q


def norm1_from(q, x, y):
    return max(abs(q[0]-x),abs(q[1]-x))+max(abs(q[2]-y),abs(q[3]-y))


def intersection_diagnostic(q, cx, cy, r):
    q=rect(q);need(r>=0, 'negative radius')
    # All endpoints are exact integers at scale S; the closed disk's
    # axis-aligned bounding box has exact outward endpoints c +/- r.
    b=(cx-r,cx+r,cy-r,cy+r)
    t=(max(q[0],b[0]),min(q[1],b[1]),max(q[2],b[2]),min(q[3],b[3]))
    if t[0]>t[1] or t[2]>t[3]:
        kind,relation,hit='empty','disjoint',None
    elif t==q==b:
        kind,relation,hit='nested','equal',list(t)
    elif t==q:
        kind,relation,hit='nested','input_inside_bbox',list(t)
    elif t==b:
        kind,relation,hit='nested','bbox_inside_input',list(t)
    else:
        kind,relation,hit='partial','overlap',list(t)
    return {'class':kind,'relation':relation,'input_256':list(q),'disc_bbox_256':list(b),'intersection_256':hit,'action':'DIAGNOSTIC_ONLY_NO_EXCLUSION'}


def validate(line, expected, box):
    parts = line.split(' ')
    n = len(OLD.split())
    need(len(parts)==n+len(EXTRA.split()), 'A field count')
    need(' '.join(parts[:n]) == expected, 'accepted ledger prefix changed')
    d = dict(zip(OLD.split(),parts[:n]))
    need(d['status']=='JET_VALID' and d['k']=='5' and d['source_id']==box[0], 'status/id')
    e = dict(zip(EXTRA.split(),map(int,parts[n:])))
    b = rect(tuple(map(int,box[2:])))
    x,y = e['input_re'],e['input_im']
    cx,cy = e['centre_re'],e['centre_im']
    br,bi = e['slope_re'],e['slope_im']
    def read(prefix):
        return rect(tuple(e[prefix+'_'+s] for s in ('re_lo','re_hi','im_lo','im_hi')))
    fv,fd,shift = read('fv'),read('fd'),read('shift')
    need((x,y)==pair_mid(b), 'input midpoint')
    r2=max(x-b[0],b[1]-x)**2+max(y-b[2],b[3]-y)**2
    r=math.isqrt(r2); r+=r*r<r2
    need(int(d['r'])==r, 'input disk radius')
    need((br,bi)==pair_mid(fd), 'slope midpoint')
    need(int(d['delta'])==norm1_from(fd,br,bi), 'delta')
    den=br*br+bi*bi
    need(den>0 and int(d['lb'])==max(abs(br),abs(bi)), 'slope denominator')
    need(e['ell2']==math.isqrt(den) and e['ell2']>=int(d['lb']), 'Euclidean lower')
    # Check all exact rational corners of c_input - f(c_input)/b in the
    # emitted shift rectangle. Affine real/imag functions attain extrema there.
    for u in fv[:2]:
        for v in fv[2:]:
            re=x*den-S*(u*br+v*bi)
            im=y*den-S*(v*br-u*bi)
            need(shift[0]*den<=re<=shift[1]*den and shift[2]*den<=im<=shift[3]*den, 'shift does not enclose rational image')
    need((cx,cy)==pair_mid(shift), 'necessary centre')
    err=norm1_from(shift,cx,cy)
    need(err==int(d['err']), 'centre error')
    M,used=int(d['M']),int(d['D_used'])
    need(M>0 and used>=0, 'bound sign')
    num=(M+cd(used*r,S))*S
    need(int(d['R_new'])==err+cd(num,int(d['lb'])), 'inherited radius')
    need(e['R_ell2']==err+cd(num,e['ell2'])<=int(d['R_new']), 'Euclidean radius')
    return dict(id=box[0],input=[x,y],centre=[cx,cy],R_old=int(d['R_old']),R_new=int(d['R_new']),R_ell2=e['R_ell2'],diagnostic_new=intersection_diagnostic(b,cx,cy,int(d['R_new'])),diagnostic_ell2=intersection_diagnostic(b,cx,cy,e['R_ell2']))


def hull(rows, radius=None):
    need(bool(rows), 'empty sample group')
    rr=[row[radius] if radius else 0 for row in rows]
    lo=min(row['centre'][0]-r for row,r in zip(rows,rr))
    hi=max(row['centre'][0]+r for row,r in zip(rows,rr))
    bot=min(row['centre'][1]-r for row,r in zip(rows,rr))
    top=max(row['centre'][1]+r for row,r in zip(rows,rr))
    box=(lo,hi,bot,top); x,y=pair_mid(box)
    return {'bbox_256': list(box), 'L1_radius_256':norm1_from(box,x,y)}


def selftest():
    # Exact synthetic fixture with negative coordinates and a 3+4i slope.
    box=['toy','1',str(-2*S),str(0),str(-S),str(S)]
    x,y=-S,0; br,bi=3*S,4*S
    fv=(3*S,3*S,4*S,4*S); fd=(br,br,bi,bi)
    shift=(-2*S,-2*S,0,0); cx,cy=pair_mid(shift)
    r=math.isqrt(2*S*S)+1; M=S//10; used=S//100
    num=(M+cd(used*r,S))*S
    oldr=cd(num,4*S); newr=cd(num,5*S)
    old=['0','toy','5','JET_VALID',str(r),str(used),'0',str(S),str(r),str(used),str(M),str(4*S),'0',str(oldr),str(oldr),str(S),str(S),'0','0','0','0']
    extra=[x,y,cx,cy,br,bi,5*S,newr,*fv,*fd,*shift]
    expected=' '.join(old); line=expected+' '+' '.join(map(str,extra))
    v=validate(line,expected,box);need(v['R_ell2']<v['R_new'],'synthetic improvement')
    # Nontrivial rectangular shift and a nonzero centre error. Both signs
    # of the division matter; checks reject an under-enclosure.
    a=extra.copy();a[8:12]=[3*S,4*S,4*S,5*S]
    a[16:20]=[-3*S,-2*S,-S,S];a[2:4]=pair_mid(a[16:20])
    err=norm1_from(a[16:20],a[2],a[3]);p=old.copy();p[12]=str(err);p[13]=p[14]=str(err+oldr);a[7]=err+newr
    validate(' '.join(p)+' '+' '.join(map(str,a)),' '.join(p),box)
    need(hull([v], 'R_new')['L1_radius_256']==2*oldr,'L1 hull single disk bbox')
    for i in [0,2,4,6,7,8,12,16,19]:
        z=extra.copy();z[i]+=1
        try:validate(expected+' '+' '.join(map(str,z)),expected,box)
        except RuntimeError:continue
        raise RuntimeError('negative control passed '+str(i))
    try:validate(line,expected.replace('toy','other'),box)
    except RuntimeError:pass
    else:raise RuntimeError('prefix tamper accepted')
    q=(0,4,0,4)
    fixtures=[(2,2,2,'nested','equal',[0,4,0,4]),
              (2,2,3,'nested','input_inside_bbox',[0,4,0,4]),
              (2,2,1,'nested','bbox_inside_input',[1,3,1,3]),
              (5,2,2,'partial','overlap',[3,4,0,4]),
              (6,2,2,'partial','overlap',[4,4,0,4]),
              (6,6,2,'partial','overlap',[4,4,4,4]),
              (7,2,2,'empty','disjoint',None)]
    for cx,cy,r,kind,relation,hit in fixtures:
        d=intersection_diagnostic(q,cx,cy,r)
        need((d['class'],d['relation'],d['intersection_256'])==(kind,relation,hit),'intersection fixture')
        need(d['action']=='DIAGNOSTIC_ONLY_NO_EXCLUSION' and d['input_256']==list(q),'nonmutation')
    for qb,rb in [(q,-1),((4,0,0,4),2)]:
        try:intersection_diagnostic(qb,2,2,rb)
        except RuntimeError:continue
        raise RuntimeError('invalid intersection input accepted')
    print('GEOMETRY_A_UNIT_PASS: 10 positive, 12 negative; synthetic only')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('repo',nargs='?');p.add_argument('out',nargs='?')
    p.add_argument('--selftest',action='store_true');p.add_argument('--run',action='store_true')
    p.add_argument('--pi-authorization');p.add_argument('--owner-review')
    a=p.parse_args();selftest()
    if a.selftest:
        need(not any((a.repo,a.out,a.run,a.pi_authorization,a.owner_review)),'selftest scope');return 0
    need(a.repo and a.out,'repo and new out required')
    if a.run:need(a.pi_authorization and a.owner_review,'separate PI authorization and owner review required')
    else:need(not a.pi_authorization and not a.owner_review,'prepare-only must not claim authorization')
    repo=Path(a.repo).resolve();out=Path(a.out).resolve()
    need(out!=repo and repo not in out.parents,'output outside clone');out.mkdir(parents=True,exist_ok=False)
    def get(name):
        raw=subprocess.check_output(['git','-C',str(repo),'show',f'{CUT}:{DIR}{name}'])
        need(sha(raw)==PINS[name],'source hash '+name);return raw
    inputs={k:get(k) for k in PINS}
    driver=instrument(inputs['jet2_sample_driver.cpp']);(out/'geometry_driver.cpp').write_bytes(driver)
    env={'scope':'SESSION_SAME55_NO_COVER_NO_EXCLUSIONS','cut':CUT,'pins':PINS,'geometry_driver_sha256':sha(driver),'script_sha256':sha(Path(__file__).read_bytes()),'pi_authorization_reported':a.pi_authorization,'owner_review_reported':a.owner_review,'mode':'run' if a.run else 'prepare'}
    (out/'environment.json').write_text(json.dumps(env,indent=2)+'\n')
    print('A_PREPARED_PINNED_DRIVER',sha(driver))
    if not a.run:return 0
    # The receipt strings are provenance, not authentication of PI decisions.
    tools=out/'base_runner';tools.mkdir()
    for name in ('run_sample.py','jet2_sample_driver.cpp'):(tools/name).write_bytes(inputs[name])
    pre=out/'preflight'
    subprocess.run([sys.executable,'-I',str(tools/'run_sample.py'),str(repo),str(pre),'--preflight-only'],check=True)
    need((pre/'sample.tsv').read_bytes()==inputs['sample.tsv'] and (pre/'selection.tsv').read_bytes()==inputs['selection.tsv'],'preflight inputs')
    need(sha((pre/'jet2_library.cpp').read_bytes())=='a160dd01a8cef720efc5199124f7fe29d628f4738003c58a0ccb64f1dbfe5725','library identity')
    exe=out/'geometry_probe'
    subprocess.run(['g++','-std=c++17','-O2','-Wall','-Wextra','-Werror','-pedantic','-I',str(pre),str(out/'geometry_driver.cpp'),'-o',str(exe)],check=True)
    subprocess.run([str(exe),'selftest'],check=True)
    ledger=inputs['owner-run-cld/sample_ledger.tsv'].decode('ascii').splitlines()
    boxes=[s.split(' ') for s in inputs['sample.tsv'].decode('ascii').splitlines()[1:]]
    labels=list(csv.DictReader(io.StringIO(inputs['selection.tsv'].decode('ascii')),delimiter='\t'))
    need(ledger[0]==OLD and len(ledger)==56 and len(boxes)==len(labels)==55,'frozen input shapes')
    rows=[]
    with (out/'geometry.tsv').open('w',encoding='ascii') as f:
        f.write(OLD+' '+EXTRA+'\n');f.flush()
        for i,b in enumerate(boxes):
            cmd=[str(exe),str(pre/'transfer.txt'),str(pre/'sample.tsv'),str(i)]
            try:v=subprocess.run(cmd,capture_output=True,timeout=180)
            except subprocess.TimeoutExpired as e:
                (out/f'job{i:02d}.stdout').write_bytes(e.stdout or b'');(out/f'job{i:02d}.stderr').write_bytes(e.stderr or b'');raise
            (out/f'job{i:02d}.stdout').write_bytes(v.stdout);(out/f'job{i:02d}.stderr').write_bytes(v.stderr);(out/f'job{i:02d}.rc').write_text(str(v.returncode)+'\n')
            need(v.returncode==0 and v.stdout.endswith(b'\n') and b'\n' not in v.stdout[:-1],'A row failed; no completed summary')
            line=v.stdout[:-1].decode('ascii');need(labels[i]['source_id']==b[0] and int(labels[i]['sample_index'])==i,'selection join')
            rows.append(validate(line,ledger[i+1],b));f.write(line+'\n');f.flush()
            with (out/'intersection_diagnostics.jsonl').open('a',encoding='ascii') as g:
                g.write(json.dumps(rows[-1],sort_keys=True)+'\n')
            print(f'A {i+1}/55 PASS',flush=True)
    core=[r for r,l in zip(rows,labels) if any(s.startswith('R') for s in l['labels'].split(','))]
    stress=[r for r,l in zip(rows,labels) if any(s.startswith('STRESS_') for s in l['labels'].split(','))]
    need(len(core)==48 and len({r['id'] for r in core+stress})==55,'group coverage')
    def report(g):
        def counts(key):
            return {k:sum(r[key]['class']==k for r in g) for k in ('empty','nested','partial')}
        return {'n':len(g),'centres':hull(g),'old_discs':hull(g,'R_old'),'new_discs':hull(g,'R_new'),'ell2_discs':hull(g,'R_ell2'),'max_R_new_256':max(r['R_new'] for r in g),'max_R_ell2_256':max(r['R_ell2'] for r in g),'intersection_new':counts('diagnostic_new'),'intersection_ell2':counts('diagnostic_ell2')}
    summary={'scope':env['scope'],'matched_accepted_rows':55,'ledger_sha256':sha((out/'geometry.tsv').read_bytes()),'intersection_diagnostics_sha256':sha((out/'intersection_diagnostics.jsonl').read_bytes()),'all':report(rows),'core48':report(core),'stress':report(stress),'overlap_count':len(core)+len(stress)-55,'comparison_population_L1_radius_256':3714523421042452277742559632711178737172657526167195841067591670835648596}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print('GEOMETRY_A_PASS 55/55; sample diagnostic only');return 0


if __name__=='__main__':sys.exit(main())
