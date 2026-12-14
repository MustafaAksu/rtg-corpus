#!/usr/bin/env python3
"""Read-only cross-domain ledger and fail-closed G0 probe. Standard library only.

--root PACKAGE: check exact D1-D6 treatment homes and the cross-domain annex.
--source-dir DIR: additionally inspect five detached, exact G0 input files.
--git-repo REPO: alternatively read the five pinned objects from local Git.
--capture INPUTS.zip --git-repo REPO: export exactly those objects, not the repo.
No fetch, network, workflow dispatch, edit, owner verdict or adoption.
Exit 0: requested structural checks passed (not scientific acceptance).
Exit 2: missing/invalid inputs. Exit 3: observed census/treatment discrepancy.
"""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess, sys, unittest, zipfile, tempfile
from unittest.mock import patch
from collections import Counter, defaultdict
from pathlib import Path

PINNED_TABLES = {
  "records/atlas/ATLAS_CONSOLIDATION_INITIAL_D1_D2_SNAPSHOT_20261203.md": "ce930f59ef365127630623f9478d2c1a17b94350",
  "records/atlas/ATLAS_CONSOLIDATION_D1_20261203.md": "3f089280811944d601b8b415da54d3cc3ca82798",
  "records/atlas/ATLAS_CONSOLIDATION_D2_20261203.md": "d37ccd3a01a387894818e16c70caeb107f9f550f",
  "records/atlas/ATLAS_CONSOLIDATION_D3_20261203.md": "c1a2e0c844a8d4f46501174a43e5c00acf7f8ea5",
  "records/atlas/ATLAS_CONSOLIDATION_D4A_20261203.md": "824bf4fcb182d5900513cbbec4378db662f8f64f",
  "records/atlas/ATLAS_CONSOLIDATION_D4B_20261203.md": "3b1409b98f15f6ff460d323909bf9da9dfc6e8ed",
  "records/atlas/ATLAS_CONSOLIDATION_D5_20261203.md": "37eae49a33bd744ff5bf4fb58428d83da72eccec",
  "records/atlas/ATLAS_CONSOLIDATION_D6_20261203.md": "bfa352a3611e21b7e0f34dde2161ced86221707f"
}
G0 = {
 'audit': ('42576ced6c0cb385e4738392e9a64465644c1cec','records/atlas/ATLAS_CORPUS_REVIEW_20261130.md','76d88a7ff987bd94018acecc03cef7434e7d1866','audit.md'),
 'self_review': ('42576ced6c0cb385e4738392e9a64465644c1cec','records/atlas/ATLAS_SELF_REVIEW_20261202.md','be0df17dcf8fa5d1006a140c12548f36af8afbf6','self_review.md'),
 'manifest': ('42576ced6c0cb385e4738392e9a64465644c1cec','evidence/atlas/corpus_review_20261130/source_manifest.json','7e0775ed7c09acee25ab60fb7cfe7591d071769e','manifest.json'),
 'atlas': ('atlas-v0.15','atlas/RTG_STATE_ATLAS.md','76755bc1f9f29d38277dd8bcc8d0ceb48b7b96cb','atlas.md'),
 'method': ('atlas-method-v0.3','atlas/RTG_STATE_ATLAS_METHOD.md','3de0961c09de0f4689e6fff826c1255b3401ced9','method.md'),
}
ANNEX='records/atlas/ATLAS_CONSOLIDATION_CROSS_DOMAIN_20261203.md'
DECLARED={'audit':348,'self_review':6}
EXPECTED_SHARED={'AZ.A5':'KEEP','NUMGEN.N-R1':'REWORD','NUMGEN.N-S2':'KEEP','PROG.G6':'REWORD'}
HEADLINES={'H1':44,'H2':45,'H4':46,'H5':47,'H6':48,'H7':49,'H8':50,'H9':51,'H10':52,'H11':53,'H12':54}
ANCHORS={
 'A-ATLAS-01':'~ ≡ programme κ-family (κ≡γ, D4a)',
 'A-ATLAS-02':'a=1/6−i√3/9, β*=2√3/9 = raw p and −q',
 'A-ATLAS-03':'⇒ every RER/ER-2B K3 record lives in GEN F₁ = raw κ=1 (A1) (L5 F2)',
}
KEY=re.compile(r'^\|\s*(A-([A-Z0-9]+)-(\d{2,}))\s*\|')
DIAG=re.compile(r'^\|\s*([A-Za-z0-9_.-]+)\s*\|\s*(\d+)\s*\|\s*(KEEP|REWORD|RETIRE)\s*\|')
EDGE=re.compile(r'^\|\s*((?:D(?:[1-6]|4[AaBb])-)?E\d+)\s*\|')

def ident(data: bytes) -> dict:
    return {'bytes':len(data),'sha256':hashlib.sha256(data).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest()}

def verify(data: bytes, blob: str) -> dict:
    result=ident(data)
    if result['git_blob']!=blob: raise ValueError('blob mismatch: '+blob)
    data.decode('utf-8','strict')
    return result

def visible_lines(data: bytes):
    """Yield exact physical lines outside fenced blocks; never normalize row hashes."""
    fence=None
    for n,raw in enumerate(data.splitlines(keepends=True),1):
        text=raw.decode('utf-8','strict').rstrip('\r\n')
        m=re.match(r'^\s{0,3}(`{3,}|~{3,})(.*)$',text)
        if m:
            token,tail=m.groups()
            if fence is None: fence=(token[0],len(token))
            elif token[0]==fence[0] and len(token)>=fence[1] and not tail.strip(): fence=None
            continue
        if fence is None: yield n,raw,text
    if fence is not None: raise ValueError('unterminated fenced block')

def scan_findings(data: bytes, source: str) -> list[dict]:
    rows=[]; seen=set(); groups=defaultdict(list)
    for n,raw,text in visible_lines(data):
        m=KEY.match(text)
        if not m:
            if re.match(r'^\|\s*A-[A-Z0-9]+-',text): raise ValueError('unparsed finding row')
            continue
        key,group,serial=m.groups()
        if not text.rstrip().endswith('|'): raise ValueError('unterminated finding row')
        if key in seen: raise ValueError('duplicate finding '+key)
        seen.add(key);groups[group].append(int(serial))
        rows.append({'key':key,'source':source,'line':n,
                     'row_sha256':hashlib.sha256(raw).hexdigest()})
    for group,nums in groups.items():
        if sorted(nums)!=list(range(1,max(nums)+1)): raise ValueError('noncontiguous '+group)
    return rows

def unique(rows: list[dict], label: str) -> dict:
    result={}
    for row in rows:
        if row['key'] in result: raise ValueError('duplicate '+label+' '+row['key'])
        result[row['key']]=row
    return result

def join_diagnostics(rows: list[dict]) -> dict:
    groups=defaultdict(list)
    for row in rows: groups[row['key']].append(row)
    repeats={k:rs for k,rs in groups.items() if len(rs)>1}
    if set(repeats)!=set(EXPECTED_SHARED): raise ValueError('unexpected repeated L5 keys')
    for key,rs in groups.items():
        if len({r['proposal'] for r in rs})!=1: raise ValueError('conflicting L5 proposal '+key)
        if key in EXPECTED_SHARED:
            if len(rs)!=2 or rs[0]['proposal']!=EXPECTED_SHARED[key]: raise ValueError('bad shared-key join')
    return dict(groups)

def check_headlines(data: bytes, finding_keys: set, diagnostic_keys: set) -> list[dict]:
    rows=[]
    for n,raw,text in visible_lines(data):
        if not re.match(r'^\|\s*H\d+\s*\|',text): continue
        cells=[s.strip() for s in re.split(r'(?<!\\)\|',text)[1:-1]]
        if len(cells)!=6 or any(not s for s in cells): raise ValueError('headline shape')
        key,line,proposal,l5,findings,detail=cells
        if key not in HEADLINES or line!=str(HEADLINES[key]): raise ValueError('unknown/mislocated headline')
        if proposal not in {'KEEP','REWORD','RETIRE'}: raise ValueError('headline proposal')
        ds=l5.split(';');fs=findings.split(';')
        if not set(ds)<=diagnostic_keys or not set(fs)<=finding_keys: raise ValueError('dangling headline reference')
        rows.append({'key':key,'atlas_line':int(line),'proposal':proposal,'l5':ds,
                     'finding_keys':fs,'annex_line':n,'row_sha256':hashlib.sha256(raw).hexdigest()})
    d=unique(rows,'headline')
    if set(d)!=set(HEADLINES): raise ValueError('headline catalogue incomplete')
    return rows

def package(root: Path) -> dict:
    treatments=[];diagnostics=[];edges=[];sources=[]
    for path,blob in PINNED_TABLES.items():
        p=root/path
        if p.is_symlink(): raise ValueError('symlink input')
        data=p.read_bytes();sources.append({'path':path,**verify(data,blob)})
        treatments.extend(scan_findings(data,path))
        if 'SNAPSHOT' in path: continue
        for n,raw,text in visible_lines(data):
            m=DIAG.match(text)
            if m: diagnostics.append({'key':m[1],'atlas_line':int(m[2]),'proposal':m[3],
                                      'path':path,'line':n,'row_sha256':hashlib.sha256(raw).hexdigest()})
            e=EDGE.match(text)
            if e: edges.append({'key':path+'#'+e[1],'local_key':e[1],'path':path,'line':n,'row_sha256':hashlib.sha256(raw).hexdigest()})
    t=unique(treatments,'treatment');d=join_diagnostics(diagnostics);unique(edges,'use-work-row')
    headlines=check_headlines((root/ANNEX).read_bytes(),set(t),set(d))
    return {'inputs':sources,'treatments':treatments,'diagnostic_occurrences':diagnostics,
            'diagnostic_joins':d,'use_work_rows':edges,'headlines':headlines}

def g0_payloads(source_dir: Path | None, repo: Path | None) -> tuple[dict,dict,list]:
    data={};ids={};errors=[]
    for key,(ref,path,blob,name) in G0.items():
        try:
            if source_dir is not None:
                p=source_dir/name
                if p.is_symlink(): raise ValueError('symlink detached input')
                b=p.read_bytes();mode='DETACHED_BLOB_VERIFIED'
            elif repo is not None:
                proc=subprocess.run(['git','-C',str(repo),'show',f'{ref}:{path}'],capture_output=True,timeout=30)
                if proc.returncode: raise ValueError('Git object unavailable: '+ref+':'+path)
                b=proc.stdout;mode='GIT_REF_PATH_AND_BLOB_VERIFIED'
            else: raise ValueError('No full-input source selected')
            ids[key]={'ref':ref,'path':path,'mode':mode,**verify(b,blob)};data[key]=b
        except (OSError,ValueError,UnicodeError,subprocess.TimeoutExpired) as e:
            errors.append({'input':key,'error':str(e)})
    return data,ids,errors

def census(audit: bytes,self_review: bytes,treatment_keys: set) -> dict:
    rows=scan_findings(audit,'audit')+scan_findings(self_review,'self_review')
    source=unique(rows,'source');observed=dict(Counter(r['source'] for r in rows))
    for key in DECLARED: observed.setdefault(key,0)
    return {'historically_declared':DECLARED,'observed':observed,
            'count_difference':{k:DECLARED[k]-observed[k] for k in DECLARED},
            'source_only_keys':sorted(set(source)-treatment_keys),
            'treatment_only_keys':sorted(treatment_keys-set(source)),
            'source_row_count':len(rows),'source_rows':rows,
            'denominator_correction':'NOT_AUTOMATIC','scientific_coverage':'NOT_ASSESSED'}

def probe(root: Path, source_dir: Path | None=None,repo: Path | None=None) -> tuple[dict,int]:
    p=package(root);data,ids,errors=g0_payloads(source_dir,repo)
    d=p['diagnostic_joins'];proposals=Counter(rs[0]['proposal'] for rs in d.values())
    report={'schema':'atlas-cross-domain/1','status':'SESSION_NONCANONICAL','package_check':'IDENTITY_AND_STRUCTURE_PASS',
      'package_counts':{'treatments':len(p['treatments']),'l5_occurrences':len(p['diagnostic_occurrences']),
          'l5_distinct_keys':len(d),'distinct_l5_proposals':dict(sorted(proposals.items())),
          'use_work_rows':len(p['use_work_rows']),'headlines':len(p['headlines'])},
      'treatment_groups':dict(sorted(Counter(re.match(r'A-(.+)-\d+$',r['key'])[1] for r in p['treatments']).items())),
      'shared_l5':{k:p['diagnostic_joins'][k] for k in sorted(EXPECTED_SHARED)},
      'headline_ledger':p['headlines'],'package_inputs':p['inputs'],
      'g0':{'verified_inputs':ids,'input_errors':errors,'state':'EXECUTION_BLOCKED_MISSING_OR_INVALID_INPUTS'},
      'independent_acceptances':0,'owner_decisions':'NOT_ASSERTED','source_coverage':'NOT_ASSESSED',
      'semantic_edge_coverage':'NOT_ASSESSED','G8':'NOT_READY'}
    if {'audit','self_review'}<=data.keys():
        report['g0']['census']=census(data['audit'],data['self_review'],{r['key'] for r in p['treatments']})
    if errors: return report,2
    json.loads(data['manifest'].decode('utf-8'))
    text=data['atlas'].decode('utf-8')
    cardinalities={k:text.count(v) for k,v in ANCHORS.items()}
    report['g0']['anchor_cardinalities']=cardinalities
    live_heads={m[1]:n for n,_,s in visible_lines(data['atlas']) if (m:=re.match(r'^(H\d+)\s',s))}
    report['g0']['source_headline_locations']=live_heads
    c=report['g0']['census']
    issues=any(c['count_difference'].values()) or c['source_only_keys'] or c['treatment_only_keys']
    issues=bool(issues or any(n!=1 for n in cardinalities.values()) or live_heads!=HEADLINES)
    report['g0']['state']='DISCREPANCY_REVIEW_REQUIRED' if issues else 'EXACT_IDENTITY_AND_ROW_ACCOUNTING_PASS'
    return report,3 if issues else 0

def capture(repo: Path,target: Path) -> None:
    data,ids,errors=g0_payloads(None,repo)
    if errors: raise ValueError(json.dumps(errors,ensure_ascii=False))
    with zipfile.ZipFile(target,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for key in G0: z.writestr(G0[key][3],data[key])
        z.writestr('capture_receipt.json',json.dumps({'scope':'Five pinned source objects only; no scientific verdict','inputs':ids},indent=2)+'\n')
    print(json.dumps({'captured_inputs':5,'archive':str(target),'archive_identity':ident(target.read_bytes()),'G0_census':'NOT_RUN_BY_CAPTURE'},indent=2))

class Tests(unittest.TestCase):
    def test_empty_hash(self): self.assertEqual(ident(b'')['git_blob'],'e69de29bb2d1d6434b8b29ae775ad8c2e48c5391')
    def test_hash_failure(self):
        with self.assertRaises(ValueError): verify(b'x','0'*40)
    def test_utf8_failure(self):
        with self.assertRaises(UnicodeError): verify(b'\xff',ident(b'\xff')['git_blob'])
    def test_reference_not_row(self): self.assertEqual(scan_findings(b'A-X-01 reference\n','x'),[])
    def test_valid(self): self.assertEqual(scan_findings(b'| A-X-01 | a |\n','x')[0]['key'],'A-X-01')
    def test_duplicate(self):
        with self.assertRaises(ValueError): scan_findings(b'| A-X-01 | a |\n'*2,'x')
    def test_serial_gap(self):
        with self.assertRaises(ValueError): scan_findings(b'| A-X-01 | a |\n| A-X-03 | a |\n','x')
    def test_malformed(self):
        with self.assertRaises(ValueError): scan_findings(b'| A-X-bad | a |\n','x')
    def test_unterminated_row(self):
        with self.assertRaises(ValueError): scan_findings(b'| A-X-01 | a\n','x')
    def test_fence(self): self.assertEqual(scan_findings(b'```md\n| A-X-01 | a |\n```\n','x'),[])
    def test_long_fence(self): self.assertEqual(scan_findings(b'````md\n```\n| A-X-01 | a |\n````\n','x'),[])
    def test_unclosed_fence(self):
        with self.assertRaises(ValueError): scan_findings(b'~~~\n','x')
    def test_raw_line_hash(self):
        b='| A-X-01 | β |\r\n'.encode();self.assertEqual(scan_findings(b,'x')[0]['row_sha256'],hashlib.sha256(b).hexdigest())
    def test_cross_duplicate(self):
        with self.assertRaises(ValueError): unique([{'key':'x'},{'key':'x'}],'fixture')
    def test_count_report_not_abort(self):
        r=census(b'| A-X-01 | a |\n',b'| A-Y-01 | a |\n',{'A-X-01','A-Y-01'})
        self.assertEqual(r['observed'],{'audit':1,'self_review':1});self.assertEqual(r['count_difference']['audit'],347)
    def test_source_only(self): self.assertEqual(census(b'| A-X-01 | a |\n',b'',set())['source_only_keys'],['A-X-01'])
    def test_treatment_only(self): self.assertEqual(census(b'',b'',{'A-X-01'})['treatment_only_keys'],['A-X-01'])
    @staticmethod
    def joins(): return [{'key':k,'proposal':p} for k,p in EXPECTED_SHARED.items() for _ in range(2)]
    def test_shared_ok(self): self.assertEqual(len(join_diagnostics(self.joins())),4)
    def test_shared_conflict(self):
        r=self.joins();r[-1]['proposal']='KEEP'
        with self.assertRaises(ValueError): join_diagnostics(r)
    def test_shared_missing(self):
        with self.assertRaises(ValueError): join_diagnostics(self.joins()[:-1])
    def test_shared_extra(self):
        with self.assertRaises(ValueError): join_diagnostics(self.joins()+[{'key':'OTHER','proposal':'KEEP'}]*2)
    @staticmethod
    def heads(): return '\n'.join(f'| {k} | {v} | REWORD | L5.X | A-X-01 | scoped |' for k,v in HEADLINES.items()).encode()
    def test_heads(self): self.assertEqual(len(check_headlines(self.heads(),{'A-X-01'},{'L5.X'})),11)
    def test_unknown_head(self):
        with self.assertRaises(ValueError): check_headlines(self.heads()+b'\n| H3 | 46 | KEEP | L5.X | A-X-01 | no |',{'A-X-01'},{'L5.X'})
    def test_bad_headline_link(self):
        with self.assertRaises(ValueError): check_headlines(self.heads(),{'A-X-01'},set())
    def test_bad_finding_link(self):
        with self.assertRaises(ValueError): check_headlines(self.heads(),set(),{'L5.X'})
    def test_legacy_use_key(self): self.assertEqual(EDGE.match('| E01 | body |')[1],'E01')
    def test_domain_use_key(self): self.assertEqual(EDGE.match('| D4A-E18 | body |')[1],'D4A-E18')
    def test_use_keys_are_path_qualified(self): self.assertEqual(len(unique([{'key':'D1#E01'},{'key':'D2#E01'}],'uses')),2)
    def test_missing_inputs_fail(self):
        d,i,e=g0_payloads(None,None);self.assertEqual((d,i,len(e)),({},{},5))


    @staticmethod
    def synthetic_sources(directory):
        audit=b'| A-X-01 | actual |\n'
        review=b'| A-Y-01 | actual |\n'
        lines=['']*54
        for key,line in HEADLINES.items(): lines[line-1]=key+' scoped'
        atlas=('\n'.join(lines)+'\n'+'\n'.join(ANCHORS.values())+'\n').encode()
        files={'audit':audit,'self_review':review,'atlas':atlas,'manifest':b'{}','method':b'method\n'}
        specs={}
        for key,b in files.items():
            name=key+'.txt';(directory/name).write_bytes(b)
            specs[key]=('fixture','fixture/'+name,ident(b)['git_blob'],name)
        return files,specs
    def test_detached_valid_identity(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);files,specs=self.synthetic_sources(root)
            with patch.dict(G0,specs,clear=True):
                data,ids,errs=g0_payloads(root,None)
            self.assertEqual(data,files);self.assertFalse(errs);self.assertEqual(len(ids),5)
    def test_detached_changed_identity(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);files,specs=self.synthetic_sources(root);(root/'audit.txt').write_bytes(b'changed')
            with patch.dict(G0,specs,clear=True):
                data,ids,errs=g0_payloads(root,None)
            self.assertNotIn('audit',data);self.assertEqual(len(errs),1)
    def test_detached_missing_identity(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);files,specs=self.synthetic_sources(root);(root/'method.txt').unlink()
            with patch.dict(G0,specs,clear=True):
                data,ids,errs=g0_payloads(root,None)
            self.assertEqual(errs[0]['input'],'method');self.assertEqual(len(data),4)
    def test_capture_refuses_overwrite(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'exists.zip';p.write_bytes(b'KEEP')
            with patch(__name__+'.g0_payloads',return_value=({k:b'' for k in G0},{},[])):
                with self.assertRaises(FileExistsError): capture(Path(d),p)
            self.assertEqual(p.read_bytes(),b'KEEP')
    @staticmethod
    def synthetic_package():
        return {'treatments':[{'key':'A-X-01'},{'key':'A-Y-01'}],
                'diagnostic_occurrences':[], 'diagnostic_joins':{k:[{'proposal':v}] for k,v in EXPECTED_SHARED.items()},
                'use_work_rows':[],'headlines':[],'inputs':[]}
    def test_probe_count_mismatch_exit3(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);files,specs=self.synthetic_sources(root)
            with patch.dict(G0,specs,clear=True),patch(__name__+'.package',return_value=self.synthetic_package()):
                report,code=probe(root,root)
            self.assertEqual(code,3);self.assertEqual(report['g0']['census']['observed'],{'audit':1,'self_review':1})
            self.assertEqual(report['G8'],'NOT_READY')
    def test_probe_matching_fixture_still_not_ready(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);files,specs=self.synthetic_sources(root)
            with patch.dict(G0,specs,clear=True),patch.dict(DECLARED,{'audit':1,'self_review':1},clear=True),patch(__name__+'.package',return_value=self.synthetic_package()):
                report,code=probe(root,root)
            self.assertEqual(code,0);self.assertEqual(report['G8'],'NOT_READY');self.assertEqual(report['independent_acceptances'],0)
    def test_probe_partial_is_not_pass(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);files,specs=self.synthetic_sources(root);(root/'atlas.txt').unlink()
            with patch.dict(G0,specs,clear=True),patch(__name__+'.package',return_value=self.synthetic_package()):
                report,code=probe(root,root)
            self.assertEqual(code,2);self.assertIn('census',report['g0']);self.assertIn('BLOCKED',report['g0']['state'])


def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path);ap.add_argument('--source-dir',type=Path);ap.add_argument('--git-repo',type=Path)
    ap.add_argument('--capture',type=Path);ap.add_argument('--self-test',action='store_true')
    a=ap.parse_args()
    if a.self_test:
        r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Tests));return 0 if r.wasSuccessful() else 1
    if a.source_dir is not None and a.git_repo is not None: ap.error('choose source-dir or git-repo')
    try:
        if a.capture:
            if a.git_repo is None: ap.error('--capture requires --git-repo')
            capture(a.git_repo,a.capture);return 0
        if a.root is None: ap.error('--root required')
        result,code=probe(a.root,a.source_dir,a.git_repo)
        result['execution_exit_code']=code
        print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2));return code
    except (OSError,ValueError,UnicodeError,KeyError) as e:
        print(json.dumps({'state':'INPUT_OR_STRUCTURE_ERROR','error':str(e),'G8':'NOT_READY'},ensure_ascii=False),file=sys.stderr);return 2

if __name__=='__main__': raise SystemExit(main())
