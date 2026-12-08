#!/usr/bin/env python3
"""CLDDZTREV01 check of SD-001 (sign of N_+(M_p)). Standard library only.
Written without opening the LIT scripts. Finite checks support the written
proof; they are not a proof. Part A is double precision [NUM]; B, C, D are
exact integer arithmetic."""
import cmath, math, random, sys
from math import gcd

def factor(n):
    f = {}; q = 2
    while q * q <= n:
        while n % q == 0: f[q] = f.get(q, 0) + 1; n //= q
        q += 1
    if n > 1: f[n] = f.get(n, 0) + 1
    return f

def negative(p):                       # SD-001 section 2
    f = factor(p); j = f.pop(2)
    if not f: return j >= 4            # case 1
    if f == {3: 1} and j >= 3: return True   # case 2
    if j == 2 and len(f) == 1 and p != 12:   # case 3
        return next(iter(f)) % 8 in (3, 5)
    return False

def magnitude_log2(p):                 # adopted DZT-THM-CASCADE-NORM-LAW
    f = factor(p); phi = p
    for q in f: phi = phi // q * (q - 1)
    j = f.pop(2); d = phi // 4 + (not f) + (f == {3: 1})
    ell = 1
    if j == 3 and len(f) == 1:
        q, a = next(iter(f.items()))
        if q**a % 4 == 1: ell = q
    return 2 * math.log2(ell) - d

def conj(p, a):                        # sigma_a(M_p) from the Dyadic closed form
    L = cmath.exp(2j * math.pi * a / p); I = (1, 1j, -1, -1j)[a % 4]
    Q = L**5 * (I*L*L + I - L*L + 1) / (2 * (L + 1)**4 * (L*L + L + 1))
    return Q / (I * L**3)

bad = 0
# A: direct conjugate products on 0<a<p/2: reality, sign and magnitude
nA = 0; im = err = 0.0; least = 9e9
for p in range(12, 2001, 4):
    sg, lg = 1, 0.0
    for a in range(1, p // 2, 2):
        if gcd(a, p) == 1:
            z = conj(p, a); im = max(im, abs(z.imag) / abs(z)); least = min(least, abs(z))
            if z.real < 0: sg = -sg
            lg += math.log2(abs(z))
    e = abs(lg - magnitude_log2(p)); err = max(err, e)
    bad += (sg < 0) != negative(p) or e > 1e-6; nA += 1
print(f"A p=12..2000: {nA} points, bad {bad}; max rel imag {im:.1e}, max |log2 error| {err:.1e}, min |conjugate| {least:.1e}")

# B: integer parity count on a = 1 mod 4 (strict inequalities)
def parity(p):
    c = 0
    for a in range(1, p, 4):
        if gcd(a, p) == 1: c += (p < 8*a < 5*p) + (p < 3*a < 2*p)
    return c & 1
b = neg = 0
for p in range(12, 12001, 4):
    n = negative(p); neg += n; b += parity(p) != n
random.seed(20261208)
big = {4*random.randrange(3001, 150000) for _ in range(60)}
for q in (3, 5, 7, 11, 13, 17, 23):
    for j in range(2, 8):
        x = q
        while x * 2**j <= 600000:
            if x * 2**j > 12000: big.add(x * 2**j)
            x *= q
big |= {2**j for j in range(14, 20)}
bb = sum(parity(p) != negative(p) for p in big)
print(f"B p=12..12000: {neg} negative, mismatches {b}; {len(big)} larger p up to {max(big)}: mismatches {bb}")
bad += b + bb

# C: interval lemmas of 3.3-3.5, endpoints as integers
def A(t, r): return sum(x % 4 == r and t < 2*x < 5*t for x in range(4*t))
def B(t, r): return sum(x % 4 == r and 4*t < 3*x < 8*t for x in range(4*t))
c = 0
for t in range(1, 401):
    for r in (1, 3):
        c += B(t, r) % 2 != ((t % 3 == 0) if t % 2 else (1 + (t % 3 == 0)) % 2)
        if t % 4 == 0: want = 0
        elif t % 2 == 0: want = (1 + (r == t//2 % 4)) % 2
        else: want = (1 + (t % 8 in (5, 7)) + (r == 3)) % 2
        c += A(t, r) % 2 != want
print(f"C interval lemmas t=1..400, r=1,3: mismatches {c}"); bad += c

# D: negative controls; each altered statement must fail
ctrl = {
 "no p=12 exception": lambda p: True if p == 12 else negative(p),
 "case 2 dropped": lambda p: negative(p) and not (p % 3 == 0 and p % 8 == 0),
 "case 3 with l=5,7 mod 8": lambda p: (lambda f: next(iter(f)) % 8 in (5, 7))({k: v for k, v in factor(p).items() if k != 2}) if p % 8 == 4 and len(factor(p)) == 2 else negative(p),
}
for name, f in ctrl.items():
    miss = [p for p in range(12, 1001, 4) if f(p) != parity(p)]
    print(f"D control '{name}': {len(miss)} mismatches, first {miss[:3]}"); bad += not miss
print("RESULT", "PASS" if not bad else "FAIL"); sys.exit(bool(bad))
