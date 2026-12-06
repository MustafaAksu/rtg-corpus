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
  B4  r3 justified the overlap of float cover rectangles by a relative margin 1e-12; the reviewer's witness (two
      adjacent depth-5 radial cells of W3) has an exact positive gap.  Checks: the witness gap is positive in exact
      rationals (the r3 argument fails); in r4 the two corresponding ideal cells of LogPolarGrid share their endpoint
      (difference enclosed in a ball of radius < 1e-40 around 0) and each disc contains its ideal cell; a disc whose
      radius is cut by 1 % is refused by the same check (negative); the four children of a cell tile it exactly.

Usage: python3 -I -B dyad_open20_an_stage3c_r4_regressions.py --out OUT.json        (exit 0 iff every case passes)
"""
import os, sys, json, argparse, copy
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dyad_open20_an_stage3c_lib as L
import dyad_open20_an_stage3c_w4_zone1 as W4

REF = os.path.join(HERE, '..', 'open20-an', 'stage3c-b', 'r4-ref')                # the r4 references of W3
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
        L.Tube(K, TAU, j, fixed_walls=True)
        ok['accept_%d' % j] = True
    saved = dict(L.FIXED_WALLS)
    try:
        for j in (0, 1):
            m, e = saved[j]
            L.FIXED_WALLS[j] = (m + 2, e)
            try:
                L.Tube(K, TAU, j, fixed_walls=True); ok['refuse_%d' % j] = False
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


def b4():
    from fractions import Fraction as Fr
    from flint import arb
    sl = Fr(float.fromhex('-0x1.7f2ce86be53eap+1')); sr = Fr(float.fromhex('-0x1.7f188d31cbd26p+1'))
    h = Fr(float.fromhex('0x1.45b3a196c2768p-12')); q = 1 + Fr(1, 10 ** 12)
    gap = (sr - q * h) - (sl + q * h)
    ok = dict(witness_gap_positive=gap > 0 and gap == Fr(14154884325943, 230584300921369395200000000000))
    K, a, SER, MC, rep = L.build_engine(rem=((0.90, 8000),))
    TAU = L.tau_coefficients(); TB = L.Tube(K, TAU, 0)
    G = L.LogPolarGrid(K, '0.05', TB.chart_s[0], TB.chart_s[1], TB.chart_s[2], 0.02)
    # the depth-5 radial index whose float centre is the witness's left cell
    i = min(range(G.ns << 5), key=lambda i: abs(G.floats((5, i, 0))[0] - float(sl)))
    ok['witness_located'] = abs(G.floats((5, i, 0))[0] - float(sl)) < 1e-12 and abs(G.floats((5, i + 1, 0))[0] - float(sr)) < 1e-12
    A, B = G.ideal((5, i, 0)), G.ideal((5, i + 1, 0))
    ok['shared_endpoint'] = bool(abs(B[0] - A[1]) < arb('1e-40'))
    for k in (0, (G.nt << 5) - 1):
        G.disc((5, i, k)); G.disc((5, i + 1, k))
    ok['discs_contain_ideal_cells'] = True
    real_assert = L._assert_up
    try:
        L._assert_up = lambda f, v: real_assert(f * 0.99, v)
        try:
            G.disc((5, i, 0)); ok['cut_radius_refused'] = False
        except ArithmeticError:                                 # _assert_up refuses
            ok['cut_radius_refused'] = True
    finally:
        L._assert_up = real_assert
    P = G.ideal((2, 7, 11)); C = [G.ideal(c) for c in G.children((2, 7, 11))]
    tiny = arb('1e-40')
    ok['children_tile_parent'] = bool(abs(C[0][0] - P[0]) < tiny and abs(C[3][1] - P[1]) < tiny and abs(C[0][2] - P[2]) < tiny
                                      and abs(C[3][3] - P[3]) < tiny and abs(C[0][1] - C[2][0]) < tiny and abs(C[0][3] - C[1][2]) < tiny)
    return all(ok.values()), dict(ok, witness_radial_index=i, witness_gap=str(gap))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out', required=True); o = ap.parse_args()
    g, info = {}, {}
    for name, f in (('B1_canonical_seam_pin', b1), ('B2_fixed_walls', b2), ('B3_first_source_in_S1', b3), ('B4_exact_ideal_cells', b4)):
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
