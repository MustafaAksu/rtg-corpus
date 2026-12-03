#!/usr/bin/env python3
"""Read-only D4b preparation checks, not scientific proof or semantic coverage."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest

SCHEMA = 'atlas-d4b-keys/1'
FINDINGS = {f'A-UVM-{n:02}' for n in range(1, 21)}
SHARED = {f'D4B-G{n:02}': f'A-GEN-{n:02}' for n in [*range(13, 22), 25, 26]}
L5_KEYS = ['GEN.D3','GEN.D5','GEN.D6','GEN.D7','GEN.D17'] + [f'OPENM.U{n}' for n in range(1, 12)]
L5 = dict(zip(L5_KEYS, range(1239, 1255)))
PROPOSALS = {key: ('RETIRE' if key in {'OPENM.U8','OPENM.U9'} else
                   'KEEP' if key in {'GEN.D17','OPENM.U4','OPENM.U5','OPENM.U11'} else
                   'REWORD') for key in L5}
EDGES = {f'D4B-E{n:02}' for n in range(1, 15)}
CONTRACT = {f'D4B-C{n:02}' for n in range(1, 9)}
ROUTES = {'COVERAGE','ATLAS_UPDATE','RETAIN_SCOPE','USE_MAP','EVIDENCE_MAP',
          'OWNER_REFERRAL','ATLAS_GUARD','SESSION_REFERRAL','MAINTENANCE'}
REL = Path('records/atlas')
ANNEX = REL / 'ATLAS_CONSOLIDATION_D4B_20261203.md'
TABLES = [REL / 'ATLAS_CONSOLIDATION_INITIAL_D1_D2_SNAPSHOT_20261203.md',
          REL / 'ATLAS_CONSOLIDATION_D1_20261203.md',
          REL / 'ATLAS_CONSOLIDATION_D2_20261203.md',
          REL / 'ATLAS_CONSOLIDATION_D3_20261203.md',
          REL / 'ATLAS_CONSOLIDATION_D4A_20261203.md', ANNEX]
PRESERVED_BLOBS = ['ce930f59ef365127630623f9478d2c1a17b94350',
                   '3f089280811944d601b8b415da54d3cc3ca82798',
                   'd37ccd3a01a387894818e16c70caeb107f9f550f',
                   'c1a2e0c844a8d4f46501174a43e5c00acf7f8ea5',
                   '824bf4fcb182d5900513cbbec4378db662f8f64f']
BATCH_COUNTS = [dict(METH=12, ATLAS=6), dict(PROG=16, OFN=27, RRF=12),
                dict(DYAD=24, NUMGEN=24, DZT=17), dict(RECOG=24),
                dict(TRIAD=24, GEN=26, ER2B=14, FMS=16, RER=18), dict(UVM=20)]
EXPECTED_BATCHES = [{f'A-{family}-{n:02}' for family, count in batch.items()
                     for n in range(1, count+1)} for batch in BATCH_COUNTS]


def rows(text: str) -> list[list[str]]:
    """Parse tracked four-cell tables and the three-cell SG-M-7 catalogue."""
    result = []
    fence = None
    for line in text.splitlines():
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            char = marker[1][0]
            if fence is None:
                fence = char
            elif char == fence:
                fence = None
            continue
        if fence or not line.startswith('|'):
            continue
        cells = [x.strip() for x in re.split(r'(?<!\\)\|', line)[1:]]
        if cells and cells[-1] == '':
            cells.pop()
        if cells and re.match(r'^(A-|D4B-|GEN\.D|OPENM\.U)', cells[0]):
            if not line.rstrip().endswith('|'):
                raise ValueError('unterminated tracked row')
            result.append(cells)
    if fence:
        raise ValueError('unclosed code fence')
    return result


def require_keys(actual: list[str], expected: set[str], label: str) -> None:
    if len(actual) != len(set(actual)):
        raise ValueError(label + ': duplicate key')
    if set(actual) != expected:
        raise ValueError(label + ': key-set mismatch')


def validate(text: str) -> dict:
    table = rows(text)
    finding = [r for r in table if r[0].startswith('A-')]
    shared = [r for r in table if r[0].startswith('D4B-G')]
    l5 = [r for r in table if re.match(r'^(GEN\.D|OPENM\.U)', r[0])]
    edges = [r for r in table if r[0].startswith('D4B-E')]
    contract = [r for r in table if r[0].startswith('D4B-C')]
    known = FINDINGS | set(SHARED) | set(L5) | EDGES | CONTRACT
    require_keys([r[0] for r in table], known, 'all tracked rows')
    for group, expected, label in [(finding,FINDINGS,'findings'), (shared,set(SHARED),'shared'),
                                    (l5,set(L5),'L5'), (edges,EDGES,'edges'),
                                    (contract,CONTRACT,'contract')]:
        require_keys([r[0] for r in group], expected, label)
    for r in table:
        expected_length = 3 if r[0] in CONTRACT else 4
        if len(r) != expected_length or any(not c for c in r):
            raise ValueError('wrong table shape or empty cell')
    for key, state, route, detail in finding:
        if state != 'DRAFT_TREATMENT':
            raise ValueError('unapproved finding state')
        if not set(route.split('+')) <= ROUTES:
            raise ValueError('unknown treatment route')
    for key, original, state, detail in shared:
        if original != SHARED[key] or state != 'DRAFT_LOCUS':
            raise ValueError('wrong shared reference or status')
    for key, line, proposal, detail in l5:
        if line != str(L5[key]) or proposal != PROPOSALS[key]:
            raise ValueError('wrong L5 line or proposal')
    for key, basis, endpoint, detail in edges:
        if basis not in {'DIRECT','AUDIT'}:
            raise ValueError('unsupported evidence label')
    return dict(new_original_findings=len(finding), shared_gen_loci=len(shared),
                shared_new_finding_count=0, shared_status='DRAFT_LOCUS_NOT_ACCEPTANCE',
                l5_count=len(l5), edge_work_rows=len(edges), target_contract_rows=len(contract),
                l5_proposals=dict(Counter(r[2] for r in l5)), independent_acceptances=0,
                source_census_G0='PENDING', semantic_coverage='NOT_TESTED',
                owner_certificate_replay='NOT_RUN', readiness='NOT_READY')


def identity(path: Path) -> dict:
    data = path.read_bytes()
    return dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())


def verify_preserved(index: int, actual: str) -> None:
    if index < len(PRESERVED_BLOBS) and actual != PRESERVED_BLOBS[index]:
        raise ValueError('preserved preparation input changed')


def synthetic() -> str:
    lines = [f'| {key} | DRAFT_TREATMENT | RETAIN_SCOPE | synthetic detail |' for key in sorted(FINDINGS)]
    lines += [f'| {key} | {original} | DRAFT_LOCUS | synthetic detail |' for key, original in SHARED.items()]
    lines += [f'| {key} | {L5[key]} | {PROPOSALS[key]} | synthetic detail |' for key in L5]
    lines += [f'| {key} | AUDIT | synthetic producer -> consumer | synthetic detail |' for key in sorted(EDGES)]
    lines += [f'| {key} | synthetic dependency | synthetic action |' for key in sorted(CONTRACT)]
    return '\n'.join(lines)+'\n'


class Controls(unittest.TestCase):
    def rejects(self, text: str) -> None:
        with self.assertRaises(ValueError):
            validate(text)
    def test_valid(self): self.assertEqual(validate(synthetic())['new_original_findings'],20)
    def test_missing_finding(self): self.rejects('\n'.join(synthetic().splitlines()[1:]))
    def test_duplicate_finding(self): self.rejects(synthetic()+synthetic().splitlines()[0]+'\n')
    def test_unknown_finding(self): self.rejects(synthetic().replace('A-UVM-01','A-UVM-21'))
    def test_adopted_state(self): self.rejects(synthetic().replace('DRAFT_TREATMENT','ADOPTED',1))
    def test_unknown_route(self): self.rejects(synthetic().replace('RETAIN_SCOPE','CLOSE_SCIENCE',1))
    def test_missing_shared(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| D4B-G13 ')))
    def test_wrong_shared_original(self): self.rejects(synthetic().replace('A-GEN-13','A-GEN-12'))
    def test_accepted_shared(self): self.rejects(synthetic().replace('DRAFT_LOCUS','ACCEPTED',1))
    def test_recounted_shared(self): self.rejects(synthetic().replace('| D4B-G13 |','| A-GEN-13 |'))
    def test_missing_l5(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| GEN.D3 ')))
    def test_duplicate_l5(self): self.rejects(synthetic()+next(x for x in synthetic().splitlines() if x.startswith('| GEN.D3 ')))
    def test_wrong_l5_line(self): self.rejects(synthetic().replace('| 1239 |','| 1238 |'))
    def test_wrong_l5_proposal(self): self.rejects(synthetic().replace('| RETIRE |','| KEEP |',1))
    def test_missing_edge(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| D4B-E01 ')))
    def test_bad_evidence(self): self.rejects(synthetic().replace('| AUDIT |','| PROOF_CLOSED |',1))
    def test_missing_contract(self): self.rejects('\n'.join(x for x in synthetic().splitlines() if not x.startswith('| D4B-C01 ')))
    def test_duplicate_contract(self): self.rejects(synthetic()+next(x for x in synthetic().splitlines() if x.startswith('| D4B-C01 ')))
    def test_empty_field(self): self.rejects(synthetic().replace('| synthetic detail |','| |',1))
    def test_wrong_shape(self): self.rejects(synthetic().replace('| synthetic detail |','| extra | detail |',1))
    def test_unterminated_row(self): self.rejects(synthetic().replace('| synthetic detail |','| synthetic detail',1))
    def test_fenced_example_ignored(self): self.assertEqual(validate(synthetic()+'```text\n| A-FAKE-01 |\n```\n')['new_original_findings'],20)
    def test_unclosed_fence(self): self.rejects(synthetic()+'```text\n')
    def test_preservation_guard(self):
        verify_preserved(0,PRESERVED_BLOBS[0])
        with self.assertRaises(ValueError): verify_preserved(0,'0'*40)
    def test_cross_batch_duplicate(self):
        with self.assertRaises(ValueError): require_keys(['A-UVM-01','A-UVM-01'],{'A-UVM-01'},'union')
    def test_shared_count_is_zero(self): self.assertEqual(validate(synthetic())['shared_new_finding_count'],0)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path)
    parser.add_argument('--self-test',action='store_true')
    args = parser.parse_args()
    if args.self_test:
        test = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
        return 0 if test.wasSuccessful() else 1
    if args.root is None:
        parser.error('--root or --self-test required')
    try:
        root = args.root.resolve()
        report = validate((root/ANNEX).read_text(encoding='utf-8'))
        all_keys = []; inputs = []
        for index,(path,expected) in enumerate(zip(TABLES,EXPECTED_BATCHES)):
            keys = [r[0] for r in rows((root/path).read_text(encoding='utf-8')) if r[0].startswith('A-')]
            require_keys(keys,expected,str(path))
            ident = identity(root/path)
            verify_preserved(index,ident['git_blob'])
            all_keys.extend(keys)
            inputs.append(dict(path=path.as_posix(),finding_count=len(keys),**ident))
        require_keys(all_keys,set().union(*EXPECTED_BATCHES),'package union')
        report.update(schema=SCHEMA,catalogue_check='PASS',package_treatment_union=len(all_keys),
                      remaining_of_354=354-len(all_keys),inputs=inputs,script=identity(Path(__file__)))
        print(json.dumps(report,indent=2,ensure_ascii=False,sort_keys=True))
        return 0
    except (OSError,UnicodeError,ValueError) as exc:
        print(f'{SCHEMA}: FAIL: {exc}',file=sys.stderr)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
