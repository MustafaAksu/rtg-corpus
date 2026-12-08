#!/usr/bin/env python3
"""CLDDZTREV01 check of SD-007 and SD-013. Standard library only. Written
without running or reusing the LIT code. Parts A, B: exact arithmetic in
Q(i sqrt3). Part C: double-precision [NUM] on the truncated NF6 jet, a model
map and not the exact RTG return."""
import cmath, math, random, sys
from fractions import Fraction as Fr
fail = 0
def ck(x, m):
    global fail
    if not x: fail += 1; print("FAIL", m)
class K:                                   # x + y*i*sqrt3
    def __init__(s, x, y=0): s.x, s.y = Fr(x), Fr(y)
    def __add__(s, o): return K(s.x+o.x, s.y+o.y)
    def __sub__(s, o): return K(s.x-o.x, s.y-o.y)
    def __mul__(s, o): return K(s.x*o.x-3*s.y*o.y, s.x*o.y+s.y*o.x)
    def bar(s): return K(s.x, -s.y)
    def nz(s): return bool(s.x or s.y)
    def c(s): return complex(float(s.x), float(s.y)*math.sqrt(3))
mu, A, B0 = K(Fr(-1, 2), Fr(-2, 3)), K(Fr(-97, 432), Fr(197, 324)), K(Fr(-49, 8640), Fr(-307, 25920))
iso = (mu*mu.bar()).x + 2*A.x
ck(iso == Fr(245, 216) and 1-iso == Fr(-29, 216), "245/216")
N = 5                                      # polynomials {(j,k): coeff} of z^j zbar^k
def add(p, q, s=1):
    r = dict(p)
    for k, v in q.items():
        w = r.get(k, K(0)) + (v if s == 1 else K(-1)*v)
        if w.nz(): r[k] = w
        else: r.pop(k, None)
    return r
def mul(p, q):
    r = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items():
            if a+b+c+d <= N: r = add(r, {(a+c, b+d): v*w})
    return r
def bar(p): return {(k, j): v.bar() for (j, k), v in p.items()}
def comp(p, g):
    gb = bar(g); r = {}
    for (j, k), v in p.items():
        t = {(0, 0): v}
        for _ in range(j): t = mul(t, g)
        for _ in range(k): t = mul(t, gb)
        r = add(r, t)
    return r
# A: SD-013 section 2, conjugation law G F' = F G through degree 5
random.seed(13); R = lambda: K(Fr(random.randint(-9, 9), random.randint(1, 7)), Fr(random.randint(-9, 9), random.randint(1, 7)))
F = {(1, 0): K(1), (2, 1): mu, (3, 2): A, (0, 5): B0}; ctl = non = 0
for _ in range(60):
    al = R(); G = {(1, 0): K(1), (2, 1): al, (3, 2): R(), (0, 5): R()}
    sh = mu*al.bar() - al*mu.bar(); ck(sh.x == 0, "imaginary")
    Fp = dict(F); Fp[(3, 2)] = A + sh
    ck(not add(comp(G, Fp), comp(F, G), -1), "conjugation"); Fm = dict(F); Fm[(3, 2)] = A - sh
    non += sh.nz(); ctl += bool(add(comp(G, Fm), comp(F, G), -1))
ck(ctl == non, "control")
print(f"A conjugation law: 60 random gauges, failures {fail}; wrong-sign control rejected {ctl} of {non} with nonzero shift")

# B: kernel of g -> D f3[g] - D g[f3], f3 = mu z^2 zbar, on homogeneous g (real-linear)
def bracket(g):
    r = {}
    for (j, k), v in g.items():
        r = add(r, {(j+1, k+1): (K(2)*mu - K(j)*mu - K(k)*mu.bar())*v})
        r = add(r, {(k+2, j): mu*v.bar()})
    return r
def rank(M):
    M = [r[:] for r in M]; rk = 0
    for c in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if M[i][c]), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(rk+1, len(M)):
            if M[i][c]:
                f = M[i][c]/M[rk][c]; M[i] = [x-f*y for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk
def ker(n, allowed=()):                    # real dimension of {g: bracket(g) in span(allowed)}
    T = [(j, n+2-j) for j in range(n+3) if (j, n+2-j) not in allowed]; rows = []
    for j in range(n+1):
        for e in (K(1), K(0, 1)):
            b = bracket({(j, n-j): e}); rows.append([q for t in T for q in (b.get(t, K(0)).x, b.get(t, K(0)).y)])
    return 2*(n+1) - rank(rows)
k2, k3, k4 = ker(2), ker(3, ((3, 2), (0, 5))), ker(4)
res = bracket({(2, 1): K(1)}), bracket({(2, 1): K(0, 1)})
ck((k2, k3, k4) == (0, 2, 0) and all(set(b) <= {(3, 2)} for b in res), "kernel")
print(f"B shape-preserving gauges, real dimension: degree 2: {k2}; degree 3: {k3} (the resonant z^2 zbar); degree 4: {k4}")

# C: SD-007 (A) and SD-013 section 3 on the truncated jet
m_, a_, b_ = mu.c(), A.c(), B0.c(); c = 29/216; tau = 2/math.sqrt(3); w = 6*tau; al = 0.7-0.4j
print(f"C 2|B| = {2*abs(b_)/w:.4e}; L'' amplitude = {2*abs(b_)*math.sqrt(math.pi*w/math.sinh(math.pi*w))/w**2:.3e}")
for z0 in (0.2, 0.15*cmath.exp(0.5j)):
    z = complex(z0); th = cmath.phase(z); X = []; m = 0; M = 3_000_000; nxt = 100_000
    while m < M:
        zb = z.conjugate(); q = (z*zb).real
        zn = z*(1 + m_*q + a_*q*q) + b_*zb**5
        th += cmath.phase(zn/z); z = zn; m += 1
        if m == nxt:
            u = z
            for _ in range(6): u = z - al*u*u*u.conjugate()     # z = u + al u^2 ubar
            q = abs(z)**2; X.append((m, 1/q - m + c*math.log(m), 1/abs(u)**2 - 1/q)); nxt = int(nxt*1.06)
    B = b_*cmath.exp(-6j*(th + tau*math.log(M)))/(1j*w)
    raw = [x for _, x, _ in X]; cor = [x + 2*(B*cmath.exp(1j*w*math.log(k))).real for k, x, _ in X]
    sp = lambda v: max(v)-min(v)
    ck(sp(cor) < 0.05*sp(raw) and abs(sp(raw)-4*abs(B)) < 0.05*4*abs(B), "law (A)")
    ck(all(abs(x-2*al.real) < 1e-4 for *_, x in X), "shift d")
    print(f"C z0={z0:.3f}: spread of centred 1/q for m=1e5..3e6: {sp(raw):.5f} (4|B|={4*abs(B):.5f}); after removing the predicted term {sp(cor):.5f}; 1/r-1/q -> {X[-1][2]:.6f} (d={2*al.real})")
print("RESULT", "FAIL" if fail else "PASS"); sys.exit(bool(fail))
