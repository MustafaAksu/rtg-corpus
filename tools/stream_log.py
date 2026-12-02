#!/usr/bin/env python3
"""Read-only integrity check and context projection for a shared stream LOG (CONVENTIONS §0).

    stream_log.py check  --ref REF (--stream KEY | --dir D --stem S) [--main REF] [--trusted COMMIT]
    stream_log.py resume ...          latest valid CHECKPOINT + every later entry
    stream_log.py after N ...         entries with SEQ > N (unseen entries for a known cursor)
    stream_log.py stats ...           counts and sizes per segment and type

Every mode first pins REF to one commit and runs all checks on raw bytes; projections are
printed only when the check is OK. Nothing is written. Exit code:
  0 OK  ·  1 TIER1 (logical defect, entries unambiguous: append CORRECTION)
  2 TIER2 (integrity/ambiguity: append HALT, stop, PI restores)
  3 UNVERIFIED (git error, missing history, empty log, missing anchor) — never treated as OK.

--stream KEY sets --dir records/<key> and --stem <KEY upper>_STREAM_ (COLAB and private
repositories: pass --dir/--stem). --trusted COMMIT: a commit whose log bytes were verified
earlier; each segment there must be a byte prefix of the pinned one. --strict-ids-from SEQ:
checkpoints from that SEQ on must carry a literal `IDS:` line of identities only (TIER1 if not);
without it, format variants are notes (CONVENTIONS §0: historical variants are not incidents
while identities stay unambiguous). A literal IDS list that disagrees with the JOINs is TIER1. Blind-review scope is the caller's duty: decide permitted inputs before
running any projection.
"""
import argparse, re, subprocess, sys

HDR = re.compile(rb'^### (\d{5}) \| (\S+) \| ([A-Z]+) \| B(\d+)$')
ID = re.compile(r'^(?:PI|(?:CLD|GPT|GEM|GRK)[A-Z0-9]+(?:OWN|REV|PRE|AUD|TST)\d{2,})$')
SEG = re.compile(r'(\d{4})\.md$')


class Unverified(Exception):
    pass


def git(repo, *a, ok=False):
    r = subprocess.run(['git', '-C', repo, *a], capture_output=True)
    if r.returncode:
        if ok:
            return None
        raise Unverified(f"git {' '.join(a)}: {r.stderr.decode(errors='replace').strip()}")
    return r.stdout


def blob(repo, commit, path, ok=False):
    return git(repo, 'cat-file', 'blob', f'{commit}:{path}', ok=ok)


def parse(text, name, t2):
    """Split raw bytes into entries [seq, id, type, base, segment, header, body-bytes]."""
    out, cur = [], None
    for line in text.split(b'\n'):
        if line.startswith(b'### '):
            m = HDR.match(line.rstrip(b'\r'))
            if not m:
                t2.append(f'{name}: unparsable header {line[:80]!r}')
                cur = None
                continue
            cur = [int(m[1]), m[2].decode(), m[3].decode(), int(m[4]), name, line, []]
            out.append(cur)
        elif cur is not None:
            cur[6].append(line)
    for e in out:
        e[6] = b'\n'.join(e[6]).rstrip()
    return out


def load(o):
    t1, t2, notes = [], [], []
    pin = git(o.repo, 'rev-parse', '--verify', o.ref + '^{commit}').decode().strip()
    listing = git(o.repo, 'ls-tree', '--name-only', pin, o.dir + '/').decode().split()
    names = sorted(n for n in listing if n.rsplit('/', 1)[-1].startswith(o.stem) and SEG.search(n))
    if not names:
        raise Unverified(f'no {o.stem}NNNN.md under {o.dir} at {pin[:8]}')
    nums = [int(SEG.search(n)[1]) for n in names]
    if nums != list(range(1, len(nums) + 1)):
        t2.append(f'segment numbering not contiguous from 0001: {nums}')
    raw = {n: blob(o.repo, pin, n) for n in names}

    entries = []
    for n in names:
        entries += parse(raw[n], n, t2)
    if not entries:
        raise Unverified('log has no entries')

    seqs = [e[0] for e in entries]
    dup = sorted({s for s in seqs if seqs.count(s) > 1})
    gap = sorted(set(range(1, max(seqs) + 1)) - set(seqs))
    if dup: t2.append(f'duplicate SEQ {dup}')
    if gap: t2.append(f'missing SEQ {gap}')
    if seqs != sorted(seqs): t2.append('SEQ not in file order')

    # segment boundaries: frozen segment ends with CHECKPOINT; successor continues SEQ
    for i, n in enumerate(names[:-1]):
        seg = [e for e in entries if e[4] == n]
        nxt = [e for e in entries if e[4] == names[i + 1]]
        if not seg or seg[-1][2] != 'CHECKPOINT':
            t1.append(f'{n}: frozen segment does not end with a CHECKPOINT')
        if seg and nxt and nxt[0][0] != seg[-1][0] + 1:
            t2.append(f'{names[i + 1]}: first SEQ {nxt[0][0]} does not follow {seg[-1][0]}')

    joined = []
    for s, pid, typ, base, seg, hdr, body in entries:
        if base >= s: t1.append(f'{s:05d}: BASE B{base} >= SEQ')
        if not ID.match(pid): t2.append(f'{s:05d}: identity {pid!r} not <PLT><CODE><ROLE><NN>')
        if typ == 'JOIN':
            if pid in joined: t2.append(f'{s:05d}: identity {pid} JOINed twice')
            joined.append(pid)
        elif pid != 'PI' and pid not in joined:
            t2.append(f'{s:05d}: {pid} writes before its JOIN')
        if typ == 'CHECKPOINT':
            ids = [l for l in body.split(b'\n') if l.startswith(b'IDS:')]
            if not ids:
                (t1 if o.strict_ids_from and s >= o.strict_ids_from else notes).append(f'{s:05d}: CHECKPOINT without literal IDS line')
                continue
            got = {x.strip() for x in ids[0][4:].decode().split(',') if x.strip()}
            if not all(ID.match(x) for x in got):
                (t1 if o.strict_ids_from and s >= o.strict_ids_from else notes).append(f'{s:05d}: IDS line holds non-identity text')
                got = {x.split()[0].rstrip('.;') for x in got if x.split()}
                got = {x for x in got if ID.match(x)}
            if got != set(joined):
                t1.append(f'{s:05d}: IDS {sorted(got)} != JOINs so far {sorted(joined)}')

    # raw-byte history: active segment prefix vs its previous commit; all segments vs --trusted
    active = names[-1]
    hist = git(o.repo, 'log', '--format=%H', '-n', '2', pin, '--', active).decode().split()
    if len(hist) == 2:
        prev = blob(o.repo, hist[1], active, ok=True)
        if prev is not None and not raw[active].startswith(prev):
            t2.append(f'{active}: bytes before {hist[1][:8]} changed')
    else:
        notes.append(f'{active}: previous version not in available history; prefix check limited')
    if o.trusted:
        tc = git(o.repo, 'rev-parse', '--verify', o.trusted + '^{commit}').decode().strip()
        for n in names:
            old = blob(o.repo, tc, n, ok=True)
            if old is not None and not raw[n].startswith(old):
                t2.append(f'{n}: trusted bytes at {tc[:8]} not a prefix')
    for n in names[:-1]:
        m = blob(o.repo, o.main, n, ok=True) if o.main else None
        if m is None:
            notes.append(f'{n}: not on {o.main}; frozen-vs-main check skipped')
        elif not raw[n].startswith(m):
            t2.append(f'{n}: {o.main} bytes are not a prefix of the frozen segment')
    return pin, names, raw, entries, joined, t1, t2, notes


def show(e):
    return (e[5] + b'\n' + e[6]).decode('utf-8', errors='replace')


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('mode', nargs='?', default='check', choices=['check', 'resume', 'after', 'stats'])
    ap.add_argument('n', nargs='?', type=int)
    ap.add_argument('--repo', default='.')
    ap.add_argument('--ref', required=True)
    ap.add_argument('--stream')
    ap.add_argument('--dir')
    ap.add_argument('--stem')
    ap.add_argument('--main', default='origin/main')
    ap.add_argument('--trusted')
    ap.add_argument('--strict-ids-from', type=int)
    o = ap.parse_args()
    if o.stream:
        o.dir = o.dir or f'records/{o.stream.lower()}'
        o.stem = o.stem or f'{o.stream.upper()}_STREAM_'
    if not (o.dir and o.stem):
        ap.error('give --stream or both --dir and --stem')
    if o.mode == 'after' and o.n is None:
        ap.error('after needs N')

    try:
        pin, names, raw, entries, joined, t1, t2, notes = load(o)
    except Unverified as x:
        print(f'UNVERIFIED: {x}')
        return 3
    tier = 2 if t2 else 1 if t1 else 0
    head = (f'pin {pin[:12]} ({o.ref}); segments {len(names)}; active {names[-1]}; '
            f'entries {len(entries)}; last SEQ {entries[-1][0]:05d}; identities {len(joined)}')

    if o.mode == 'check' or tier == 2:
        print(head)
        for m in t2: print('TIER2:', m)
        for m in t1: print('TIER1:', m)
        for m in notes: print('note:', m)
        print(['OK', 'TIER1: append CORRECTION', 'TIER2: append HALT, stop, PI restores'][tier])
        if o.mode != 'check' and tier == 2:
            print('projection withheld: integrity not verified')
        return tier

    if o.mode == 'stats':
        for m in t1: print('TIER1:', m)
        print(head)
        for n in names:
            seg = [e for e in entries if e[4] == n]
            types = {}
            for e in seg:
                types[e[2]] = types.get(e[2], 0) + len(show(e))
            print(f'{n}: {len(raw[n])} B, {len(seg)} entries; chars by type: '
                  + ', '.join(f'{k} {v}' for k, v in sorted(types.items(), key=lambda kv: -kv[1])))
        return 0

    if o.mode == 'resume':
        cps = [i for i, e in enumerate(entries) if e[2] == 'CHECKPOINT']
        if not cps:
            print('UNVERIFIED: no CHECKPOINT to resume from; read the whole log')
            return 3
        sel = entries[cps[-1]:]
    else:
        if o.n > entries[-1][0]:
            print(f'UNVERIFIED: cursor {o.n} beyond last SEQ {entries[-1][0]}')
            return 3
        sel = [e for e in entries if e[0] > o.n]
    total = sum(len(show(e)) for e in entries)
    part = sum(len(show(e)) for e in sel)
    status = 'check OK' if not tier else 'TIER1 present (entries unambiguous): ' + '; '.join(t1)
    if tier: print('\n'.join('TIER1: ' + m for m in t1), file=sys.stderr)
    print(f'# {head}\n# {o.mode}: {len(sel)} entries, {part} of {total} chars; {status}\n')
    for e in sel:
        print(show(e) + '\n')
    return tier


if __name__ == '__main__':
    sys.exit(main())
