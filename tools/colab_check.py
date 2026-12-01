#!/usr/bin/env python3
"""Read-only integrity check for a shared stream log (CONVENTIONS §0, LOG mode).

    colab_check.py [--repo DIR] [--ref REF] [--dir records/colab] [--stem COLAB_STREAM_]
                   [--main REF]

Reads the log segments on REF (default: origin/chatgpt/colab-stream-20261201) with
`git show`; never writes. Exit code = tier:
  0  OK
  1  TIER1 sequence defect: duplicate or missing SEQ, BASE >= SEQ, unknown or re-used
     identity, checkpoint IDS inconsistent. Remedy: append a CORRECTION; appends continue.
  2  TIER2 integrity defect: unparsable entry header, active-segment prefix changed versus
     the previous commit touching it, frozen segment changed versus MAIN. Remedy: append
     HALT (or comment on the PR) with evidence; stop appending until the PI restores or
     authorizes a scoped repair.
Needs enough history for the active segment's previous commit (fetch --depth 5 or more).
"""
import argparse, re, subprocess, sys

HDR = re.compile(r'^### (\d{5}) \| (\S+) \| ([A-Z]+) \| B(\d+)$')
ID = re.compile(r'^(?:PI|(?:CLD|GPT|GEM|GRK)[A-Z]+(?:OWN|REV|PRE|AUD|TST)\d{2,})$')


def git(repo, *a, check=True):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True, text=True, encoding='utf-8')
    if check and r.returncode:
        raise RuntimeError(f"git {' '.join(a)}: {r.stderr.strip()}")
    return r.stdout if not r.returncode else None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--repo', default='.')
    ap.add_argument('--ref', default='origin/chatgpt/colab-stream-20261201')
    ap.add_argument('--dir', default='records/colab')
    ap.add_argument('--stem', default='COLAB_STREAM_')
    ap.add_argument('--main', default='origin/main')
    o = ap.parse_args()
    t1, t2 = [], []

    names = sorted(n for n in git(o.repo, 'ls-tree', '--name-only', o.ref, o.dir + '/').split()
                   if re.search(re.escape(o.stem) + r'\d{4}\.md$', n))
    if not names:
        print('TIER2: no log segment found'); return 2
    active = names[-1]

    entries = []  # (seq, id, type, base, segment, body)
    for n in names:
        text = git(o.repo, 'show', f'{o.ref}:{n}')
        cur = None
        for line in text.splitlines():
            if line.startswith('### '):
                m = HDR.match(line)
                if not m:
                    t2.append(f'{n}: unparsable header: {line!r}'); cur = None; continue
                cur = [int(m[1]), m[2], m[3], int(m[4]), n, []]
                entries.append(cur)
            elif cur is not None:
                cur[5].append(line)

    seqs = [e[0] for e in entries]
    dup = sorted({s for s in seqs if seqs.count(s) > 1})
    if dup: t1.append(f'duplicate SEQ {dup}')
    if seqs and sorted(set(seqs)) != list(range(1, max(seqs) + 1)):
        t1.append(f'missing SEQ {sorted(set(range(1, max(seqs) + 1)) - set(seqs))}')
    if seqs != sorted(seqs): t1.append('SEQ not in file order')

    joined = []
    for s, pid, typ, base, seg, body in entries:
        if base >= s: t1.append(f'{s:05d}: BASE B{base} >= SEQ')
        if not ID.match(pid): t1.append(f'{s:05d}: identity {pid} not <PLT><CODE><ROLE><NN>')
        if typ == 'JOIN':
            if pid in joined: t1.append(f'{s:05d}: identity {pid} JOINed twice')
            joined.append(pid)
        elif pid != 'PI' and pid not in joined:
            t1.append(f'{s:05d}: {pid} writes before JOIN')
        if typ == 'CHECKPOINT':
            ids = next((l[4:].strip() for l in body if l.startswith('IDS:')), None)
            if ids is not None:
                got = {x.strip() for x in ids.split(',') if x.strip()}
                if got != set(joined):
                    t1.append(f'{s:05d}: IDS {sorted(got)} != JOINs so far {sorted(joined)}')

    # active segment: previous version must be a byte prefix of the current one
    log = git(o.repo, 'log', '--format=%H', '-n', '2', o.ref, '--', active).split()
    if len(log) == 2:
        prev = git(o.repo, 'show', f'{log[1]}:{active}', check=False)
        now = git(o.repo, 'show', f'{o.ref}:{active}')
        if prev is not None and not now.startswith(prev):
            t2.append(f'{active}: prefix changed since {log[1][:8]}')
    else:
        print(f'note: no previous commit for {active} in available history; prefix not checked')

    # frozen segments must equal main where main has them
    for n in names[:-1]:
        mb = git(o.repo, 'rev-parse', f'{o.main}:{n}', check=False)
        rb = git(o.repo, 'rev-parse', f'{o.ref}:{n}')
        if mb is None:
            print(f'note: {n} not on {o.main}; frozen check skipped')
        elif mb.strip() != rb.strip():
            t2.append(f'{n}: frozen segment differs from {o.main}')

    head = git(o.repo, 'rev-parse', '--short', o.ref).strip()
    print(f'ref {o.ref} @ {head}; segments {len(names)}; active {active}; '
          f'entries {len(entries)}; last SEQ {max(seqs) if seqs else 0:05d}; identities {len(joined)}')
    for m in t2: print('TIER2:', m)
    for m in t1: print('TIER1:', m)
    tier = 2 if t2 else 1 if t1 else 0
    print(['OK', 'TIER1 sequence defect: append CORRECTION',
           'TIER2 integrity defect: append HALT, stop, PI restores'][tier])
    return tier


if __name__ == '__main__':
    sys.exit(main())
