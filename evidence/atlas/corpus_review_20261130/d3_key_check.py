#!/usr/bin/env python3
"""Read-only D3 preparation-key checks; not proof or semantic coverage certification."""
from __future__ import annotations
import argparse
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest
from collections import Counter

SCHEMA = 'atlas-d3-keys/1'
FINDINGS = {f'A-RECOG-{n:02}' for n in range(1, 25)}
L5 = dict(zip(['RECOG.R-L1b', 'RECOG.R-L2', 'RECOG.R-L5', 'RECOG.R-L6',
               'RECOG.R-R2', 'RECOG.R-Y1', 'RECOG.R-Y2', 'RECOG.R-D1'], range(841, 849)))
PROPOSALS = dict(zip(L5, ['KEEP','REWORD','KEEP','REWORD','REWORD','KEEP','KEEP','REWORD']))
EDGES = {f'D3-E{n:02}' for n in range(1, 13)}
ROUTES = {'COVERAGE','ATLAS_UPDATE','OWNER_REFERRAL','RETAIN_SCOPE','EVIDENCE_MAP',
          'USE_MAP','ATLAS_GUARD','SESSION_REFERRAL','PROOF_CLARIFICATION'}
REL = Path('records/atlas')
ANNEX = REL / 'ATLAS_CONSOLIDATION_D3_20261203.md'
TABLES = [REL / 'ATLAS_CONSOLIDATION_INITIAL_D1_D2_SNAPSHOT_20261203.md',
          REL / 'ATLAS_CONSOLIDATION_D1_20261203.md',
          REL / 'ATLAS_CONSOLIDATION_D2_20261203.md', ANNEX]
EXPECTED_BATCHES = [
    {f'A-METH-{n:02}' for n in range(1,13)} | {f'A-ATLAS-{n:02}' for n in range(1,7)},
    {f'A-PROG-{n:02}' for n in range(1,17)} | {f'A-OFN-{n:02}' for n in range(1,28)} | {f'A-RRF-{n:02}' for n in range(1,13)},
    {f'A-DYAD-{n:02}' for n in range(1,25)} | {f'A-NUMGEN-{n:02}' for n in range(1,25)} | {f'A-DZT-{n:02}' for n in range(1,18)},
    FINDINGS,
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
        if cells and re.match(r'^(A-|RECOG\.R-|D3-E)', cells[0]):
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
    l = [r for r in table if r[0].startswith('RECOG.R-')]
    e = [r for r in table if r[0].startswith('D3-E')]
    require_keys([r[0] for r in f], FINDINGS, 'findings')
    require_keys([r[0] for r in l], set(L5), 'L5')
    require_keys([r[0] for r in e], EDGES, 'edges')
    for r in table:
        if len(r) != 4 or any(not c for c in r): raise ValueError('tracked row must have four nonempty cells')
    for key, state, route, detail in f:
        if state != 'DRAFT_TREATMENT': raise ValueError('unapproved finding state')
        if not set(route.split('+')) <= ROUTES: raise ValueError('unknown route')
    for key, line, proposal, detail in l:
        if line != str(L5[key]): raise ValueError('wrong source line')
        if proposal != PROPOSALS[key]: raise ValueError('unexpected L5 proposal')
    for key, basis, endpoint, detail in e:
        if basis not in {'DIRECT','AUDIT'}: raise ValueError('unsupported evidence label')
    return {'finding_count':len(f), 'l5_count':len(l), 'edge_work_rows':len(e),
            'l5_proposals':dict(Counter(r[2] for r in l)),
            'independent_acceptances':0, 'semantic_coverage':'NOT_TESTED',
            'source_census_G0':'PENDING', 'readiness':'NOT_READY'}

def synthetic() -> str:
    r = [f'| {k} | DRAFT_TREATMENT | RETAIN_SCOPE | synthetic detail |' for k in sorted(FINDINGS)]
    r += [f'| {k} | {L5[k]} | {PROPOSALS[k]} | synthetic detail |' for k in L5]
    r += [f'| {k} | AUDIT | synthetic producer -> consumer | synthetic detail |' for k in sorted(EDGES)]
    return '\n'.join(r) + '\n'

class Controls(unittest.TestCase):
    def test_valid(self): self.assertEqual(validate(synthetic())['finding_count'],24)
    def rejects(self, text):
        with self.assertRaises(ValueError): validate(text)
    def test_missing_finding(self): self.rejects('\n'.join(synthetic().splitlines()[1:]))
    def test_duplicate_finding(self): self.rejects(synthetic()+synthetic().splitlines()[0]+'\n')
    def test_unknown_finding(self): self.rejects(synthetic().replace('A-RECOG-01','A-RECOG-25'))
    def test_adopted_state(self): self.rejects(synthetic().replace('DRAFT_TREATMENT','ADOPTED',1))
    def test_unknown_route(self): self.rejects(synthetic().replace('RETAIN_SCOPE','CLOSE_SCIENCE',1))
    def test_missing_l5(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| RECOG.R-L1b ')))
    def test_duplicate_l5(self): self.rejects(synthetic()+next(x for x in synthetic().splitlines() if x.startswith('| RECOG.R-L1b ')))
    def test_wrong_line(self): self.rejects(synthetic().replace('| 841 |','| 840 |'))
    def test_wrong_proposal(self): self.rejects(synthetic().replace('| KEEP |','| RETIRE |',1))
    def test_missing_edge(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| D3-E01 ')))
    def test_duplicate_edge(self): self.rejects(synthetic()+next(x for x in synthetic().splitlines() if x.startswith('| D3-E01 ')))
    def test_bad_evidence(self): self.rejects(synthetic().replace('| AUDIT |','| PROOF_CLOSED |',1))
    def test_empty_field(self): self.rejects(synthetic().replace('| synthetic detail |','|  |',1))
    def test_wrong_shape(self): self.rejects(synthetic().replace('| synthetic detail |','| extra | synthetic detail |',1))
    def test_unterminated_row(self): self.rejects(synthetic().replace('| synthetic detail |','| synthetic detail',1))
    def test_fenced_example_ignored(self): self.assertEqual(validate(synthetic()+'```text\n| A-FAKE-01 |\n```\n')['finding_count'],24)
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
        for path, expected in zip(TABLES, EXPECTED_BATCHES):
            keys=[r[0] for r in rows((root/path).read_text(encoding='utf-8')) if r[0].startswith('A-')]
            require_keys(keys,expected,str(path)); all_keys.extend(keys)
            manifests.append({'path':path.as_posix(),**identity(root/path),'finding_count':len(keys)})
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
