#!/usr/bin/env python3
"""Exact check of the written coefficient equations in the NF6 gauge-shape proof
(DZT_SD007_SD013_PROOF_REVIEW.md section 4, corrected). Standard library only.
The bracket Df3[g]-Dg[f3] is built by differentiating polynomials, not from the
coefficient formula; every equation used in the text is then compared with it."""
import random, sys
from fractions import Fraction as Fr
class K:                                   # x + y*i*sqrt3
    def __init__(s, x, y=0): s.x, s.y = Fr(x), Fr(y)
    def __add__(s, o): return K(s.x+o.x, s.y+o.y)
    def __sub__(s, o): return K(s.x-o.x, s.y-o.y)
    def __mul__(s, o): return K(s.x*o.x-3*s.y*o.y, s.x*o.y+s.y*o.x)
    def __eq__(s, o): return s.x == o.x and s.y == o.y
    def bar(s): return K(s.x, -s.y)
    def inv(s): n = s.x**2+3*s.y**2; return K(s.x/n, -s.y/n)
O = K(0); n_ = lambda k: K(k)
def padd(p, q, s=1):
    r = dict(p)
    for k, v in q.items(): r[k] = r.get(k, O) + n_(s)*v
    return r
def pmul(p, q):
    r = {}
    for (a, b), v in p.items():
        for (c, d), w in q.items(): r[a+c, b+d] = r.get((a+c, b+d), O) + v*w
    return r
dz = lambda p: {(j-1, k): n_(j)*v for (j, k), v in p.items() if j}
dw = lambda p: {(j, k-1): n_(k)*v for (j, k), v in p.items() if k}
bar = lambda p: {(k, j): v.bar() for (j, k), v in p.items()}
D = lambda f, g: padd(pmul(dz(f), g), pmul(dw(f), bar(g)))     # real differential
m = K(Fr(-1, 2), Fr(-2, 3)); b = m.bar(); f3 = {(2, 1): m}
random.seed(4); R = lambda: K(random.randint(-9, 9), random.randint(-9, 9)); bad = 0
t = n_(2); EQ = {                          # (j,k): coefficient of g_jk as written, partner index
 (2,0): (O, (1,1)), (1,1): (m-b, (2,0)), (0,2): (t*(m-b), None),
 (3,0): (O-m, (1,2)), (2,1): (O-b, (2,1)), (1,2): (m-t*b, (3,0)), (0,3): (t*m-n_(3)*b, None),
 (4,0): (O-t*m, (1,3)), (3,1): (O-(m+b), (2,2)), (2,2): (O-t*b, (3,1)), (1,3): (m-n_(3)*b, (4,0)), (0,4): (t*m-n_(4)*b, None)}
for _ in range(50):
    for n in (2, 3, 4):
        g = {(j, n-j): R() for j in range(n+1)}; B = padd(D(f3, g), D(g, f3), -1)
        for j in range(n+1):
            c, q = EQ[j, n-j]; want = c*g[j, n-j] + (m*g[q].bar() if q else O)
            bad += not B.get((j+1, n-j+1), O) == want
print("12 coefficient equations, 50 random g per degree, mismatches:", bad)
# eliminations: each final factor must be nonzero
h = K(Fr(1, 2))
F = {"deg2 (0,2) 2(mu-mubar)": t*(m-b), "deg3 (0,3) 2mu-3mubar": t*m-n_(3)*b, "deg3 (1,2) 2(mu-mubar)": t*(m-b),
     "deg4 (0,4) 2mu-4mubar": t*m-n_(4)*b, "deg4 (1,3) 3mu/2-3mubar": (m-n_(3)*b)+h*m,
     "deg4 (2,2) -mubar(mu+2mubar)/(mu+mubar)": (O-t*b) + m*(b*(m+b).inv())}
ck = O - b*(m+t*b)*(m+b).inv(); bad += not F["deg4 (2,2) -mubar(mu+2mubar)/(mu+mubar)"] == ck
for k, v in F.items(): bad += v == O; print(f"{k} = {v.x} + {v.y} i sqrt3")
w = {(3, 1): R(), (2, 2): R()}; old = (O-m)*w[3, 1] + m*w[2, 2].bar()
B = padd(D(f3, w), D(w, f3), -1); print("control: the old (3,1) equation is rejected:", not B[4, 2] == old); bad += B[4, 2] == old
print("RESULT", "FAIL" if bad else "PASS"); sys.exit(bool(bad))
