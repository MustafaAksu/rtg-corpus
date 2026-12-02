#!/usr/bin/env python3
"""Negative controls for tools/stream_log.py on synthetic logs in a throwaway git repository.

    python tools/test_stream_log.py      exit 0 only if every case gives its expected exit code
"""
import os, subprocess, sys, tempfile

TOOL = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'stream_log.py')
A, B = 'GPTTSTOWN01', 'CLDTSTOWN01'
SEG1 = (f'# T 0001\n\n### 00001 | {A} | JOIN | B0\nx\n\n### 00002 | {A} | CHECKPOINT | B1\n'
        f'IDS: {A}\n\n### 00003 | {B} | JOIN | B2\ny\n\n### 00004 | {A} | CHECKPOINT | B3\nIDS: {A}, {B}\n')
SEG2 = (f'# T 0002\n\n### 00005 | {B} | CHECKPOINT | B4\nIDS: {A}, {B}\n\n### 00006 | {A} | NOTE | B5\nz\n')


def sh(repo, *a):
    subprocess.run(['git', '-C', repo, *a], check=True, capture_output=True)


def build(tmp, main_files, live_steps):
    """main gets main_files; branch 'live' gets successive commits of {path: text}."""
    r = tempfile.mkdtemp(dir=tmp)
    sh(r, 'init', '-q', '-b', 'main')
    sh(r, 'config', 'user.email', 't@t'); sh(r, 'config', 'user.name', 't')
    os.makedirs(os.path.join(r, 'records/tst'), exist_ok=True)
    open(os.path.join(r, 'README'), 'w').write('r\n')
    for p, t in main_files.items():
        open(os.path.join(r, p), 'w', newline='').write(t)
    sh(r, 'add', '-A'); sh(r, 'commit', '-qm', 'main')
    sh(r, 'checkout', '-q', '-b', 'live')
    for i, step in enumerate(live_steps):
        for p, t in step.items():
            fp = os.path.join(r, p)
            if t is None:
                os.remove(fp)
            else:
                open(fp, 'w', newline='').write(t)
        sh(r, 'add', '-A'); sh(r, 'commit', '-qm', f's{i}', '--allow-empty')
    return r


def run(r, *extra):
    return subprocess.run([sys.executable, TOOL, *extra, '--repo', r, '--ref', 'live',
                           '--stream', 'tst', '--main', 'main'], capture_output=True, text=True)


P1, P2 = 'records/tst/TST_STREAM_0001.md', 'records/tst/TST_STREAM_0002.md'
good = [{P1: SEG1}, {P2: SEG2}]
CASES = [
    ('clean two-segment log', {P1: SEG1}, good, [], 0),
    ('resume projects checkpoint+tail', {P1: SEG1}, good, ['resume'], 0),
    ('after 5 projects one entry', {P1: SEG1}, good, ['after', '5'], 0),
    ('BASE >= SEQ', {}, [{P1: SEG1}, {P2: SEG2.replace('NOTE | B5', 'NOTE | B6')}], [], 1),
    ('literal IDS disagrees with JOINs', {}, [{P1: SEG1.replace(f'IDS: {A}, {B}', f'IDS: {A}')}], [], 1),
    ('duplicate SEQ', {}, [{P1: SEG1}, {P2: SEG2.replace('00006', '00005')}], [], 2),
    ('missing SEQ', {}, [{P1: SEG1}, {P2: SEG2.replace('00006', '00007')}], [], 2),
    ('unparsable header', {}, [{P1: SEG1}, {P2: SEG2 + '### 7 | x\n'}], [], 2),
    ('write before JOIN', {}, [{P1: SEG1.replace(f'00003 | {B} | JOIN', f'00003 | {B} | NOTE')}], [], 2),
    ('active prefix rewritten', {}, [{P1: SEG1}, {P2: SEG2}, {P2: SEG2.replace('\nz\n', '\nZ\n') + 'more\n'}], [], 2),
    ('frozen segment differs from main', {P1: SEG1}, [{P1: SEG1.replace('\nx\n', '\nX\n')}, {P2: SEG2}], [], 2),
    ('segment numbering gap', {}, [{P1: SEG1}, {'records/tst/TST_STREAM_0003.md': SEG2}], [], 2),
    ('TIER2 withholds projection', {}, [{P1: SEG1}, {P2: SEG2.replace('00006', '00005')}], ['resume'], 2),
    ('no log', {}, [{}], [], 3),
    ('cursor beyond last SEQ', {}, good, ['after', '99'], 3),
    ('resume without checkpoint', {}, [{P1: f'### 00001 | {A} | JOIN | B0\nx\n'}], ['resume'], 3),
]


def main():
    bad = 0
    with tempfile.TemporaryDirectory() as tmp:
        for name, mainf, steps, extra, want in CASES:
            r = build(tmp, mainf, steps)
            got = run(r, *extra)
            ok = got.returncode == want
            if extra[:1] == ['resume'] and want == 0:
                ok = ok and '### 00005' in got.stdout and '### 00004' not in got.stdout
            if extra[:1] == ['after'] and want == 0:
                ok = ok and '### 00006' in got.stdout and '### 00005' not in got.stdout
            if 'withholds' in name:
                ok = ok and '### 0000' not in got.stdout
            bad += not ok
            print(f"{'PASS' if ok else 'FAIL'}  {name}: exit {got.returncode} (want {want})")
        # --trusted: a later rewrite of bytes verified at an earlier commit
        r = build(tmp, {}, [{P1: SEG1}, {P1: SEG1.replace('\nx\n', '\nQ\n')}])
        trusted = subprocess.run(['git', '-C', r, 'rev-parse', 'live~1'], capture_output=True, text=True).stdout.strip()
        got = run(r, '--trusted', trusted)
        ok = got.returncode == 2
        bad += not ok
        print(f"{'PASS' if ok else 'FAIL'}  trusted bytes not a prefix: exit {got.returncode} (want 2)")
    print('ALL PASS' if not bad else f'{bad} FAILED')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
