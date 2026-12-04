#!/usr/bin/env python3
"""Frozen 55-box K5 diagnostic; no cover modification or production mode."""
import argparse
import csv
import hashlib
import io
import json
import math
from pathlib import Path
import re
import subprocess
import sys
import zipfile

BASE = '8d20718a4b6ef1615f94d48bb276107144d7b57e'
POP = '5b515f679e1e43e735e3a7482320340c9c5862e3'
FREEZE = '8628383a8d6fd5986dd26860de6de94d039f4fb8'
PACKAGE_COMMIT = 'a443fceaa3221b7cb755107f10a93f42bcad2d7b'
PACKAGE_PATH = 'upload/dyad-cpp-jet2-20261204/received/DYAD_CPP_JET2_FOUR_BOX_20261204.zip'
PACKAGE_SHA = 'ac382b199e57febd9f6d5c7a5cff57b71cb38f6243ea8e50364b35d7fb629ac0'
PACKAGE_BLOB = 'fd648851fb946cff9c181f9b8d9778ddcebe4afe'
DIR = 'evidence/dyad/open20-an/cpp-review/jet2-k5-sample-v1/'
FRONTIER = 'evidence/dyad/open20-an/cpp-review/k5/run-local/driver/final_frontier.tsv'
FRONTIER_SHA = '44dd224a7b05402364a4e5c8359aba23cad8efab0aa555b025eee77ae10d8d83'
SAMPLE_SHA = '61c65b5e0a9699afd2e3b37800809c3b95067dbfdaaeb208c4b1ca1a378a0b0d'
SELECTION_SHA = '146b2f1611b9aed80d81fac0564b7af031d87f075c1664aa5b91cf99b6dde9ad'
SEED = 'DYAD-JET2-K5-SAMPLE-v1|' + FRONTIER_SHA
TRANSFER = 'evidence/dyad/open20-an/cpp-review/mv-resume-k4/run-local/phi40_outer_256.txt'
TRANSFER_SHA = '3fea1c3d194d691a7bfd4d0a853f0acbd16c6f11f6ee873fa48603092719fae8'
ROOT = 'upload/dyad-cpp-centered-20261116/received/'
ARCHIVES = [
 ('DYAD_CPP_PHI40_B_EVALUATOR_DIAGNOSTIC_V2','2714d998ab37da48c224659d80621fdfd2df21e9',{
  'source/centered_evaluator.hpp':'83d805b958b826dcefed5d307e3808196d7837d97bb03af564e46a298d03c6f7',
  'source/independent_core.cpp':'94d9b90dc5d19c5669ba8367fb489a15315b2a7711d2ccf924eb969bbc1873a6'}),
 ('DYAD_CPP_FORWARD_METHOD_BENCHMARK','5df0dbb49deff2c20b7545cb9db63d220d5a64fb',{
  'bench.cpp':'179c6068052b02e0d564ee7820d703a97f7aed9b084f894ca632ba40fb4ab7ed'}),
 ('DYAD_CPP_F1_TUBE_CONTRACTOR','1fe1959928c1ccbd3b8327c59c8cd15602313a45',{
  'source/real_f1_tube.cpp':'acc6359b25d9e254a11eeb730a5416675dca8ae2eae1d46a441ba99faf6744db'})]
HEADER = b'id depth re_lo re_hi im_lo im_hi\n'
LEDGER = 'box source_id k status r D_old delta H D_jet D_used M lb err R_old R_new H_re_lo H_re_hi H_im_lo H_im_hi old_high new_high'
FIELDS = LEDGER.split()
S = 1 << 256
N = 55
DRIVER_SHA = 'abd2b7c8e9b4736b796681f09561f3daea70ab82ce9ee454328c22736e9fd019'


def need(ok, message):
    if not ok:
        raise RuntimeError(message)


def sha(raw):
    return hashlib.sha256(raw).hexdigest()


def blob(raw):
    return hashlib.sha1(f'blob {len(raw)}\0'.encode() + raw).hexdigest()


def cd(n, d):
    return -((-n) // d)


def ceil_sqrt(n):
    r = math.isqrt(n)
    return r + (r*r < n)


def read_rows(raw, count):
    lines = raw.splitlines(keepends=True)
    need(len(lines) == count+1 and lines[0] == HEADER, 'frontier header/count')
    rows = []
    ids = set()
    for i, line in enumerate(lines[1:]):
        tokens = line.decode('ascii').rstrip('\n').split(' ')
        need(line.endswith(b'\n') and len(tokens)==6 and tokens[1]=='1', 'row grammar/depth')
        sid = tokens[0]
        need(sid and sid not in ids and all(re.fullmatch(r'-?\d+', s) for s in tokens[2:]), 'row identity/endpoints')
        ids.add(sid)
        l,h,b,t = map(int,tokens[2:])
        need(l<=h and b<=t, 'box orientation')
        x,y=(l+h)//2,(b+t)//2
        r2=max(x-l,h-x)**2+max(y-b,t-y)**2
        rows.append(dict(i=i,id=sid,line=line,x=x,y=y,r2=r2,wx=h-l,wy=t-b))
    return rows


def select(raw):
    need(len(raw)==832609 and sha(raw)==FRONTIER_SHA and blob(raw)=='98195fbd1b866d032c8692409a25d23f69cc7679', 'population bytes')
    rows=read_rows(raw,2640)
    chosen={}
    def add(row,label):
        chosen.setdefault(row['i'],[]).append(label)
    def order(rs,key):
        return sorted(rs,key=lambda r:(r[key],r['i']))
    radii=order(rows,'r2')
    for j in range(4):
        xs=order(radii[j*660:(j+1)*660],'x')
        for x in range(3):
            ys=order(xs[x*220:(x+1)*220],'y')
            for y in range(2):
                block=sorted(ys[y*110:(y+1)*110],key=lambda r:(sha((SEED+'|'+r['id']).encode('ascii')),r['i']))
                need(len(block)==110,'stratum count')
                for r in block[:2]:add(r,f'R{j+1}X{x+1}Y{y+1}')
    need(len(chosen)==48,'core count')
    for f in ('r2','x','y'):
        s=order(rows,f);add(s[0],'STRESS_MIN_'+f.upper());add(s[-1],'STRESS_MAX_'+f.upper())
    add(min(rows,key=lambda r:(-max(r['wx'],r['wy']),r['i'])),'STRESS_MAX_SIDE')
    add(min(rows,key=lambda r:(min(r['wx'],r['wy']),r['i'])),'STRESS_MIN_SIDE')
    indices=sorted(chosen)
    need(len(indices)==N,'sample union count')
    sample=HEADER+b''.join(rows[i]['line'] for i in indices)
    selection=('sample_index\tfrontier_index\tsource_id\tlabels\n'+''.join(
        f"{j}\t{i}\t{rows[i]['id']}\t{','.join(chosen[i])}\n" for j,i in enumerate(indices))).encode('ascii')
    return sample,selection


def adapt(probe):
    need(sha(probe)=='351fcc10e739dd46dc8938aff35412d775007010cf4f8d1d8fcaf24f3e152bef','probe SHA')
    marker=b'\nint main(int argc,char**argv){\n    using namespace jet2;'
    need(probe.count(marker)==1,'main marker')
    lib=probe.split(marker)[0]+b'\n'
    edits=[(b'depth!=2',b'depth!=1'),(b'if(v.size()!=676&&v.size()!=4)throw std::runtime_error("expected 676 original or 4 extracted rows");',b'if(v.size()!=55)throw std::runtime_error("expected frozen 55 sample rows");')]
    for old,new in edits:
        need(lib.count(old)==1,'parser substitution');lib=lib.replace(old,new)
    return lib


def validate_line(line,i,box):
    p=line.split(' ')
    need(len(p)==len(FIELDS),'ledger field count')
    d=dict(zip(FIELDS,p))
    need((d['box'],d['source_id'],d['k'])==(str(i),box['id'],'5'),'ledger identity')
    status=d['status']
    need(status in ('JET_VALID','JET_DOMAIN_FALLBACK','OLD_DOMAIN','TIMEOUT'),'status')
    need(int(d['r'])==ceil_sqrt(box['r2']),'radius')
    if status in ('OLD_DOMAIN','TIMEOUT'):
        need(all(d[k]=='NA' for k in FIELDS[5:]),'unresolved payload')
        return d
    keys=('r','D_old','delta','D_used','M','lb','err','R_old','R_new','old_high','new_high')
    z={k:int(d[k]) for k in keys}
    need(all(z[k]>=0 for k in keys) and z['M']>0 and z['lb']>0,'nonnegative bound contract')
    if status=='JET_VALID':
        h1,h2,h3,h4=(int(d[k]) for k in FIELDS[15:19])
        need(h1<=h2 and h3<=h4,'H endpoints')
        H=ceil_sqrt(max(abs(h1),abs(h2))**2+max(abs(h3),abs(h4))**2)
        need(H==int(d['H']) and int(d['D_jet'])==z['delta']+cd(z['r']*H,S),'jet identity')
        need(z['D_used']==min(z['D_old'],int(d['D_jet'])),'min identity')
    else:
        need(all(d[k]=='NA' for k in ('H','D_jet',*FIELDS[15:19])) and z['D_used']==z['D_old'],'fallback identity')
    for rk,dk,hk in [('R_old','D_old','old_high'),('R_new','D_used','new_high')]:
        Dr=cd(z[dk]*z['r'],S)
        need(z[rk]==z['err']+cd((z['M']+Dr)*S,z['lb']),'radius formula')
        need(z[hk]==int(2*Dr>z['M']),'dominance predicate')
    need(z['R_new']<=z['R_old'],'radius monotonicity')
    return d


def unit_tests():
    # Synthetic integer ledger tests only; no source map evaluations.
    b=dict(id='control',r2=4)
    p=['0','control','5','JET_VALID','2',str(S),'0','1','1','1','1',str(S),'0','3','2','1','1','0','0','1','1']
    # new Dr=1, old Dr=2, both dominate M=1; old radius=3,new=2.
    validate_line(' '.join(p),0,b)
    f=p.copy();f[3]='JET_DOMAIN_FALLBACK';f[7]=f[8]='NA';f[9]=f[5];f[14]=f[13];f[15:19]=['NA']*4;f[20]=f[19]
    validate_line(' '.join(f),0,b)
    u=p[:5]+['NA']*16;u[3]='OLD_DOMAIN';validate_line(' '.join(u),0,b)
    for index,value in [(1,'other'),(4,'3'),(7,'2'),(8,'2'),(9,'2'),(13,'4'),(14,'3'),(20,'0')]:
        q=p.copy();q[index]=value
        try:validate_line(' '.join(q),0,b)
        except RuntimeError:continue
        raise RuntimeError('negative control accepted: '+str(index))
    print('PYTHON_LEDGER_UNIT_PASS 3 positive, 8 negative')


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('repo',nargs='?');p.add_argument('out',nargs='?')
    p.add_argument('--preflight-only',action='store_true');p.add_argument('--selftest',action='store_true')
    a=p.parse_args();unit_tests()
    if a.selftest:
        need(a.repo is None and a.out is None and not a.preflight_only,'selftest scope');return 0
    need(a.repo and a.out,'repo and new out required')
    repo=Path(a.repo).resolve();out=Path(a.out).resolve()
    need(repo!=out and repo not in out.parents,'output must be outside clone')
    out.mkdir(parents=True,exist_ok=False)
    def get(ref,path):return subprocess.check_output(['git','-C',str(repo),'show',f'{ref}:{path}'])
    sample,selection=select(get(POP,FRONTIER))
    need(sha(sample)==SAMPLE_SHA and sha(selection)==SELECTION_SHA,'independent selection hashes')
    need(sample==get(FREEZE,DIR+'sample.tsv') and selection==get(FREEZE,DIR+'selection.tsv'),'frozen selection bytes')
    (out/'sample.tsv').write_bytes(sample);(out/'selection.tsv').write_bytes(selection)
    boxes=read_rows(sample,N)
    labels=list(csv.DictReader(io.StringIO(selection.decode('ascii')),delimiter='\t'))
    need(len(labels)==N and all(r['source_id']==b['id'] and int(r['sample_index'])==i for i,(r,b) in enumerate(zip(labels,boxes))),'selection join')
    raw=get(PACKAGE_COMMIT,PACKAGE_PATH)
    need(sha(raw)==PACKAGE_SHA and blob(raw)==PACKAGE_BLOB,'reviewed ZIP bytes')
    prefix='DYAD_CPP_JET2_FOUR_BOX_20261204/'
    with zipfile.ZipFile(io.BytesIO(raw)) as z:
        names=z.namelist();need(len(names)==len(set(names))==8,'ZIP member count')
        manifest=z.read(prefix+'SHA256SUMS.txt').decode('ascii').splitlines()
        pins={}
        for line in manifest:
            h,name=line.split(None,1);need(re.fullmatch(r'[0-9a-f]{64}',h) and name not in pins,'inner manifest');pins[name]=h
        need(len(pins)==7 and set(names)=={prefix+'SHA256SUMS.txt',*(prefix+n for n in pins)},'inner coverage')
        for name,h in pins.items():need(sha(z.read(prefix+name))==h,'inner hash '+name)
        lib=adapt(z.read(prefix+'jet2_probe.cpp'))
    (out/'jet2_library.cpp').write_bytes(lib)
    for name,pin,members in ARCHIVES:
        raw=get(BASE,ROOT+name+'.zip');need(blob(raw)==pin,'archive blob '+name)
        with zipfile.ZipFile(io.BytesIO(raw)) as z:
            for path,h in members.items():
                b=z.read(name+'/'+path);need(sha(b)==h,'member hash '+path);(out/Path(path).name).write_bytes(b)
    transfer=get(BASE,TRANSFER);need(sha(transfer)==TRANSFER_SHA,'transfer SHA');(out/'transfer.txt').write_bytes(transfer)
    driver=Path(__file__).with_name('jet2_sample_driver.cpp').read_bytes();need(sha(driver)==DRIVER_SHA,'driver SHA');(out/'jet2_sample_driver.cpp').write_bytes(driver)
    env={'scope':'SESSION_ONLY_NO_COVER_NO_EXCLUSIONS','freeze':FREEZE,'sample_sha256':SAMPLE_SHA,'selection_sha256':SELECTION_SHA,'source_package_sha256':PACKAGE_SHA,'library_sha256':sha(lib),'driver_sha256':sha(driver),'runner_sha256':sha(Path(__file__).read_bytes()),'compiler':subprocess.check_output(['g++','--version']).decode().splitlines()[0]}
    (out/'environment.json').write_text(json.dumps(env,indent=2)+'\n')
    exe=out/'jet2_sample'
    subprocess.run(['g++','-std=c++17','-O2','-Wall','-Wextra','-Werror','-pedantic','-I',str(out),str(out/'jet2_sample_driver.cpp'),'-o',str(exe)],check=True)
    subprocess.run([str(exe),'selftest'],check=True)
    print('PRE_RUN_PINS_AND_SELECTION_PASS 55/55; reviewed library extraction; unit PASS',flush=True)
    if a.preflight_only:return 0
    results=[];jobs=[]
    for i,b in enumerate(boxes):
        cmd=[str(exe),str(out/'transfer.txt'),str(out/'sample.tsv'),str(i)]
        try:
            v=subprocess.run(cmd,capture_output=True,timeout=180)
            stdout,stderr=v.stdout,v.stderr;rc=v.returncode
            (out/f'job{i:02d}.stdout').write_bytes(stdout);(out/f'job{i:02d}.stderr').write_bytes(stderr)
            (out/f'job{i:02d}.rc').write_text(str(rc)+'\n')
            line=stdout.decode('ascii').rstrip('\n');need(stdout.endswith(b'\n') and b'\n' not in stdout[:-1],'single result line')
            d=validate_line(line,i,b)
            need((rc==0 and d['status']=='JET_VALID') or (rc==2 and d['status'] in ('OLD_DOMAIN','JET_DOMAIN_FALLBACK')),'row exit/status mismatch')
        except subprocess.TimeoutExpired as e:
            stdout=e.stdout or b'';stderr=e.stderr or b'';rc='TIMEOUT'
            line=' '.join([str(i),b['id'],'5','TIMEOUT',str(ceil_sqrt(b['r2']))]+['NA']*16)
            d=validate_line(line,i,b)
        (out/f'job{i:02d}.stdout').write_bytes(stdout);(out/f'job{i:02d}.stderr').write_bytes(stderr)
        jobs.append(dict(index=i,id=b['id'],status=d['status'],rc=rc,stdout_sha256=sha(stdout),stderr_sha256=sha(stderr)))
        results.append(d)
        with (out/'partial.tsv').open('w',encoding='ascii') as f:f.write(LEDGER+'\n'+''.join(' '.join(r[k] for k in FIELDS)+'\n' for r in results))
        (out/'partial_jobs.json').write_text(json.dumps(jobs,indent=2)+'\n')
        print(f'{i+1}/{N} {b["id"]} {d["status"]}',flush=True)
    need(len(results)==N,'coverage')
    ledger=out/'sample_ledger.tsv';ledger.write_bytes((out/'partial.tsv').read_bytes())
    def group(indices):
        rows=[results[i] for i in indices];valid=[r for r in rows if r['status']=='JET_VALID'];old=[r for r in rows if r['status'] in ('JET_VALID','JET_DOMAIN_FALLBACK')]
        return dict(n=len(rows),jet_valid=len(valid),fallback=sum(r['status']=='JET_DOMAIN_FALLBACK' for r in rows),old_domain=sum(r['status']=='OLD_DOMAIN' for r in rows),timeout=sum(r['status']=='TIMEOUT' for r in rows),old_high=sum(r['old_high']=='1' for r in old),new_high=sum(r['new_high']=='1' for r in old),high_to_low=sum(r['old_high']=='1' and r['new_high']=='0' for r in old),Rnew_reduction_range_display=[min(1-int(r['R_new'])/int(r['R_old']) for r in valid),max(1-int(r['R_new'])/int(r['R_old']) for r in valid)] if valid and all(int(r['R_old'])>0 for r in valid) else None)
    core=[i for i,r in enumerate(labels) if any(s.startswith('R') for s in r['labels'].split(','))];stress=[i for i,r in enumerate(labels) if any(s.startswith('STRESS_') for s in r['labels'].split(','))]
    need(len(core)==48 and len(set(core+stress))==N,'group coverage')
    summary={'scope':env['scope'],'ledger_sha256':sha(ledger.read_bytes()),'all':group(range(N)),'core48':group(core),'stress':group(stress),'jobs':jobs}
    (out/'summary.json').write_text(json.dumps(summary,indent=2)+'\n')
    print(json.dumps({k:v for k,v in summary.items() if k!='jobs'},indent=2))
    return 0 if all(r['status']=='JET_VALID' for r in results) else 2


if __name__=='__main__':sys.exit(main())
