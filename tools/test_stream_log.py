#!/usr/bin/env python3
"""Positive fixtures and negative controls for tools/stream_log.py on throwaway git repositories.

    python tools/test_stream_log.py      exit 0 only if every case returns its expected status
"""
import os, subprocess, sys, tempfile

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stream_log.py')
A, B = 'GPTTSTOWN01', 'CLDTSTOWN01'
P1, P2, P3 = (f'records/tst/TST_STREAM_000{i}.md' for i in (1, 2, 3))
S1A = f'# T 0001\n\n### 00001 | {A} | JOIN | B0\nx\n\n### 00002 | {A} | CHECKPOINT | B1\nIDS: {A}\n\n### 00003 | {B} | JOIN | B2\ny\n'
S1 = S1A + f'\n### 00004 | {A} | CHECKPOINT | B3\nIDS: {A}, {B}\n'
S2A = f'# T 0002\n\n### 00005 | {B} | CHECKPOINT | B4\nIDS: {A}, {B}\n'
S2 = S2A + f'\n### 00006 | {A} | NOTE | B5\nz\n'
S2B = S2 + f'\n### 00007 | {B} | NOTE | B6\nw\n'
MERGE = 'MERGE'
SX = f'# T 0001\n\n### 00001 | {A} | JOIN | B0\nx\n\n### 00002 | {A} | CHECKPOINT | B1\nIDS: {A}\n'
N3, N3R, N4 = f'\n### 00003 | {A} | NOTE | B2\na\n', f'\n### 00003 | {A} | NOTE | B2\nA\n', f'\n### 00004 | {A} | NOTE | B3\nb\n'
WS = S2 + f'\n### 00007 | {B} | NOTE | B6\nsignificant spaces  \n\n'


def sh(r, *a):
    return subprocess.run(['git', '-C', r, *a], check=True, capture_output=True, text=True).stdout.strip()


def build(tmp, main_files, steps):
    """main gets main_files; branch live gets one commit per step; MERGE merges live into main (--no-ff)."""
    r = tempfile.mkdtemp(dir=tmp)
    sh(r, 'init', '-q', '-b', 'main'); sh(r, 'config', 'user.email', 't@t'); sh(r, 'config', 'user.name', 't')
    os.makedirs(os.path.join(r, 'records/tst'), exist_ok=True)
    open(os.path.join(r, 'README'), 'w').write('r\n')
    for p, t in main_files.items():
        open(os.path.join(r, p), 'w', newline='').write(t)
    sh(r, 'add', '-A'); sh(r, 'commit', '-qm', 'main')
    sh(r, 'checkout', '-q', '-b', 'live')
    for i, step in enumerate(steps):
        if step == MERGE:
            sh(r, 'checkout', '-q', 'main'); sh(r, 'merge', '-q', '--no-ff', 'live', '-m', 'merge')
            sh(r, 'checkout', '-q', 'live')
            continue
        for p, t in step.items():
            fp = os.path.join(r, p)
            if t is None:
                os.remove(fp)
            elif isinstance(t, bytes):
                open(fp, 'wb').write(t)
            else:
                open(fp, 'w', newline='').write(t)
        sh(r, 'add', '-A'); sh(r, 'commit', '-qm', f's{i}', '--allow-empty')
    return r


def run(r, *extra, main='main', ref='live'):
    return subprocess.run([sys.executable, TOOL, *extra, '--repo', r, '--ref', ref, '--stream', 'tst',
                           '--main', main], capture_output=True)


def withheld(p):
    return b'\n### ' not in b'\n' + p.stdout


GOOD = [{P1: S1}, {P2: S2}]
CASES = [
    # name, main files, live steps, extra args, expected status, extra predicate
    ('clean two segments', {P1: S1}, GOOD, [], 0, None),
    ('legal rollover from main-active prefix', {P1: S1A}, [{P1: S1}, {P2: S2}], [], 0, None),
    ('divergent post-merge continuation', {}, [{P1: S1}, {P2: S2}, MERGE, {P2: S2B}], [], 0, None),
    ('first creation, no main log', {}, GOOD, [], 0, None),
    ('resume = checkpoint + tail', {P1: S1}, GOOD, ['resume'], 0,
     lambda p: b'### 00005' in p.stdout and b'### 00004' not in p.stdout),
    ('after 0 = initial cursor', {}, GOOD, ['after', '0'], 0, lambda p: b'### 00001' in p.stdout),
    ('BASE >= SEQ', {}, [{P1: S1}, {P2: S2.replace('NOTE | B5', 'NOTE | B6')}], [], 1, None),
    ('literal IDS differs from JOINs', {}, [{P1: S1.replace(f'IDS: {A}, {B}', f'IDS: {A}')}, {P2: S2}], [], 1, None),
    ('stats on TIER1 is nonzero', {}, [{P1: S1}, {P2: S2.replace('NOTE | B5', 'NOTE | B6')}], ['stats'], 1, None),
    ('resume on TIER1 withholds', {}, [{P1: S1}, {P2: S2.replace('NOTE | B5', 'NOTE | B6')}], ['resume'], 1, withheld),
    ('duplicate SEQ', {}, [{P1: S1}, {P2: S2.replace('00006', '00005')}], [], 2, None),
    ('missing SEQ', {}, [{P1: S1}, {P2: S2.replace('00006', '00007')}], [], 2, None),
    ('unparsable header', {}, [{P1: S1}, {P2: S2 + '### 7 | x\n'}], [], 2, None),
    ('write before JOIN', {}, [{P1: S1.replace(f'00003 | {B} | JOIN', f'00003 | {B} | NOTE')}], [], 2, None),
    ('conflicting IDS lines', {}, [{P1: S1.replace(f'IDS: {A}, {B}\n', f'IDS: {A}, {B}\nIDS: {A}\n')}], ['--strict-ids-from', '1'], 2, None),
    ('active bytes rewritten in history', {}, [{P1: S1}, {P2: S2}, {P2: S2.replace('\nz\n', '\nZ\n') + 'q\n'}], [], 2, None),
    ('main-active rewritten then appended', {P1: S1A}, [{P1: S1A.replace('\nx\n', '\nX\n') + 'q\n'}], [], 2, None),
    ('frozen at main extended', {P1: S1, P2: S2A}, [{P1: S1 + 'extra\n'}, {P2: S2}], [], 2, None),
    ('frozen differs from main', {P1: S1}, [{P1: S1.replace('\nx\n', '\nX\n')}, {P2: S2}], [], 2, None),
    ('segment numbering gap', {}, [{P1: S1}, {P3: S2}], [], 2, None),
    ('empty successor', {}, [{P1: S1}, {P2: '# T 0002\n'}], [], 2, None),
    ('successor starts with NOTE', {}, [{P1: S1}, {P2: S2.replace('CHECKPOINT | B4', 'NOTE | B4')}], [], 2, None),
    ('frozen segment lacks terminal CHECKPOINT', {}, [{P1: S1A}, {P2: S2.replace('00005', '00004').replace('00006', '00005').replace('B4', 'B3').replace('B5', 'B4')}], [], 2, None),
    ('TIER2 withholds resume', {}, [{P1: S1}, {P2: S2.replace('00006', '00005')}], ['resume'], 2, withheld),
    ('no log', {}, [{}], [], 3, None),
    ('missing main ref', {}, GOOD, [], 3, None, ),
    ('after N > 0 without --trusted', {}, GOOD, ['after', '3'], 3, withheld),
    ('negative cursor', {}, GOOD, ['after', '-1'], 3, withheld),
    # R5: history edges, successor locator, initialization
    ('successor created then lost', {}, [{P1: S1, P2: S2}, {P2: None}], [], 2, None),
    ('frozen at successor creation, then extended', {P1: S1A}, [{P1: S1, P2: S2}, {P1: S1 + 'tail\n'}], [], 2, None),
    ('terminal CHECKPOINT names wrong successor', {}, [{P1: S1 + 'next TST_STREAM_0003.md\n'}, {P2: S2}], [], 2, None),
    ('terminal CHECKPOINT names right successor', {}, [{P1: S1 + 'next TST_STREAM_0002.md\n'}, {P2: S2}], [], 0, None),
    ('log not starting with JOIN | B0', {}, [{P1: f'### 00001 | PI | NOTE | B0\np\n\n### 00002 | {A} | JOIN | B1\nx\n\n### 00003 | {A} | CHECKPOINT | B2\nIDS: {A}\n'}], [], 1, None),
    ('rewrite visible in full history', {P1: SX}, [{P1: SX + N3}, {P1: SX + N3R + N4}], [], 2, None),
    ('legal atomic rollover', {P1: S1A}, [{P1: S1, P2: S2A}, {P2: S2}], [], 0, None),
    # R6: strict canonical IDS
    ('strict: repeated identical IDS lines', {}, [{P1: S1.replace(f'IDS: {A}, {B}\n', f'IDS: {A}, {B}\nIDS: {A}, {B}\n')}], ['--strict-ids-from', '1'], 1, None),
    ('strict: duplicate identity token', {}, [{P1: S1.replace(f'IDS: {A}\n', f'IDS: {A}, {A}\n')}], ['--strict-ids-from', '1'], 1, None),
    # R7: exact bytes, malformed header, HALT not masked
    ('projection keeps exact bytes', {}, [{P1: S1}, {P2: WS}], ['after', '0'], 0, lambda p: p.stdout.endswith(b'significant spaces  \n\n')),
    ('malformed header bytes', {}, [{P1: S1.encode().replace(b'00003 | ' + B.encode(), b'00003 | CLD\xffTSTOWN01')}], [], 2,
     lambda p: b'Traceback' not in p.stderr),
    # R9 and the 00098 stale-writer race
    ('all headers malformed', {}, [{P1: '### 1 | x\n### 2 | y\n'}], [], 2, None),
    ('stale writer appends to frozen predecessor', {}, [{P1: S1, P2: S2A},
      {P1: S1 + f'\n### 00006 | {B} | NOTE | B5\nstale\n', P2: S2}], [], 2, None),
    ('resume without checkpoint', {}, [{P1: f'### 00001 | {A} | JOIN | B0\nx\n'}], ['resume'], 3, None),
]


def main():
    bad = 0
    def report(name, p, want, pred=None):
        nonlocal bad
        ok = p.returncode == want and (pred is None or pred(p))
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  {name}: status {p.returncode} (want {want})")

    with tempfile.TemporaryDirectory() as tmp:
        for name, mf, steps, extra, want, pred in CASES:
            r = build(tmp, mf, steps)
            report(name, run(r, *extra, main='nosuchref' if name == 'missing main ref' else 'main'), want, pred)

        r = build(tmp, {}, [{P1: S1}, {P2: S2}, {P2: S2B}])
        t = sh(r, 'rev-parse', 'live~1')
        report('after N anchored at trusted', run(r, 'after', '6', '--trusted', t), 0,
               lambda p: b'### 00007' in p.stdout and b'### 00006' not in p.stdout)
        report('cursor beyond trusted log', run(r, 'after', '7', '--trusted', t), 3, withheld)

        r = build(tmp, {}, [{P1: S1}, {P1: S1.replace('\nx\n', '\nQ\n')}])
        report('trusted bytes not a prefix', run(r, '--trusted', 'live~1'), 2)

        r = build(tmp, {P1: S1}, [{P2: S2}, {P2: None}])
        report('trusted segment lost', run(r, '--trusted', 'live~1'), 2)

        r = build(tmp, {}, GOOD)
        report('trusted commit without log', run(r, '--trusted', 'main'), 3)

        r = build(tmp, {P1: S1}, [{P2: S2}, {P1: None, P2: None}])
        report('all segments lost against trusted', run(r, '--trusted', 'live~1'), 2)

        # R8: merge TREESAME to its first parent hides a rewrite on the second-parent edge
        r = build(tmp, {}, [{P1: SX}])
        sh(r, 'checkout', '-q', '-b', 'side'); open(os.path.join(r, P1), 'w', newline='').write(SX + N3R)
        sh(r, 'commit', '-qam', 'REWRITE'); sh(r, 'checkout', '-q', 'live')
        open(os.path.join(r, P1), 'w', newline='').write(SX + N3); sh(r, 'commit', '-qam', 'ACCEPTED')
        sh(r, 'merge', '-q', '--no-ff', '-s', 'ours', 'side', '-m', 'MERGE')
        report('TREESAME merge hides second-parent rewrite', run(r), 2)
        r2 = build(tmp, {}, [{P1: SX}])
        sh(r2, 'checkout', '-q', '-b', 'side'); open(os.path.join(r2, P1), 'w', newline='').write(SX + N3)
        sh(r2, 'commit', '-qam', 'side append'); sh(r2, 'checkout', '-q', 'live')
        sh(r2, 'merge', '-q', '--no-ff', 'side', '-m', 'MERGE')
        open(os.path.join(r2, P1), 'w', newline='').write(SX + N3 + N4); sh(r2, 'commit', '-qam', 'after merge')
        report('legal merge of an extension', run(r2), 0)

        # repair-aware: incident, restoration, later valid append
        r = build(tmp, {}, [{P1: S1, P2: S2A}, {P1: S1 + 'stale\n'}, {P1: S1}, {P2: S2}])
        report('restored incident without clearance', run(r), 2)
        report('restored incident cleared at restoration', run(r, '--cleared', 'live~1'), 0,
               lambda p: b'cleared historical incident' in p.stdout)
        report('clearance before the incident does not waive it', run(r, '--cleared', 'live~3'), 2)
        r2 = build(tmp, {}, [{P1: S1, P2: S2A}, {P1: S1 + 'stale\n'}, {P1: S1}, {P1: S1 + 'again\n', P2: S2}])
        report('incident after clearance is TIER2', run(r2, '--cleared', 'live~1'), 2)
        sh(r, 'checkout', '-q', '-b', 'other', 'main'); sh(r, 'commit', '-q', '--allow-empty', '-m', 'x')
        report('clearance not an ancestor', run(r, '--cleared', 'other'), 3)
        sh(r, 'checkout', '-q', 'live')

        r = build(tmp, {}, [{P1: S1}, {P2: S2.replace('00006', '00005')}])
        report('known HALT kept when main is missing', run(r, main='nosuchref'), 2,
               lambda p: b'UNVERIFIED:' in p.stdout and b'TIER2:' in p.stdout)

        r = build(tmp, {}, [{P1: S1, P2: S2A}, {P2: S2}])
        report('anchored cursor after atomic rollover', run(r, 'after', '5', '--trusted', 'live~1'), 0,
               lambda p: b'### 00006' in p.stdout and b'### 00005' not in p.stdout)

        r = build(tmp, {P1: SX}, [{P1: SX + N3}, {P1: SX + N3R + N4}])
        c = os.path.join(tmp, 'shallow2')
        subprocess.run(['git', 'clone', '-q', '--depth', '1', '--no-single-branch', 'file://' + r, c], check=True)
        report('shallow unanchored tail over main prefix', run(c, ref='origin/live', main='origin/main'), 3, withheld)

        r = build(tmp, {}, [{P1: S1}, {P2: S2}, {P2: S2B}])
        c = os.path.join(tmp, 'shallow')
        subprocess.run(['git', 'clone', '-q', '--depth', '1', '--no-single-branch', 'file://' + r, c], check=True)
        report('shallow history without anchor', run(c, ref='origin/live', main='origin/main'), 3)

    print('ALL PASS' if not bad else f'{bad} FAILED')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
