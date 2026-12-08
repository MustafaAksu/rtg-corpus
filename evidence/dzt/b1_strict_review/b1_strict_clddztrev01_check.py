#!/usr/bin/env python3
"""CLDDZTREV01 checks for PR #485 (length 13) and for the orbit datum B in the
review of PR #484. Standard library only.
Part A: exact linear algebra mod a prime p = 1 mod 3 in the coordinates (z,w),
random tails of degree 7..9; supports the written proof. Part B: double
precision [NUM] on the truncated NF6 jet, a model map."""
import cmath, math, random, sys
P = 1000003; assert P % 3 == 1
s3 = next(x for x in range(2, P) if pow(x, (P-1)//3, P) != 1)          # cube-root route to sqrt(-3)
j = pow(s3, (P-1)//3, P); r = (2*j+1) % P; assert r*r % P == P-3       # r = i sqrt3
q = lambda a, b=1: a*pow(b, -1, P) % P
el = lambda x, y: ((x + y*r) % P, (x - y*r) % P)                       # (value, conjugate)
mu, A, B = el(q(-1, 2), q(-2, 3)), el(q(-97, 432), q(197, 324)), el(q(-49, 8640), q(-307, 25920))
random.seed(485); fail = 0
def length(gens, n):
    mon = [(a, d-a) for d in range(n+1) for a in range(d+1)]; idx = {m: i for i, m in enumerate(mon)}
    piv = {}; rk = 0
    for g in gens:
        for (a, b) in mon:
            row = {}
            for (c, d), v in g.items():
                if (a+c, b+d) in idx: k = idx[a+c, b+d]; row[k] = (row.get(k, 0)+v) % P
            row = {k: v for k, v in row.items() if v}
            while row:
                k = min(row)
                if k not in piv: iv = pow(row[k], -1, P); piv[k] = {t: v*iv % P for t, v in row.items()}; rk += 1; break
                f = row[k]
                for t, v in piv[k].items():
                    x = (row.get(t, 0)-f*v) % P
                    if x: row[t] = x
                    else: row.pop(t, None)
    return len(mon)-rk
def gens(b, tail=True):
    f = {(2, 1): mu[0], (3, 2): A[0]}; g = {(1, 2): mu[1], (2, 3): A[1]}
    if b: f[0, 5] = B[0]; g[5, 0] = B[1]
    if tail:
        for h in (f, g):
            for d in (7, 8, 9):
                for a in range(d+1): h[a, d-a] = random.randrange(P)
    return f, g
L = [length(gens(True), 10) for _ in range(12)]; C = [length(gens(False, False), n) for n in (6, 8, 10)]
fail += L != [13]*12 or C != [14, 18, 22]
print("A length with 12 random tails:", L, "; B0=0 control, truncation 6,8,10:", C)

# B: B = a05 exp(-6i theta*)/(i w) for an orbit, its shift, and its image under gauges
m_, a_, b_ = complex(-.5, -2/math.sqrt(3)), complex(-97/432, 197*math.sqrt(3)/324), complex(-49/8640, -307*math.sqrt(3)/25920)
tau = 2/math.sqrt(3); w = 6*tau; c = 29/216
F = lambda z: z*(1+m_*abs(z)**2+a_*abs(z)**4)+b_*z.conjugate()**5
def datum(z, beta, M=400000, G=lambda z: z):
    """beta: the (0,5) coefficient in the coordinate u=G(z); only arg u mod 2pi and log m enter."""
    for _ in range(M): z = F(z)
    u = G(z); return beta*cmath.exp(-6j*(cmath.phase(u)+tau*math.log(M)))/(1j*w)
lam = 1*cmath.exp(0.7j); al = 0.8-0.5j; eta = 2+1j
def cub(z):                                # u with z = u + al u^2 ubar + eta u^3 ubar^2
    u = z
    for _ in range(8): u = z-al*u*u*u.conjugate()-eta*u**3*u.conjugate()**2
    return u
z0 = 0.18+0.05j; x = datum(z0, b_)
T = {"shifted start Fz": datum(F(z0), b_), "cubic+quintic gauge": datum(z0, b_, G=cub),
     "rotation z=lam u": datum(z0, b_*lam.conjugate()**5/lam, G=lambda z: z/lam)}
y = datum(0.18*cmath.exp(0.6j), b_)
print("B B(z0) =", f"{x:.6f}", "; relative change:", {k: f"{abs(v-x)/abs(x):.1e}" for k, v in T.items()}, "; other orbit:", f"{abs(y-x)/abs(x):.2f}")
fail += any(abs(v-x) > 2e-3*abs(x) for v in T.values()) or abs(y-x) < .1*abs(x)
print("RESULT", "FAIL" if fail else "PASS"); sys.exit(bool(fail))
