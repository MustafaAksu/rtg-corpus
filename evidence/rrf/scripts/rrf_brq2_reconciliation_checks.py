#!/usr/bin/env python3
"""RRF BR-Q2 reconciliation checks (Claude reviewer; stdlib only; independent of #414's SymPy checker).

Exact arithmetic in Z[t]/Phi_{2n}(t) with integer coefficient lists. Exit 0 iff all pass.
 V1 dyadic decoder (#414 P4 positive): n in {2,4,8,16,32}; E(Z)=1+eps*pi and P=(-1)^{G'(1)} for Gamma.
    Exhaustive ordered pairs for n<=8, 20000 random pairs for n=16,32.
 V2 composite non-dyadic collision (P4 neg. I): all composite n<=60 with odd prime p, d=n/p>1.
 V3 odd-prime subset-product collision (P4 neg. II): primes 5<=p<=47.
 V4 zero fibre (P4 full cube): all non-dyadic n<=40.
 V5 phase-power boundary (P3 theorem): singleton at index 2, 5<=n<=200: u^n != -1, 0<arg z<pi/n (n>5).
 V6 hexagon: Z = lambda*W on the B-image 6-cycle (P5).
 NC negative control: a corrupted decoder (flip one coefficient) must fail V1 at n=8.
"""
import cmath, itertools, math, random, sys
def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b): out[i + j] += x * y
    return out
def pdivmod(a, b):
    a = a[:]; q = [0] * max(1, len(a) - len(b) + 1)
    while len(a) >= len(b) and any(a):
        k = len(a) - len(b); c = a[-1]; q[k] = c
        for i, y in enumerate(b): a[i + k] -= c * y
        while a and a[-1] == 0: a.pop()
    return q, a
_c = {}
def cyclo(m):
    if m not in _c:
        num = [-1] + [0] * (m - 1) + [1]
        for d in range(1, m):
            if m % d == 0: num, r = pdivmod(num, cyclo(d)); assert not any(r)
        while num and num[-1] == 0: num.pop()
        _c[m] = num
    return _c[m]
def red(a, phi):
    _, r = pdivmod(a, phi); return tuple(r + [0] * (len(phi) - 1 - len(r)))
def Zp(x):  # 1-(1-t)P_X(t)
    a = [1] + [0] * len(x)
    for i, v in enumerate(pmul([1, -1], list(x))): a[i] -= v
    return a
def conj(a, n):  # t -> t^{-1} = t^{2n-1} in Z[lambda]
    out = [0] * (2 * n)
    for i, c in enumerate(a): out[(-i) % (2 * n)] += c
    return out
def r(x): return -1 if sum(x) % 2 else 1
fails = []
def check(name, ok, info=""):
    print(("PASS " if ok else "FAIL ") + name + (" " + info if info else "")); (fails.append(name) if not ok else None)
def decode(G):  # G reduced mod t^n+1, dual-number eps-coefficient G'(1) mod 2; constant G(1) odd
    return (-1) ** (sum(i * c for i, c in enumerate(G)) % 2), sum(G) % 2
def V1(n, exhaustive, npairs, corrupt=False):
    phi = cyclo(2 * n); assert phi == [1] + [0] * (n - 1) + [1]
    def st(): return tuple(random.randint(0, 1) for _ in range(n))
    if exhaustive:
        X = list(itertools.product((0, 1), repeat=n)); pairs = itertools.product(X, X)
    else:
        pairs = ((st(), st()) for _ in range(npairs))
    ok = True; cnt = 0; zcache = {}
    for x, y in pairs:
        zx = zcache.setdefault(x, red(Zp(x), phi)); zy = zcache.setdefault(y, red(Zp(y), phi))
        e, const = decode(list(zx))
        if not (const == 1 and e == r(x)): ok = False
        G = list(red(pmul(list(red(conj(list(zx), n), phi)), list(zy)), phi))
        if corrupt: G[1] += 1
        d, c1 = decode(G)
        if c1 != 1 or d != r(x) * r(y): ok = False
        cnt += 1
    return ok, cnt
random.seed(20261130)
for n in (2, 4, 8, 16, 32):
    ok, cnt = V1(n, n <= 8, 20000)
    check(f"V1 dyadic decoder n={n}", ok, f"pairs={cnt}")
ok, _ = V1(8, True, 0, corrupt=True)
check("NC corrupted decoder fails at n=8", not ok)
def primes(m): return [p for p in range(3, m + 1) if all(p % q for q in range(2, int(p ** .5) + 1))]
def dyadic(n): return n & (n - 1) == 0
ok2 = True; tested = []
for n in range(2, 61):
    if dyadic(n): continue
    for p in primes(n):
        if n % p == 0 and n // p > 1:
            d = n // p; phi = cyclo(2 * n)
            x = tuple(1 if (j % d == 0 and (j // d) % 2 == 0) else 0 for j in range(n))
            y = tuple(1 if (j % d == 0 and (j // d) % 2 == 1) else 0 for j in range(n))
            zx, zy = red(Zp(x), phi), red(Zp(y), phi)
            if not (zx == zy and any(zx) and r(x) == -r(y)): ok2 = False
            tested.append((n, p)); break
check("V2 composite collision (identical nonzero Z, opposite sign)", ok2, f"cases={len(tested)} n<=60")
ok3 = True; ps = [p for p in primes(47) if p >= 5]
for p in ps:
    n = p; phi = cyclo(2 * n); l = (p + 1) // 2
    jof = {(l * j) % p: j for j in range(p)}
    def state(S):  # u in S iff (-1)^j (2x_j-1)=1, u = l*j
        x = [0] * p
        for u in range(p):
            j = jof[u]; e = 1 if u in S else -1; s = e * (-1) ** j; x[j] = (s + 1) // 2
        return tuple(x)
    X, Y, U, V = (state({0, p - 1}), state({0, 2}), state({0}), state({0, 1, 2, 3}))
    zs = {k: red(Zp(v), phi) for k, v in zip("XYUV", (X, Y, U, V))}
    G1 = red(pmul(list(red(conj(list(zs['X']), n), phi)), list(zs['Y'])), phi)
    G2 = red(pmul(list(red(conj(list(zs['U']), n), phi)), list(zs['V'])), phi)
    if not (G1 == G2 and any(G1) and r(X) * r(Y) == 1 and r(U) * r(V) == -1): ok3 = False
check("V3 odd-prime collision Gamma(X,Y)=Gamma(U,V), products +1/-1", ok3, f"primes={ps}")
ok4 = True; c4 = 0
for n in range(2, 41):
    if dyadic(n): continue
    p = next(q for q in primes(n) if n % q == 0); d = n // p; phi = cyclo(2 * n)
    y = [(-1) ** (j // d) for j in range(n)]; x = tuple((v + 1) // 2 for v in y)
    F = lambda s: (1 - s[-1],) + s[:-1]
    if not (not any(red(Zp(x), phi)) and not any(red(Zp(F(x)), phi)) and r(x) == -r(F(x))): ok4 = False
    c4 += 1
check("V4 zero fibre with both signs (non-dyadic n<=40)", ok4, f"cases={c4}")
ok5 = True
for n in range(5, 201):
    th = math.pi / n; z = 1 - cmath.exp(2j * th) + cmath.exp(3j * th)
    un = (z / abs(z)) ** n
    if abs(un + 1) < 1e-6: ok5 = False
    if n > 5 and not (0 < cmath.phase(z) < th): ok5 = False
    if n == 5 and not (abs(z.imag) < 1e-12 and z.real > 0): ok5 = False
check("V5 singleton(2): u^n != -1 = r; arg in (0, pi/n) for n>5; real positive at n=5", ok5, "n=5..200")
w = cmath.exp(2j * math.pi / 3); lam = cmath.exp(1j * math.pi / 3); x = (0, 0, 0); ok6 = True
for _ in range(6):
    Z = 1 - (1 - lam) * sum(v * lam ** j for j, v in enumerate(x)); W = (x[0] - x[2]) + w * (x[0] + x[1] - 1)
    ok6 &= abs(Z - lam * W) < 1e-12; x = (1 - x[-1],) + x[:-1]
check("V6 hexagon Z = lambda*W on the 6-cycle", ok6)
sys.exit(1 if fails else 0)
