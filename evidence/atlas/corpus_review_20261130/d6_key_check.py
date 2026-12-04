#!/usr/bin/env python3
"""Read-only D6 preparation accounting. Not G0, proof, or semantic certification."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest
from zipfile import ZipFile
import d5_key_check as prior

SCHEMA = 'atlas-d6-keys/1'
ANNEX = prior.REL / 'ATLAS_CONSOLIDATION_D6_20261203.md'
FINDINGS = {f'A-{g}-{n:02}' for g, total in [('PREL',21),('LEG',17)] for n in range(1,total+1)}
TABLES = prior.TABLES + [ANNEX]
EXPECTED = prior.EXPECTED + [FINDINGS]
PRESERVED = prior.PRESERVED + ['37eae49a33bd744ff5bf4fb58428d83da72eccec']
L5 = {'PREL.P1':1527,'LEGACY.Y1':1527,'PROG.G6':1527,
      'LEGACY.Y2':1528,'PREL.P2':1528,'LEGACY.Y3':1529,'PREL.P3':1529,
      'PREL.P4':1530,'LEGACY.Y5':1531,'PREL.P5':1532,'PREL.P6':1533,
      'LEGACY.Y4':1533,'PREL.P7':1534,'LEGACY.Y6':1535,'PREL.P8':1536,
      'D6.X1':1537,'D6.X2':1538}
RETIRE = {'LEGACY.Y2','PREL.P2'}
KEEP = {'PREL.P6','LEGACY.Y4','PREL.P7','LEGACY.Y6','PREL.P8','D6.X1','D6.X2'}
PROPOSALS = {k: 'RETIRE' if k in RETIRE else 'KEEP' if k in KEEP else 'REWORD' for k in L5}
EDGES = {f'D6-E{n:02}' for n in range(1,15)}
SHARED = prior.SHARED | {'PROG.G6'}
SOURCE_IDENTITIES = {
 'RTG_PRE_LEGACY_DSN_v0_8.md': ('b8187f457becb0a5a6bdb591407986c1f8cc3ec3',
                              '22ecf37869cd1192b7fc3a13efe364d6cc2644928f4ecf5afe38e0ad8b95a446'),
 'RTG_L0_L1_L2_BRIDGE_LEGACY_DSN_v0_7.md': ('e3ada31d86d7a0a5d33b39f96f22ddb80b6b79d1',
                              '3b707c90eb5e048717513c6ba161b738d0d1d4cd341eb0a125fb15779afd7e13')}


def rows(text: str) -> list[list[str]]:
    out=[]; fence=None
    for line in text.splitlines():
        m=re.match(r'^\s*(`{3,}|~{3,})',line)
        if m:
            char=m[1][0]
            if fence is None: fence=char
            elif fence==char: fence=None
            continue
        if fence or not line.startswith('|'): continue
        cells=[v.strip() for v in re.split(r'(?<!\\)\|',line)[1:]]
        if cells and not cells[-1]: cells.pop()
        if cells and (cells[0].startswith(('A-','D6-')) or cells[0] in L5):
            if not line.rstrip().endswith('|'): raise ValueError('unterminated tracked row')
            out.append(cells)
    if fence: raise ValueError('unclosed code fence')
    return out


def validate(text: str) -> dict:
    table=rows(text)
    prior.exact_keys([r[0] for r in table], FINDINGS|set(L5)|EDGES, 'D6 catalogue')
    for row in table:
        if len(row)!=4 or any(not c for c in row): raise ValueError('shape/empty cell')
        k,a,b,detail=row
        if k in FINDINGS:
            if a!='DRAFT_TREATMENT': raise ValueError('status promotion')
            if not set(b.split('+')) <= prior.ROUTES: raise ValueError('unknown route')
        elif k in L5:
            if a!=str(L5[k]) or b!=PROPOSALS[k]: raise ValueError('L5 line/proposal')
        elif a not in {'DIRECT','AUDIT'}: raise ValueError('edge basis')
    return {'new_original_key_treatments':38,'l5_occurrences':17,
            'l5_physical_loci':len(set(L5.values())),
            'l5_proposals':dict(Counter(PROPOSALS.values())), 'selected_use_work_rows':14,
            'independent_acceptances':0,'source_census_G0':'PENDING',
            'semantic_coverage':'NOT_TESTED','owner_certificate_replay':'NOT_RUN',
            'readiness':'NOT_READY'}


def count_boundary(keys: list[str]) -> dict:
    union=set().union(*EXPECTED)
    prior.exact_keys(keys,union,'package treatment union')
    return {'package_treatment_union':len(keys),'historically_declared_denominator':354,
            'unallocated_count_difference':354-len(keys),
            'difference_status':'UNALLOCATED_PENDING_G0_NOT_AN_IDENTIFIED_FINDING',
            'complete_source_census':'NOT_ASSERTED'}


def check_preserved(index: int, observed: str) -> None:
    if index < len(PRESERVED) and observed!=PRESERVED[index]:
        raise ValueError('predecessor treatment-home changed')


def check_l5(all_rows: list[tuple[str,str]]) -> dict:
    counts=Counter(k for k,_ in all_rows)
    if {k for k,n in counts.items() if n>1}!=SHARED: raise ValueError('unexpected repeated key')
    for k in SHARED:
        if counts[k]!=2: raise ValueError('shared multiplicity')
        expected='REWORD' if k=='PROG.G6' else prior.PROPOSALS[k]
        if {p for key,p in all_rows if key==k}!={expected}: raise ValueError('shared proposal conflict')
    if len(all_rows)!=108 or len(counts)!=104: raise ValueError('L5 occurrence count')
    return {'all_l5_occurrences':108,'all_distinct_literal_l5_keys':104,
            'shared_cross_domain_keys':sorted(SHARED)}


def check_sources(directory: Path) -> list[dict]:
    result=[]
    for name,(blob,sha) in SOURCE_IDENTITIES.items():
        ident=prior.identity(directory/name)
        if ident['git_blob']!=blob or ident['sha256']!=sha: raise ValueError('source identity '+name)
        result.append({'name':name,**ident})
    return result


def check_zip(path: Path) -> dict:
    with ZipFile(path) as z:
        manifest=json.loads(z.read('package_files.json'))
        if manifest['commit']!='3179ae598e80d19a2e05039c1fb00094c9522477':
            raise ValueError('incoming commit')
        for name,expected in manifest['files'].items():
            b=z.read(name)
            observed={'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),
                      'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}
            if observed!=expected: raise ValueError('incoming identity '+name)
    return {'listed_files_verified':len(manifest['files']),'commit':manifest['commit']}


def fixture() -> str:
    return '\n'.join([f'| {k} | DRAFT_TREATMENT | RETAIN_SCOPE | fixture |' for k in sorted(FINDINGS)]+
        [f'| {k} | {L5[k]} | {PROPOSALS[k]} | fixture |' for k in L5]+
        [f'| {k} | AUDIT | producer -> receiver | fixture |' for k in sorted(EDGES)])


class Controls(unittest.TestCase):
    def bad(self,text):
        with self.assertRaises(ValueError): validate(text)
    def test_valid(self): self.assertEqual(validate(fixture())['new_original_key_treatments'],38)
    def test_missing_finding(self): self.bad('\n'.join(fixture().splitlines()[1:]))
    def test_duplicate_finding(self): self.bad(fixture()+'\n'+fixture().splitlines()[0])
    def test_padding_key(self): self.bad(fixture()+'\n| A-LEG-18 | DRAFT_TREATMENT | RETAIN_SCOPE | pad |')
    def test_unknown_key(self): self.bad(fixture().replace('A-PREL-01','A-PREL-99'))
    def test_status_promotion(self): self.bad(fixture().replace('DRAFT_TREATMENT','ACCEPTED',1))
    def test_unknown_route(self): self.bad(fixture().replace('RETAIN_SCOPE','ADOPT',1))
    def test_empty(self): self.bad(fixture().replace('| fixture |','| |',1))
    def test_extra_cell(self): self.bad(fixture().replace('| fixture |','| x | y |',1))
    def test_unterminated(self): self.bad(fixture().replace('| fixture |','| fixture',1))
    def test_unclosed_fence(self): self.bad(fixture()+'\n```')
    def test_fenced_decoy(self): self.assertEqual(validate(fixture()+'\n```\n'+fixture()+'\n```')['l5_occurrences'],17)
    def test_missing_l5(self): self.bad('\n'.join(l for l in fixture().splitlines() if not l.startswith('| PROG.G6 |')))
    def test_bad_l5_line(self): self.bad(fixture().replace('| 1527 |','| 1 |',1))
    def test_bad_l5_proposal(self): self.bad(fixture().replace('| 1527 | REWORD |','| 1527 | RETIRE |',1))
    def test_duplicate_l5(self): self.bad(fixture()+'\n| PROG.G6 | 1527 | REWORD | fixture |')
    def test_missing_edge(self): self.bad('\n'.join(l for l in fixture().splitlines() if not l.startswith('| D6-E14 |')))
    def test_edge_proof_label(self): self.bad(fixture().replace('| AUDIT |','| PROVED |',1))
    def test_unknown_edge(self): self.bad(fixture()+'\n| D6-E99 | AUDIT | p -> r | fixture |')
    def test_preserved(self): check_preserved(6,PRESERVED[6])
    def test_changed_preserved(self):
        with self.assertRaises(ValueError): check_preserved(6,'0'*40)
    def test_unallocated_difference(self):
        r=count_boundary(sorted(set().union(*EXPECTED)))
        self.assertEqual((r['package_treatment_union'],r['unallocated_count_difference']),(353,1))
        self.assertEqual(r['complete_source_census'],'NOT_ASSERTED')
    def test_union_duplicate(self):
        keys=sorted(set().union(*EXPECTED))
        with self.assertRaises(ValueError): count_boundary(keys+[keys[0]])
    def test_union_missing(self):
        keys=sorted(set().union(*EXPECTED))
        with self.assertRaises(ValueError): count_boundary(keys[:-1])
    @staticmethod
    def aliases():
        return [(f'OTHER{n}','KEEP') for n in range(100)]+[(k,'REWORD' if k=='PROG.G6' else prior.PROPOSALS[k]) for k in sorted(SHARED) for _ in range(2)]
    def test_l5_joins(self): self.assertEqual(check_l5(self.aliases())['all_distinct_literal_l5_keys'],104)
    def test_l5_conflict(self):
        data=self.aliases();data[-1]=(data[-1][0],'RETIRE')
        with self.assertRaises(ValueError): check_l5(data)
    def test_l5_missing_repeat(self):
        data=self.aliases();data[-1]=('NEW','KEEP')
        with self.assertRaises(ValueError): check_l5(data)


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path);parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--source-dir',type=Path);parser.add_argument('--incoming-zip',type=Path)
    a=parser.parse_args()
    if a.self_test:
        r=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
        return 0 if r.wasSuccessful() else 1
    if a.root is None: parser.error('--root or --self-test required')
    try:
        root=a.root.resolve();report=validate((root/ANNEX).read_text(encoding='utf-8'))
        keys=[];inputs=[];diagnostics=[]
        for i,(path,expected) in enumerate(zip(TABLES,EXPECTED)):
            text=(root/path).read_text(encoding='utf-8')
            found=[r[0] for r in rows(text) if r[0].startswith('A-')]
            prior.exact_keys(found,expected,str(path));ident=prior.identity(root/path)
            check_preserved(i,ident['git_blob']);keys.extend(found)
            inputs.append({'path':str(path),'finding_count':len(found),**ident})
            if i: diagnostics.extend(prior.l5_rows(text))
        report.update(count_boundary(keys));report.update(check_l5(diagnostics))
        report.update(schema=SCHEMA,catalogue_check='PASS',selected_use_work_rows_all_batches=102,
                      inputs=inputs,script=prior.identity(Path(__file__)),
                      checker_dependency=prior.identity(Path(prior.__file__)))
        report['attached_source_identity_checks']=check_sources(a.source_dir) if a.source_dir else 'NOT_RUN'
        report['incoming_package_identity_check']=check_zip(a.incoming_zip) if a.incoming_zip else 'NOT_RUN'
        print(json.dumps(report,indent=2,ensure_ascii=False,sort_keys=True));return 0
    except (OSError,ValueError,UnicodeError,KeyError) as exc:
        print(f'{SCHEMA}: FAIL: {exc}',file=sys.stderr);return 2


if __name__=='__main__':
    raise SystemExit(main())
