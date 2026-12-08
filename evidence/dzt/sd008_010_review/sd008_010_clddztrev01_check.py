#!/usr/bin/env python3
"""CLDDZTREV01 check of SD-008, SD-009, SD-010. Needs mpmath.
Written without opening the LIT scripts. Conjugates come from the Dyadic closed
form at 400 digits; integers are recognised by rounding (distance < 1e-60), so
parts A and C are high-precision numerics, not exact proofs."""
import math, sys
from fractions import Fraction as F
from functools import reduce
from math import gcd
from mpmath import mp, mpf, mpc, expjpi, nint
mp.dps = 400; TOL = mpf(10)**-60

def factor(n):
    f = {}; q = 2
    while q*q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f
def data(p):
    f = factor(p); phi = p
    for q in f: phi = phi//q*(q-1)
    j = f.pop(2); delta = int(not f or f == {3: 1}); ell = 1
    if j == 3 and len(f) == 1:
        q, a = next(iter(f.items()))
        if q**a % 4 == 1: ell = q
    d = phi//2
    return d, d//2 + delta, ell, delta
def Qconj(p, a):
    L = expjpi(mpf(2*a)/p); I = (1, mpc(0, 1), -1, mpc(0, -1))[a % 4]
    return L**5*(I*L*L + I - L*L + 1)/(2*(L+1)**4*(L*L+L+1)), I*L**3
def conjs(p):
    out = []
    for a in range(1, p//2, 2):
        if gcd(a, p) == 1:
            q, u = Qconj(p, a); m = q/u; assert abs(m.imag) < TOL*abs(m); out.append(m.real)
    return out
def poly(r):                                   # monic, leading coefficient first
    c = [mpf(1)]
    for x in r:
        n = c + [mpf(0)]
        for i, y in enumerate(c): n[i+1] -= x*y
        c = n
    return c
def isint(c): return all(abs(x - nint(x)) < TOL for x in c)
fail = 0
def ck(x, msg):
    global fail
    if not x: fail += 1; print("FAIL", msg)

# A: SD-008 (1),(3),(6) and SD-009 full degree
nd = 0; gap = mpf(9)
for p in range(12, 161, 4):
    d, D, ell, delta = data(p); r = conjs(p); ck(len(r) == d, p)
    s = sorted(r); gap = min([gap] + [y - x for x, y in zip(s, s[1:])])
    P = [2**D*x for x in poly(r)]; ck(isint(P), ("primitive int", p)); Z = [int(nint(x)) for x in P]
    ck(reduce(gcd, Z) == 1 and Z[0] == 2**D and abs(Z[-1]) == ell**2, ("lc/const/content", p))
    g = poly([2*x for x in r]); ck(isint(g), ("2M", p))
    if p != 12: ck(all(int(nint(x)) % 2 == 0 for x in g[1:]), ("g mod 2", p))
    ck((abs(int(nint(g[-1]))) == 1) == (p == 12), ("2M unit only at 12", p))
    for k in (1, 2, 3, 4):
        e = -(-k*D//d); nd += 1
        ck(isint(poly([2**e*x**k for x in r])), ("denominator", p, k))
        ck(not isint(poly([mpf(2)**(e-1)*x**k for x in r])), ("denominator minimal", p, k))
print(f"A p=12..160: 38 primitive polynomials, {nd} minimal denominators; smallest gap between conjugates {mp.nstr(gap, 3)}; failures {fail}")
r = conjs(40); t = lambda c: isint(poly([c*x**4 for x in r]))
ck(t(mpf(4)/5) and not t(mpf(4)/25) and not t(mpf(2)/5), "(4) at p=40,k=4")
print("A (4) at p=40, k=4: 4M^4/5 integral, 4M^4/25 and 2M^4/5 not; failures", fail)

# B: SD-009 extremum (double precision) and the fields of powers of Q
f0 = fail; worst = (0, 0)
for p in range(12, 4001, 4):
    v = []
    for b in range(1, p//2, 2):
        if gcd(b, p) == 1:                     # b = p/2 - a
            t_ = 2*math.pi*b/p; e = 1 if (p//2 - b) % 4 == 1 else -1
            v.append(abs((math.cos(t_) + e*math.sin(t_))/(16*math.sin(t_/2)**4*(2*math.cos(t_) - 1))))
    q = max(v[1:])/v[0]; worst = max(worst, (q, p))
    if p >= 20: ck(q < max((2+math.sqrt(2))/8, 204800/(27*p**3)), ("bound", p))
    s = p//4; ck(p//gcd(p, p//2+6) == 2*s//gcd(s+3, 6), ("n_p", p))
print(f"B extremum p=12..4000: largest second/first ratio {worst[0]:.4f} at p={worst[1]}; failures {fail-f0}")
f0 = fail; c = 0
for p in range(12, 61, 4):
    n = p//gcd(p, p//2+6); d = data(p)[0]; U = [a for a in range(1, p) if gcd(a, p) == 1]
    q = [Qconj(p, a)[0] for a in U]
    for k in range(1, n+1):
        w = [x**k for x in q]; seen = []
        for x in w:
            if all(abs(x-y) > TOL*abs(x) for y in seen): seen.append(x)
        c += 1; ck(len(seen) == (d if k == n else 2*d), ("Q^k degree", p, k))
print(f"B degree of Q^k, p=12..60, k=1..n_p: {c} cases; failures {fail-f0}")

# C: SD-010
def mu_divs(n):
    o = [(1, 1)]
    for q in factor(n): o += [(x*q, -m) for x, m in o]
    return o
chi4 = lambda n: (0, 1, 0, -1)[n % 4]
chi3 = lambda n: (0, 1, -1)[n % 3]
sec = lambda m: (1, 2, -2, -1, -2, 2)[m % 6]   # sec(pi m/3)
def T1(p, sg=1):
    s = p//4; G = sg*(-1)**(s-1); D_ = mu_divs(p)
    J = lambda k: sum(m*(p//x)**k for x, m in D_)
    C = sum(m*chi4(x)*(p//x)**3 for x, m in D_ if x % 2)
    A = sum(m*(p//x)*chi3(p//(2*x)) for x, m in D_)
    B = sum(m*chi4(x)*(p//x)*(1-sec(p//(4*x))) for x, m in D_ if x % 2)
    return F(J(4), 1440) + F(J(2), 36) + F(G*C, 256) + F(A, 12) + F(G*B, 8)
def T5(p):
    s = p//4; t = F(0)
    for x, u in mu_divs(s):
        if x % 2:
            m = s//x
            t += u*(F(m**4, 6)+F(m*m, 3)-F(m*chi3(m), 2)+(-1)**(s-1)*chi4(x)*(F(m**3, 4)+F(m, 2)*(1-sec(m))))
    return t
f0 = fail; mp.dps = 60; small = {}
for p in range(12, 601, 4):
    tot = mpf(0)
    for a in range(1, p//2, 2):
        if gcd(a, p) == 1: q, u = Qconj(p, a); tot += (q/u).real
    x = T1(p); ck(abs(tot - mpf(x.numerator)/x.denominator) < mpf(10)**-35, ("trace", p))
    if p < 32 or p == 40: small[p] = int(x)
print(f"C trace (1) against 60-digit conjugate sums, p=12..600: failures {fail-f0}; values {small}")
f0 = fail
for p in range(12, 20001, 4):
    x = T1(p); ck(x == T5(p) and x.denominator == 1 and x > 0, ("T", p))
print(f"C (1)=(5), integer and positive, p=12..20000 exact: failures {fail-f0}")
# D: negative controls
bad = [p for p in range(12, 601, 4) if T1(p, -1) != T1(p)]
mp.dps = 400; r = conjs(16); d, D, *_ = data(16)
ck(len(bad) == 148 and not isint([mpf(2)**(D-1)*x for x in poly(r)]), "controls")
print(f"D controls: reversed gamma changes {len(bad)}/148 traces; 2^(D-1) minpoly not integral at p=16")
print("RESULT", "FAIL" if fail else "PASS"); sys.exit(bool(fail))
