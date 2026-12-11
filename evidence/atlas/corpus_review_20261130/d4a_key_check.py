#!/usr/bin/env python3
"""Read-only D4a preparation-key checks; not proof or semantic coverage certification."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest
from collections import Counter

SCHEMA = 'atlas-d4a-keys/1'
FINDING_COUNTS = {'TRIAD':24,'GEN':26,'ER2B':14,'FMS':16,'RER':18}
FINDINGS = {f'A-{family}-{n:02}' for family,count in FINDING_COUNTS.items() for n in range(1,count+1)}
SHARED = {f'A-GEN-{n:02}' for n in [*range(13,22),25,26]}
L5 = dict(zip(['F1','F2','F3','F4','F5','F6','F7','F8','F11','F12','F13','F14',
               'F22','F23','F24','F25','F26','F27','F28','F29','F30','F32'], range(1082,1104)))
PROPOSALS = {key: ('RETIRE' if key=='F32' else 'KEEP' if key in {'F1','F11','F12','F22','F23','F25','F30'} else 'REWORD') for key in L5}
EDGES = {f'D4A-E{n:02}' for n in range(1,19)}
ROUTES = {'COVERAGE','ATLAS_UPDATE','OWNER_REFERRAL','RETAIN_SCOPE','EVIDENCE_MAP',
          'USE_MAP','ATLAS_GUARD','SESSION_REFERRAL','PROOF_CLARIFICATION','MAINTENANCE','SHARED_D4B'}
REL = Path('records/atlas')
ANNEX = REL / 'ATLAS_CONSOLIDATION_D4A_20261203.md'
TABLES = [REL/'ATLAS_CONSOLIDATION_INITIAL_D1_D2_SNAPSHOT_20261203.md',
          REL/'ATLAS_CONSOLIDATION_D1_20261203.md',REL/'ATLAS_CONSOLIDATION_D2_20261203.md',
          REL/'ATLAS_CONSOLIDATION_D3_20261203.md',ANNEX]
PRESERVED_BLOBS = ['ce930f59ef365127630623f9478d2c1a17b94350',
                   '3f089280811944d601b8b415da54d3cc3ca82798',
                   'd37ccd3a01a387894818e16c70caeb107f9f550f',
                   'c1a2e0c844a8d4f46501174a43e5c00acf7f8ea5']
EXPECTED_BATCHES = [
    {f'A-METH-{n:02}' for n in range(1,13)} | {f'A-ATLAS-{n:02}' for n in range(1,7)},
    {f'A-PROG-{n:02}' for n in range(1,17)} | {f'A-OFN-{n:02}' for n in range(1,28)} | {f'A-RRF-{n:02}' for n in range(1,13)},
    {f'A-DYAD-{n:02}' for n in range(1,25)} | {f'A-NUMGEN-{n:02}' for n in range(1,25)} | {f'A-DZT-{n:02}' for n in range(1,18)},
    {f'A-RECOG-{n:02}' for n in range(1,25)}, FINDINGS,
]

def rows(text: str) -> list[list[str]]:
    result: list[list[str]] = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            char = marker[1][0]
            if fence is None: fence = char
            elif char == fence: fence = None
            continue
        if fence or not line.startswith('|'): continue
        # All tracked table cells intentionally avoid literal unescaped pipes.
        cells = [x.strip() for x in re.split(r'(?<!\\)\|', line)[1:]]
        if cells and cells[-1] == '': cells.pop()
        if cells and re.match(r'^(A-|F[0-9]+$|D4A-E)', cells[0]):
            if not line.rstrip().endswith('|'): raise ValueError('unterminated tracked row')
            result.append(cells)
    if fence: raise ValueError('unclosed code fence')
    return result

def require_keys(actual: list[str], expected: set[str], label: str) -> None:
    if len(actual) != len(set(actual)): raise ValueError(label + ': duplicate key')
    if set(actual) != expected: raise ValueError(label + ': key-set mismatch')

def validate(text: str) -> dict:
    table = rows(text)
    f = [r for r in table if r[0].startswith('A-')]
    l = [r for r in table if re.fullmatch(r'F[0-9]+',r[0]) is not None]
    e = [r for r in table if r[0].startswith('D4A-E')]
    require_keys([r[0] for r in f], FINDINGS, 'findings')
    require_keys([r[0] for r in l], set(L5), 'L5')
    require_keys([r[0] for r in e], EDGES, 'edges')
    for r in table:
        if len(r) != 4 or any(not c for c in r): raise ValueError('tracked row must have four nonempty cells')
    for key, state, route, detail in f:
        if state != 'DRAFT_TREATMENT': raise ValueError('unapproved finding state')
        if not set(route.split('+')) <= ROUTES: raise ValueError('unknown route')
        if ('SHARED_D4B' in route.split('+')) != (key in SHARED): raise ValueError('shared D4b flag mismatch')
    for key, line, proposal, detail in l:
        if line != str(L5[key]): raise ValueError('wrong source line')
        if proposal != PROPOSALS[key]: raise ValueError('unexpected L5 proposal')
    for key, basis, endpoint, detail in e:
        if basis not in {'DIRECT','AUDIT'}: raise ValueError('unsupported evidence label')
    return {'finding_count':len(f), 'l5_count':len(l), 'edge_work_rows':len(e),
            'l5_proposals':dict(Counter(r[2] for r in l)),
            'independent_acceptances':0, 'semantic_coverage':'NOT_TESTED',
            'source_census_G0':'PENDING', 'readiness':'NOT_READY',
            'shared_d4b_keys':sorted(SHARED), 'shared_d4b_status':'PENDING_D4B_LOCUS_PASS',
            'owner_certificate_replay':'NOT_RUN'}

def synthetic() -> str:
    r = [f'| {k} | DRAFT_TREATMENT | {"SHARED_D4B+RETAIN_SCOPE" if k in SHARED else "RETAIN_SCOPE"} | synthetic detail |' for k in sorted(FINDINGS)]
    r += [f'| {k} | {L5[k]} | {PROPOSALS[k]} | synthetic detail |' for k in L5]
    r += [f'| {k} | AUDIT | synthetic producer -> consumer | synthetic detail |' for k in sorted(EDGES)]
    return '\n'.join(r) + '\n'

class Controls(unittest.TestCase):
    def test_valid(self): self.assertEqual(validate(synthetic())['finding_count'],98)
    def rejects(self, text):
        with self.assertRaises(ValueError): validate(text)
    def test_missing_finding(self): self.rejects('\n'.join(synthetic().splitlines()[1:]))
    def test_duplicate_finding(self): self.rejects(synthetic()+synthetic().splitlines()[0]+'\n')
    def test_unknown_finding(self): self.rejects(synthetic().replace('A-TRIAD-01','A-TRIAD-25'))
    def test_adopted_state(self): self.rejects(synthetic().replace('DRAFT_TREATMENT','ADOPTED',1))
    def test_unknown_route(self): self.rejects(synthetic().replace('RETAIN_SCOPE','CLOSE_SCIENCE',1))
    def test_missing_l5(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| F1 ')))
    def test_duplicate_l5(self): self.rejects(synthetic()+next(x for x in synthetic().splitlines() if x.startswith('| F1 ')))
    def test_wrong_line(self): self.rejects(synthetic().replace('| 1082 |','| 1081 |'))
    def test_wrong_proposal(self): self.rejects(synthetic().replace('| KEEP |','| RETIRE |',1))
    def test_missing_edge(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| D4A-E01 ')))
    def test_duplicate_edge(self): self.rejects(synthetic()+next(x for x in synthetic().splitlines() if x.startswith('| D4A-E01 ')))
    def test_bad_evidence(self): self.rejects(synthetic().replace('| AUDIT |','| PROOF_CLOSED |',1))
    def test_empty_field(self): self.rejects(synthetic().replace('| synthetic detail |','|  |',1))
    def test_wrong_shape(self): self.rejects(synthetic().replace('| synthetic detail |','| extra | synthetic detail |',1))
    def test_unterminated_row(self): self.rejects(synthetic().replace('| synthetic detail |','| synthetic detail',1))
    def test_fenced_example_ignored(self): self.assertEqual(validate(synthetic()+'```text\n| A-FAKE-01 |\n```\n')['finding_count'],98)
    def test_missing_shared_flag(self): self.rejects(synthetic().replace('SHARED_D4B+RETAIN_SCOPE','RETAIN_SCOPE',1))
    def test_wrong_shared_flag(self): self.rejects(synthetic().replace('| A-ER2B-01 | DRAFT_TREATMENT | RETAIN_SCOPE |','| A-ER2B-01 | DRAFT_TREATMENT | SHARED_D4B+RETAIN_SCOPE |'))
    def test_unclosed_fence(self): self.rejects(synthetic()+'```text\n')

def identity(path: Path) -> dict:
    b = path.read_bytes()
    return {'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest(),
            'git_blob':hashlib.sha1(b'blob '+str(len(b)).encode()+b'\0'+b).hexdigest()}

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--root',type=Path)
    ap.add_argument('--self-test',action='store_true')
    ns=ap.parse_args()
    if ns.self_test:
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
        return 0 if result.wasSuccessful() else 1
    if ns.root is None: ap.error('--root or --self-test is required')
    root=ns.root.resolve()
    try:
        report=validate((root/ANNEX).read_text(encoding='utf-8'))
        all_keys=[]; manifests=[]
        for index,(path,expected) in enumerate(zip(TABLES,EXPECTED_BATCHES)):
            keys=[r[0] for r in rows((root/path).read_text(encoding='utf-8')) if r[0].startswith('A-')]
            require_keys(keys,expected,str(path)); all_keys.extend(keys)
            ident=identity(root/path)
            if index<len(PRESERVED_BLOBS) and ident['git_blob']!=PRESERVED_BLOBS[index]:
                raise ValueError('preserved preparation input changed: '+str(path))
            manifests.append({'path':path.as_posix(),**ident,'finding_count':len(keys)})
        require_keys(all_keys,set().union(*EXPECTED_BATCHES),'package union')
        report.update({'schema':SCHEMA,'catalogue_check':'PASS','package_treatment_union':len(all_keys),
                       'remaining_of_354':354-len(all_keys),'inputs':manifests,
                       'script':identity(Path(__file__))})
        print(json.dumps(report,indent=2,ensure_ascii=False,sort_keys=True))
        return 0
    except (OSError, UnicodeError, ValueError) as exc:
        print(f'{SCHEMA}: FAIL: {exc}',file=sys.stderr)
        return 2
if __name__=='__main__': raise SystemExit(main())
