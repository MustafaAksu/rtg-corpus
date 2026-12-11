#!/usr/bin/env python3
"""Read-only D5 preparation accounting; not a source census or science checker."""
from __future__ import annotations
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import sys
import unittest

SCHEMA = 'atlas-d5-keys/1'
REL = Path('records/atlas')
ANNEX = REL / 'ATLAS_CONSOLIDATION_D5_20261203.md'
NAMES = ['INITIAL_D1_D2_SNAPSHOT', 'D1', 'D2', 'D3', 'D4A', 'D4B', 'D5']
TABLES = [REL / f'ATLAS_CONSOLIDATION_{n}_20261203.md' for n in NAMES]
BATCHES = [dict(METH=12, ATLAS=6), dict(PROG=16, OFN=27, RRF=12),
           dict(DYAD=24, NUMGEN=24, DZT=17), dict(RECOG=24),
           dict(TRIAD=24, GEN=26, ER2B=14, FMS=16, RER=18), dict(UVM=20),
           dict(TDRG=24, AZ=11)]
EXPECTED = [{f'A-{g}-{n:02}' for g, count in b.items() for n in range(1, count+1)}
            for b in BATCHES]
FINDINGS = EXPECTED[-1]
PRESERVED = ['ce930f59ef365127630623f9478d2c1a17b94350',
             '3f089280811944d601b8b415da54d3cc3ca82798',
             'd37ccd3a01a387894818e16c70caeb107f9f550f',
             'c1a2e0c844a8d4f46501174a43e5c00acf7f8ea5',
             '824bf4fcb182d5900513cbbec4378db662f8f64f',
             '3b1409b98f15f6ff460d323909bf9da9dfc6e8ed']
L5_NAMES = ['TDRG.G10','TDRG.G11','AZ.A5','D5.X1','D5.X3','NUMGEN.N-R1','NUMGEN.N-S2']
L5 = dict(zip(L5_NAMES, range(1390, 1397)))
KEEP = {'TDRG.G10','AZ.A5','NUMGEN.N-S2'}
PROPOSALS = {key: 'KEEP' if key in KEEP else 'REWORD' for key in L5}
SHARED = {'AZ.A5','NUMGEN.N-R1','NUMGEN.N-S2'}
EDGES = {f'D5-E{n:02}' for n in range(1, 15)}
ROUTES = {'COVERAGE','ATLAS_UPDATE','RETAIN_SCOPE','USE_MAP','EVIDENCE_MAP',
          'OWNER_REFERRAL','ATLAS_GUARD','SESSION_REFERRAL','MAINTENANCE'}


def rows(text: str) -> list[list[str]]:
    result = []; fence = None
    for line in text.splitlines():
        marker = re.match(r'^\s*(`{3,}|~{3,})', line)
        if marker:
            char = marker[1][0]
            if fence is None: fence = char
            elif fence == char: fence = None
            continue
        if fence or not line.startswith('|'): continue
        cells = [c.strip() for c in re.split(r'(?<!\\)\|', line)[1:]]
        if cells and cells[-1] == '': cells.pop()
        if cells and (cells[0].startswith(('A-', 'D5-')) or cells[0] in L5):
            if not line.rstrip().endswith('|'): raise ValueError('unterminated tracked row')
            result.append(cells)
    if fence: raise ValueError('unclosed code fence')
    return result


def exact_keys(actual: list[str], expected: set[str], label: str) -> None:
    if len(actual) != len(set(actual)): raise ValueError(label+': duplicate key')
    if set(actual) != expected: raise ValueError(label+': key-set mismatch')


def validate(text: str) -> dict:
    table = rows(text)
    exact_keys([r[0] for r in table], FINDINGS | set(L5) | EDGES, 'D5 catalogue')
    for row in table:
        if len(row) != 4 or any(not c for c in row): raise ValueError('shape/empty cell')
        key, a, b, detail = row
        if key in FINDINGS:
            if a != 'DRAFT_TREATMENT': raise ValueError('unapproved status')
            if not set(b.split('+')) <= ROUTES: raise ValueError('unknown route')
        elif key in L5:
            if a != str(L5[key]) or b != PROPOSALS[key]: raise ValueError('L5 mismatch')
        elif a not in {'DIRECT','AUDIT'}: raise ValueError('unsupported evidence label')
    return dict(new_original_findings=35, l5_domain_occurrences=7,
                l5_proposals=dict(Counter(PROPOSALS.values())), selected_use_rows=14,
                independent_acceptances=0, source_census_G0='PENDING',
                semantic_coverage='NOT_TESTED', owner_certificate_replay='NOT_RUN',
                readiness='NOT_READY')


def identity(path: Path) -> dict:
    data = path.read_bytes()
    return dict(bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                git_blob=hashlib.sha1(b'blob '+str(len(data)).encode()+b'\0'+data).hexdigest())


def check_identity(index: int, observed: str) -> None:
    if index < len(PRESERVED) and observed != PRESERVED[index]:
        raise ValueError('preserved treatment-home bytes changed')


def l5_rows(text: str) -> list[tuple[str, str]]:
    out = []
    for line in text.splitlines():
        if not line.startswith('|'): continue
        c = [s.strip() for s in re.split(r'(?<!\\)\|',line)[1:-1]]
        if len(c) == 4 and c[1].isdigit() and c[2] in {'KEEP','REWORD','RETIRE'}:
            out.append((c[0],c[2]))
    return out


def check_l5_repeats(all_rows: list[tuple[str,str]]) -> dict:
    counts = Counter(k for k, p in all_rows)
    repeated = {k for k, n in counts.items() if n > 1}
    if repeated != SHARED or any(counts[k] != 2 for k in SHARED):
        raise ValueError('cross-domain alias multiplicity mismatch')
    for key in SHARED:
        if {p for k,p in all_rows if k == key} != {PROPOSALS[key]}:
            raise ValueError('cross-domain proposal mismatch')
    if len(all_rows) != 91 or len(counts) != 88: raise ValueError('L5 occurrence census mismatch')
    return dict(l5_work_occurrences=91, distinct_literal_l5_keys=88,
                repeated_cross_domain_keys=sorted(SHARED))


def fixture() -> str:
    return '\n'.join([f'| {k} | DRAFT_TREATMENT | RETAIN_SCOPE | fixture |' for k in sorted(FINDINGS)] +
                     [f'| {k} | {L5[k]} | {PROPOSALS[k]} | fixture |' for k in L5] +
                     [f'| {k} | AUDIT | producer -> receiver | fixture |' for k in sorted(EDGES)])


class Controls(unittest.TestCase):
    def bad(self, text):
        with self.assertRaises(ValueError): validate(text)
    def test_valid(self): self.assertEqual(validate(fixture())['new_original_findings'],35)
    def test_missing_finding(self): self.bad('\n'.join(fixture().splitlines()[1:]))
    def test_duplicate_finding(self): self.bad(fixture()+'\n'+fixture().splitlines()[0])
    def test_unknown_finding(self): self.bad(fixture().replace('A-AZ-01','A-AZ-99'))
    def test_status_promotion(self): self.bad(fixture().replace('DRAFT_TREATMENT','ACCEPTED',1))
    def test_unknown_route(self): self.bad(fixture().replace('RETAIN_SCOPE','ADOPT',1))
    def test_empty_detail(self): self.bad(fixture().replace('| fixture |','| |',1))
    def test_extra_cell(self): self.bad(fixture().replace('| fixture |','| x | y |',1))
    def test_unterminated_row(self): self.bad(fixture().replace('| fixture |','| fixture',1))
    def test_unclosed_fence(self): self.bad(fixture()+'\n```')
    def test_fenced_decoy(self): self.assertEqual(validate(fixture()+'\n```\n'+fixture()+'\n```')['l5_domain_occurrences'],7)
    def test_missing_l5(self): self.bad('\n'.join(l for l in fixture().splitlines() if not l.startswith('| AZ.A5 |')))
    def test_wrong_l5_line(self): self.bad(fixture().replace('| 1390 |','| 1 |'))
    def test_wrong_l5_disposition(self): self.bad(fixture().replace('| 1390 | KEEP |','| 1390 | RETIRE |'))
    def test_duplicate_l5(self): self.bad(fixture()+'\n| AZ.A5 | 1392 | KEEP | fixture |')
    def test_missing_edge(self): self.bad('\n'.join(l for l in fixture().splitlines() if not l.startswith('| D5-E14 |')))
    def test_bad_edge_basis(self): self.bad(fixture().replace('| AUDIT |','| PROVED |',1))
    def test_unknown_edge(self): self.bad(fixture()+'\n| D5-E99 | AUDIT | p -> r | fixture |')
    def test_changed_predecessor(self):
        with self.assertRaises(ValueError): check_identity(0,'0'*40)
    def test_preserved_predecessor(self): check_identity(5,PRESERVED[5])
    def test_union_duplicate(self):
        keys=sorted(set().union(*EXPECTED))
        with self.assertRaises(ValueError): exact_keys(keys+[keys[0]],set(keys),'union')
    def test_union_missing(self):
        keys=sorted(set().union(*EXPECTED))
        with self.assertRaises(ValueError): exact_keys(keys[:-1],set(keys),'union')


    @staticmethod
    def alias_fixture():
        return [(f'OTHER{n}', 'KEEP') for n in range(85)] + [(k,PROPOSALS[k]) for k in sorted(SHARED) for _ in range(2)]
    def test_valid_alias_join(self):
        self.assertEqual(check_l5_repeats(self.alias_fixture())['distinct_literal_l5_keys'],88)
    def test_alias_proposal_conflict(self):
        data=self.alias_fixture(); data[-1]=(data[-1][0],'RETIRE')
        with self.assertRaises(ValueError): check_l5_repeats(data)
    def test_alias_multiplicity_loss(self):
        data=self.alias_fixture(); data[-1]=('NEW','KEEP')
        with self.assertRaises(ValueError): check_l5_repeats(data)


def main() -> int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--root',type=Path); parser.add_argument('--self-test',action='store_true')
    args=parser.parse_args()
    if args.self_test:
        result=unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(Controls))
        return 0 if result.wasSuccessful() else 1
    if args.root is None: parser.error('--root or --self-test required')
    try:
        root=args.root.resolve(); report=validate((root/ANNEX).read_text(encoding='utf-8'))
        all_keys=[]; inputs=[]; diagnostics=[]
        for i,(path,expected) in enumerate(zip(TABLES,EXPECTED)):
            text=(root/path).read_text(encoding='utf-8')
            keys=[r[0] for r in rows(text) if r[0].startswith('A-')]
            exact_keys(keys,expected,path.as_posix())
            ident=identity(root/path); check_identity(i,ident['git_blob'])
            all_keys.extend(keys); inputs.append(dict(path=path.as_posix(),finding_count=len(keys),**ident))
            if i: diagnostics.extend(l5_rows(text))
        exact_keys(all_keys,set().union(*EXPECTED),'package treatment union')
        report.update(check_l5_repeats(diagnostics))
        report.update(schema=SCHEMA,catalogue_check='PASS',package_treatment_union=len(all_keys),
                      remaining_against_declared_354=354-len(all_keys),
                      denominator_source_census='UNVERIFIED_PENDING_G0',
                      selected_use_work_rows_all_batches=88,inputs=inputs,script=identity(Path(__file__)))
        print(json.dumps(report,indent=2,ensure_ascii=False,sort_keys=True)); return 0
    except (OSError,UnicodeError,ValueError) as exc:
        print(f'{SCHEMA}: FAIL: {exc}',file=sys.stderr); return 2


if __name__ == '__main__':
    raise SystemExit(main())
