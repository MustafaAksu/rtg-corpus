#!/usr/bin/env python3
"""Read-only integrity check and context projection for a shared stream LOG (CONVENTIONS §0).

    stream_log.py check  --ref REF (--stream KEY | --dir D --stem S) [--main REF] [--trusted C]
    stream_log.py resume ...       latest structurally valid CHECKPOINT + every later entry
    stream_log.py after N ...      entries after cursor N; N > 0 needs --trusted C whose log holds SEQ N
    stream_log.py stats ...        sizes per segment and type (diagnostic; exit code still = status)

Status / exit code: 0 OK · 1 TIER1 (logical defect, entries unambiguous: append CORRECTION) ·
2 TIER2 (integrity or ambiguity: append HALT, stop, PI restores) · 3 UNVERIFIED (missing ref,
object, history or anchor evidence; never OK). resume/after print entries only when the status
is OK; otherwise only diagnostics. Entries are written as their exact bytes.

Evidence and coverage. REF, MAIN and TRUSTED are each pinned to one commit. Anchors are MAIN
(when it holds log segments) and TRUSTED. At an anchor, every segment below its highest must be
byte-equal at REF; its highest segment must be a byte prefix at REF; no anchor segment may be
lost. Segments not fully covered by an anchor are checked along every available commit that
touched them (each version a byte prefix of the next); if that history reaches a shallow
boundary without an anchor, the status is UNVERIFIED. The printed coverage line says what was
verified; nothing beyond it is implied.

Structure: segment names exactly <stem>NNNN.md numbered from 0001; no empty segment; every
segment after the first begins with a CHECKPOINT and every frozen segment ends with one; global
SEQ unique and contiguous; identities <PLT><CODE><ROLE><NN>, one JOIN each, no write before JOIN.
IDS: conflicting IDS lines in one CHECKPOINT are TIER2; a literal list that differs from the
JOINs is TIER1; a missing or prose IDS line is a note (historical variant, CONVENTIONS §0)
unless --strict-ids-from SEQ makes it TIER1 from that SEQ on. resume selects the latest
structurally valid CHECKPOINT; whether it covers every active lane is the reader's judgment.

Repair-aware reporting: --cleared C (repeatable) names a commit at which the PI recorded clearance
of a repaired incident; C must be an ancestor of REF. History-edge findings whose child commit is
C or an ancestor of C are listed as "cleared historical incident" instead of TIER2; findings on
later edges, current structure, identities and anchors are never waived. The tool cannot verify
that the PI authorized C; take C only from the recorded clearance.

Scope: decide blind-review permitted inputs before fetching or running this tool.
--stream KEY means --dir records/<key> --stem <KEY>_STREAM_; pass --dir/--stem for exceptions
(COLAB: records/colab, COLAB_STREAM_; private repositories: their local paths).
"""
import argparse, os, re, subprocess, sys

HDR = re.compile(rb'^### (\d{5}) \| (\S+) \| ([A-Z]+) \| B(\d+)$')
ID = re.compile(r'^(?:PI|(?:CLD|GPT|GEM|GRK)[A-Z0-9]+(?:OWN|REV|PRE|AUD|TST)\d{2,})$')


class Unverified(Exception):
    pass


class Log:
    def __init__(self, o):
        self.o, self.t1, self.t2, self.notes, self.cover, self.unverified = o, [], [], [], [], []
        self.trusted_entries, self.main, self.trusted, self.cleared = [], None, None, []
        self.seg_re = re.compile(r'^' + re.escape(o.stem) + r'(\d{4})\.md$')

    # ---- git access: every failure is UNVERIFIED -------------------------------------------
    def git(self, *a):
        r = subprocess.run(['git', '-C', self.o.repo, *a], capture_output=True)
        if r.returncode:
            raise Unverified(f"git {' '.join(a)}: {r.stderr.decode(errors='replace').strip()}")
        return r.stdout

    def commit(self, ref):
        return self.git('rev-parse', '--verify', '--end-of-options', ref + '^{commit}').decode().strip()

    def inventory(self, c):
        out = self.git('ls-tree', '--name-only', '-z', c, self.o.dir + '/').split(b'\0')
        names = []
        for p in out:
            p = p.decode()
            if p and self.seg_re.match(p.rsplit('/', 1)[-1]):
                names.append(p)
        return sorted(names)

    def blob(self, c, path):
        return self.git('cat-file', 'blob', f'{c}:{path}')

    def shallow(self):
        f = self.git('rev-parse', '--git-path', 'shallow').decode().strip()
        f = f if os.path.isabs(f) else os.path.join(self.o.repo, f)
        return set(open(f).read().split()) if os.path.exists(f) else set()

    # ---- parsing ---------------------------------------------------------------------------
    def parse(self, raw, name, record=True):
        """Entries as exact byte slices from their header to the next header (or end of segment)."""
        out, pos, starts = [], 0, []
        for line in raw.splitlines(keepends=True):
            if line.startswith(b'### '):
                starts.append((pos, line))
            pos += len(line)
        for k, (st, line) in enumerate(starts):
            end = starts[k + 1][0] if k + 1 < len(starts) else len(raw)
            m = HDR.match(line.rstrip(b'\r\n'))
            try:
                if not m:
                    raise ValueError
                pid, typ = m[2].decode('ascii'), m[3].decode('ascii')
            except (ValueError, UnicodeDecodeError):
                if record:
                    self.t2.append(f'{name}: malformed entry header {line[:80]!r}')
                continue
            body = raw[st + len(line):end]
            out.append({'seq': int(m[1]), 'id': pid, 'type': typ, 'base': int(m[4]), 'seg': name,
                        'bytes': raw[st:end], 'lines': [line.rstrip(b'\r\n')] + body.split(b'\n')})
        return out

    # ---- checks ----------------------------------------------------------------------------
    def run(self):
        o = self.o
        self.pin = self.commit(o.ref)
        self.names = self.inventory(self.pin)
        nums = [int(self.seg_re.match(n.rsplit('/', 1)[-1])[1]) for n in self.names]
        if nums != list(range(1, len(nums) + 1)):
            self.t2.append(f'segment numbering not contiguous from 0001: {nums}')
        self.raw = {n: self.blob(self.pin, n) for n in self.names}
        self.entries, per = [], {}
        for n in self.names:
            per[n] = self.parse(self.raw[n], n)
            self.entries += per[n]
        self.per, self.joined = per, []
        if not self.names:
            self.unverified.append(f'no {o.stem}NNNN.md under {o.dir} at {self.pin}')
        elif not self.entries:
            self.unverified.append('log has no parseable entries')
        else:
            self.structure(per)
            self.identities()
        for step in (self.anchors, self.history):
            try:
                step()
            except Unverified as x:
                self.unverified.append(str(x))

    def structure(self, per):
        seqs = [e['seq'] for e in self.entries]
        dup = sorted({s for s in seqs if seqs.count(s) > 1})
        gap = sorted(set(range(1, max(seqs) + 1)) - set(seqs))
        if dup: self.t2.append(f'duplicate SEQ {dup}')
        if gap: self.t2.append(f'missing SEQ {gap}')
        if seqs != sorted(seqs): self.t2.append('SEQ not in file order')
        for i, n in enumerate(self.names):
            seg = per[n]
            if not seg:
                self.t2.append(f'{n}: segment has no entries')
                continue
            if i > 0 and seg[0]['type'] != 'CHECKPOINT':
                self.t2.append(f'{n}: successor segment does not begin with a CHECKPOINT')
            if i < len(self.names) - 1 and seg[-1]['type'] != 'CHECKPOINT':
                self.t2.append(f'{n}: frozen segment does not end with a terminal CHECKPOINT')
            if i > 0 and per[self.names[i - 1]] and seg[0]['seq'] != per[self.names[i - 1]][-1]['seq'] + 1:
                self.t2.append(f'{n}: first SEQ does not continue the predecessor')
            if i < len(self.names) - 1 and seg[-1]['type'] == 'CHECKPOINT':
                own = int(self.seg_re.match(n.rsplit('/', 1)[-1])[1])
                named = {int(x) for x in re.findall(re.escape(self.o.stem).encode() + rb'(\d{4})\.md', seg[-1]['bytes'])}
                later = {x for x in named if x > own}
                if later and own + 1 not in later:
                    self.t2.append(f'{n}: terminal CHECKPOINT names successor {sorted(later)}, actual {own + 1:04d}')
        first = self.entries[0]
        if first['type'] != 'JOIN' or first['base'] != 0:
            self.t1.append(f"{first['seq']:05d}: log does not start with JOIN | B0")
        elif len(self.entries) > 1 and not (self.entries[1]['type'] == 'CHECKPOINT' and self.entries[1]['id'] == first['id']):
            self.notes.append('00002: initial CHECKPOINT by the initializing JOIN absent (historical variant)')
        for e in self.entries:
            if e['base'] >= e['seq']:
                self.t1.append(f"{e['seq']:05d}: BASE B{e['base']} >= SEQ")

    def identities(self):
        joined, strict = [], self.o.strict_ids_from
        for e in self.entries:
            s, pid = e['seq'], e['id']
            if not ID.match(pid): self.t2.append(f'{s:05d}: identity {pid!r} not <PLT><CODE><ROLE><NN>')
            if e['type'] == 'JOIN':
                if pid in joined: self.t2.append(f'{s:05d}: identity {pid} JOINed twice')
                joined.append(pid)
            elif pid != 'PI' and pid not in joined:
                self.t2.append(f'{s:05d}: {pid} writes before its JOIN')
            if e['type'] != 'CHECKPOINT':
                continue
            lines = [l for l in e['lines'][1:] if l.startswith(b'IDS:')]
            sets = []
            for l in lines:
                toks = [x.strip() for x in l[4:].decode('utf-8', 'replace').split(',') if x.strip()]
                sets.append((all(ID.match(x) for x in toks) and bool(toks), set(toks)))
            if len({frozenset(x[1]) for x in sets}) > 1:
                self.t2.append(f'{s:05d}: conflicting IDS lines')
                continue
            sink = self.t1 if strict and s >= strict else self.notes
            if len(lines) > 1:
                sink.append(f'{s:05d}: repeated IDS lines')
            if lines:
                toks = [x.strip() for x in lines[0][4:].decode('utf-8', 'replace').split(',') if x.strip()]
                if len(toks) != len(set(toks)):
                    sink.append(f'{s:05d}: duplicate identity in IDS line')
            if not sets:
                sink.append(f'{s:05d}: CHECKPOINT without literal IDS line')
            elif not sets[0][0]:
                sink.append(f'{s:05d}: IDS line holds non-identity text')
            elif sets[0][1] != set(joined):
                self.t1.append(f'{s:05d}: IDS {sorted(sets[0][1])} != JOINs so far {sorted(joined)}')
        self.joined = joined

    def anchors(self):
        o, self.covered = self.o, {}
        self.main = self.commit(o.main)
        self.trusted = self.commit(o.trusted) if o.trusted else None
        for label, c in (('main', self.main), ('trusted', self.trusted)):
            if c is None:
                continue
            inv = self.inventory(c)
            if not inv:
                if label == 'trusted':
                    raise Unverified(f'--trusted {c} holds no log segments; not a valid anchor')
                self.cover.append(f'main {c}: no log segments (stream not yet integrated)')
                continue
            if label == 'trusted':
                self.trusted_entries = []
                for n in inv:
                    self.trusted_entries += self.parse(self.blob(c, n), n, record=False)
                if not self.trusted_entries:
                    raise Unverified(f'--trusted {c}: log has no entries')
            for k, n in enumerate(inv):
                if n not in self.raw:
                    self.t2.append(f'{n}: present at {label} {c[:12]} but lost at REF')
                    continue
                old = self.blob(c, n)
                if k < len(inv) - 1:
                    if old != self.raw[n]: self.t2.append(f'{n}: frozen at {label} {c[:12]} but bytes differ')
                elif not self.raw[n].startswith(old):
                    self.t2.append(f'{n}: {label} {c[:12]} bytes are not a prefix at REF')
                self.covered[n] = max(self.covered.get(n, 0), len(old))
            self.cover.append(f'{label} {c}: {len(inv)} segment(s) byte-anchored')

    def state(self, c):
        """{path: blob id} of log segments at commit c."""
        out = self.git('ls-tree', '-z', c, self.o.dir + '/').split(b'\0')
        st = {}
        for rec in out:
            if not rec:
                continue
            meta, path = rec.split(b'\t', 1)
            path = path.decode()
            if self.seg_re.match(path.rsplit('/', 1)[-1]):
                st[path] = meta.split()[2].decode()
        return st

    def bytes_of(self, oid):
        return self.git('cat-file', 'blob', oid)

    def edge(self, sp, sc, where):
        """Parent state sp -> child state sc: nothing lost, frozen equal, active extended."""
        out = []
        if not sp:
            return out
        hi = max(sp)
        for n, oid in sp.items():
            if n not in sc:
                out.append(f'{n}: lost at {where}')
            elif oid == sc[n]:
                continue
            elif n != hi:
                out.append(f'{n}: frozen segment changed at {where}')
            elif not self.bytes_of(sc[n]).startswith(self.bytes_of(oid)):
                out.append(f'{n}: earlier bytes rewritten at {where}')
        return out

    def history(self):
        """Every actual parent->child edge in REF's available ancestry where the log directory
        changes (no history simplification: merges and TREESAME parents are all examined)."""
        shallow = self.shallow()
        anchors = [a for a in (self.state(c) for c in (self.main, self.trusted) if c) if a]
        rows = [r.split() for r in self.git('rev-list', '--topo-order', '--reverse', '--parents',
                                            self.pin).decode().split('\n') if r.strip()]
        commits = {c for r in rows for c in r}
        q = ''.join(f'{c}:{self.o.dir}\n' for c in sorted(commits)).encode()
        r = subprocess.run(['git', '-C', self.o.repo, 'cat-file', '--batch-check'], input=q, capture_output=True)
        if r.returncode:
            raise Unverified('git cat-file --batch-check failed')
        tree = {}
        for c, line in zip(sorted(commits), r.stdout.decode().split('\n')):
            tree[c] = line.split()[0] if line.endswith(' tree') or ' tree ' in line else None
        cache = {}
        def st(c):
            if c not in cache:
                cache[c] = self.state(c) if tree.get(c) else {}
            return cache[c]
        cleared = {}
        for c in self.o.cleared or []:
            cc = self.commit(c)
            r = subprocess.run(['git', '-C', self.o.repo, 'merge-base', '--is-ancestor', cc, self.pin])
            if r.returncode:
                raise Unverified(f'--cleared {cc} is not an ancestor of REF; clearance does not apply')
            for a in self.git('rev-list', cc).decode().split():
                cleared.setdefault(a, cc)
        edges, roots = 0, []
        for row in rows:
            c, parents = row[0], row[1:]
            for p in parents:
                if tree.get(p) != tree.get(c):
                    edges += 1
                    found = self.edge(st(p), st(c), f'{p[:12]}->{c[:12]}')
                    if found and c in cleared:
                        self.cleared += [f'{m} (cleared at {cleared[c][:12]})' for m in found]
                    else:
                        self.t2 += found
            if parents or not st(c):
                continue
            roots.append(c)
            if c in shallow and not any(a == st(c) for a in anchors):
                raise Unverified(f'log history before shallow boundary {c[:12]} not available and that state '
                                 f'is not an anchor; fetch more history or pass --trusted')
        self.cover.append(f'history: {len(rows)} commit(s) in available ancestry, {edges} log-changing edge(s) '
                          f'checked unsimplified; earliest log state {", ".join(x[:12] for x in roots) or "none"}')

    # ---- output ----------------------------------------------------------------------------
    def status(self):
        return 2 if self.t2 else 3 if self.unverified else 1 if self.t1 else 0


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
    ap.add_argument('--cleared', action='append', help='PI-cleared repair commit (repeatable)')
    ap.add_argument('--strict-ids-from', type=int)
    o = ap.parse_args()
    if o.stream:
        o.dir = o.dir or f'records/{o.stream.lower()}'
        o.stem = o.stem or f'{o.stream.upper()}_STREAM_'
    if not (o.dir and o.stem):
        ap.error('give --stream or both --dir and --stem')
    if o.mode == 'after':
        if o.n is None or o.n < 0:
            print('UNVERIFIED: after needs a cursor N >= 0')
            return 3
        if o.n > 0 and not o.trusted:
            print('UNVERIFIED: cursor N > 0 needs --trusted COMMIT whose log holds SEQ N')
            return 3

    L = Log(o)
    out = sys.stdout.buffer
    try:
        L.run()
        if o.mode == 'after' and o.n > 0 and not L.unverified and o.n not in {e['seq'] for e in L.trusted_entries}:
            L.unverified.append(f'cursor {o.n} is not a SEQ in the --trusted log')
    except Unverified as x:
        print(f'UNVERIFIED: {x}')
        return 3
    st = L.status()
    meta = [f'ref {o.ref} = {L.pin}', f'segments {len(L.names)}; active {L.names[-1] if L.names else "none"}; entries {len(L.entries)}; '
            f'last SEQ {(L.entries[-1]["seq"] if L.entries else 0):05d}; identities {len(L.joined)}']
    meta += ['coverage: ' + c for c in L.cover]
    meta += ['TIER2: ' + m for m in L.t2] + ['UNVERIFIED: ' + m for m in L.unverified]
    meta += ['cleared historical incident: ' + m for m in L.cleared]
    meta += ['TIER1: ' + m for m in L.t1] + ['note: ' + m for m in L.notes]
    meta.append([f'status OK' + (f' with {len(L.cleared)} cleared historical incident(s)' if L.cleared else ''), 'status TIER1: append CORRECTION', 'status TIER2: append HALT, stop, PI restores',
                 'status UNVERIFIED: required evidence missing'][st])

    if o.mode == 'stats':
        for n in L.names:
            seg = [e for e in L.entries if e['seg'] == n]
            by = {}
            for e in seg:
                by[e['type']] = by.get(e['type'], 0) + len(e['bytes'])
            meta.append(f'{n}: {len(L.raw[n])} B, {len(seg)} entries; bytes by type: '
                        + ', '.join(f'{k} {v}' for k, v in sorted(by.items(), key=lambda kv: -kv[1])))
    if o.mode in ('check', 'stats') or st:
        if st and o.mode in ('resume', 'after'):
            meta.append('projection withheld: status not OK')
        print('\n'.join(meta))
        return st

    if o.mode == 'resume':
        cps = [i for i, e in enumerate(L.entries) if e['type'] == 'CHECKPOINT']
        if not cps:
            print('\n'.join(meta + ['UNVERIFIED: no CHECKPOINT to resume from']))
            return 3
        sel = L.entries[cps[-1]:]
        meta.append(f'resume from CHECKPOINT {sel[0]["seq"]:05d}; lane completeness is the reader\'s judgment')
    else:
        sel = [e for e in L.entries if e['seq'] > o.n]
        meta.append(f'after cursor {o.n}' + (f' anchored at trusted {L.trusted}' if o.n else ' (initial)'))
    total = sum(len(e['bytes']) for e in L.entries)
    part = sum(len(e['bytes']) for e in sel)
    meta.append(f'projection: {len(sel)} entries, {part} of {total} bytes')
    out.write(('\n'.join('# ' + m for m in meta) + '\n\n').encode())
    for e in sel:
        out.write(e['bytes'])
    return 0


if __name__ == '__main__':
    sys.exit(main())
