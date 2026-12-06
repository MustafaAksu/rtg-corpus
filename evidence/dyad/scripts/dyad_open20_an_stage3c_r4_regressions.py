#!/usr/bin/env python3
"""dyad_open20_an_stage3c_r4_regressions.py -- 3c-b candidate r4: regressions for the review findings.

DEVELOPMENT CHECK.  Not a certificate.  Each case reproduces the failure a finding of the r3 pre-run review
(GPTDYADREV01, PR #455) points at, and checks that r4 now refuses or handles it.

  B1  W4 SEAM pinned W3 by raw file hash; a 3c-b run rewrites W3's 'status', so the pin failed in production.
      Checks: the canonical digest of the reference W3 outputs equals W4's pin; it is unchanged when 'status' is
      replaced by the 3c-b run status; it changes when any other field changes (negative).
  B2  The walls c_j are fixed dyadic numbers (proof record s1).  Checks: Tube accepts the engine's walls; a recorded
      wall off by one unit in the last place is refused (negative).
  B3  leg_G identified the local inverse with G only through its final, tightened discs.  Checks: on the first three
      steps of leg G (full fibre) every first source disc lies in S1, and the margins are recorded; with S1 cut to
      |xi| <= 0.30 the leg stops at the first step with AssertionError, before any tightening (negative).

Usage: python3 -I -B dyad_open20_an_stage3c_r4_regressions.py --out OUT.json        (exit 0 iff every case passes)
"""
import os, sys, json, argparse, copy
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dyad_open20_an_stage3c_lib as L
import dyad_open20_an_stage3c_w4_zone1 as W4

REF = os.path.join(HERE, '..', 'open20-an', 'stage3c-a')
RUN_STATUS = 'stage 3c-b run; one output of the run; the verdict is the ledger of the run with its replay, not this file'


def b1():
    out = {}
    for fn, pin in W4.W3_CANON.items():
        d = json.load(open(os.path.join(REF, fn), encoding='utf-8'))
        prod = dict(d, status=RUN_STATUS)
        tam = copy.deepcopy(d); tam['info']['Z2']['rho0'] = tam['info']['Z2']['rho0'] * 2
        out[fn] = dict(reference=L.canonical_digest(d) == pin,
                       production_status=L.canonical_digest(prod) == pin,
                       tampered_refused=L.canonical_digest(tam) != pin)
    return all(all(v.values()) for v in out.values()), out


def b2():
    K, a, SER, MC, rep = L.build_engine(rem=((0.90, 8000),))
    TAU = L.tau_coefficients()
    ok = {}
    for j in (0, 1):
        L.Tube(K, TAU, j)
        ok['accept_%d' % j] = True
    saved = dict(L.FIXED_WALLS)
    try:
        for j in (0, 1):
            m, e = saved[j]
            L.FIXED_WALLS[j] = (m + 2, e)
            try:
                L.Tube(K, TAU, j); ok['refuse_%d' % j] = False
            except AssertionError:
                ok['refuse_%d' % j] = True
            L.FIXED_WALLS[j] = (m, e)
    finally:
        L.FIXED_WALLS.clear(); L.FIXED_WALLS.update(saved)
    return all(ok.values()), ok


def b3():
    from flint import acb, arb
    K, a, SER, MC, rep = L.build_engine()
    TAU = L.tau_coefficients(); eng = L.MapEngine(SER, TAU, MC); TB = L.Tube(K, TAU, 1)
    xs = acb('0.4') * (acb(0, 1) * arb.pi() / 6).exp() / K.c
    src = []
    L.leg_G(eng, TB, xs, 3, 1, full_fibre=True, src_log=src)
    ok = dict(positive=len(src) == 3 and all(s['ok'] for s in src))
    saved = L.INJ_SECTOR; L.INJ_SECTOR = (0.30,) + saved[1:]; neg = []
    try:
        L.leg_G(eng, TB, xs, 3, 1, full_fibre=True, src_log=neg); ok['negative_refused'] = False
    except AssertionError:
        ok['negative_refused'] = len(neg) == 1 and not neg[0]['ok']
    finally:
        L.INJ_SECTOR = saved
    return all(ok.values()), dict(ok, first_sources=src)


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); o = ap.parse_args()
    g, info = {}, {}
    for name, f in (('B1_canonical_seam_pin', b1), ('B2_fixed_walls', b2), ('B3_first_source_in_S1', b3)):
        g[name], info[name] = f()
    ok = all(g.values())
    json.dump({'gates': g, 'info': info, 'all_pass': ok, 'control': None,
               'status': L.run_status('3c-b r4 regression check; development; not a certificate'),
               'script': 'dyad_open20_an_stage3c_r4_regressions.py'}, open(o.out, 'w'), indent=1)
    for k, v in g.items():
        print('%-28s %s' % (k, 'PASS' if v else 'FAIL'))
    print('all_pass', ok, L.run_tail(''))
    return 0 if ok else 1


if __name__ == '__main__':
    sys.exit(main())
