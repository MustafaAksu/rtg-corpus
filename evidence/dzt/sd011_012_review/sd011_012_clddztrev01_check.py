#!/usr/bin/env python3
"""CLDDZTREV01 check of SD-011 and SD-012. Needs mpmath. Written without opening
the LIT scripts. Part A is 40-digit numerics [NUM]; part B is exact finite group
arithmetic. Finite checks support the written proofs; they are not proofs."""
import sys
from math import gcd, log
from mpmath import mp, mpf, pi, sin, cos, zeta, nstr
mp.dps = 40; fail = 0
def ck(x, m):
    global fail
    if not x: fail += 1; print("FAIL", m)
def primes(n):
    f = []; q = 2
    while n > 1:
        if n % q == 0:
            f.append(q)
            while n % q == 0: n //= q
        q += 1
    return f
chi = lambda n: (0, 1, 0, -1)[n % 4]
beta = lambda r: (zeta(r, mpf(1)/4) - zeta(r, mpf(3)/4))/mpf(4)**r
def J(p, r):
    x = mpf(p)**r
    for q in primes(p): x *= 1 - mpf(q)**-r
    return x
def C(p, r):
    x = mpf(p)**r
    for q in primes(p): x *= 1 - chi(q)*mpf(q)**-r
    return x
def conj(p):                               # (b, m_p(b)), from the closed-form real conjugate
    g = -1 if (p//4) % 2 == 0 else 1; out = []
    for b in range(1, p//2, 2):
        if gcd(b, p) == 1:
            x = pi*b/p; out.append((b, (cos(2*x) + g*chi(b)*sin(2*x))/(16*sin(x)**4*(2*cos(2*x) - 1))))
    return g, out
P = [64, 100, 256, 420, 500, 1024, 1500, 2048, 2916, 4096, 4620, 5000]
worst = {}; ctl = 0; share = {}; prof = 0
for p in P:
    g, v = conj(p)
    for k in (1, 2, 3):
        t = (zeta(4*k)*J(p, 4*k)/pi**(4*k) + 2*k*g*beta(4*k-1)*C(p, 4*k-1)/pi**(4*k-1)
             + mpf(2*k*(3*k+1))/3*zeta(4*k-2)*J(p, 4*k-2)/pi**(4*k-2))/mpf(16)**k
        E = p*(1+log(p)) if k == 1 else mpf(p)**(4*k-3)
        for name, s in (("S", sum(m**k for _, m in v)), ("A", sum(abs(m)**k for _, m in v))):
            worst[name+str(k)] = max(worst.get(name+str(k), 0), abs(s-t)/E)
        wrong = t - 4*k*g*beta(4*k-1)*C(p, 4*k-1)/pi**(4*k-1)/mpf(16)**k
        if p == 4096: s0 = sum(m**k for _, m in v); ctl += abs(s0-wrong) > 100*abs(s0-t)   # relative test
    l1 = sum(abs(16*pi**4*m/mpf(p)**4 - mpf(b)**-4) for b, m in v); prof = max(prof, p*l1)
    if p in (4096, 4620): share[p] = [nstr(abs(v[0][1])**k/sum(abs(m)**k for _, m in v), 7) for k in (1, 2)]
ck(all(x < 5 for x in worst.values()) and ctl == 3 and prof < 20, "moments")
print("A scaled remainders |moment - three terms|/E_k, 12 values p=64..5000:", {k: nstr(x, 3) for k, x in worst.items()})
print(f"A wrong-sign control rejected {ctl}/3; max p*l1 distance on b<p/2: {nstr(prof, 4)}")
print("A b=1 share, k=1,2:", share, "; limits for powers of 2:", [nstr(1/((1-mpf(2)**(-4*k))*zeta(4*k)), 7) for k in (1, 2)])
# B: subgroup tests in (Z/l)^x
n = 0
for p in range(12, 121, 4):
    for q in range(12, 121, 4):
        g = gcd(p, q); l = p*q//g; U = [a for a in range(l) if gcd(a, l) == 1]
        ep = {a for a in U if a % p in (1, p-1)}; eq = {a for a in U if a % q in (1, q-1)}
        ck(ep & eq == {1, l-1}, ("E_pE_q", p, q))
        ck({a for a in U if a % p == 1} & eq == {1}, ("K_pE_q", p, q))
        prod = {a*b % l for a in ep for b in eq}          # group of E_p meet E_q
        ck(prod == {a for a in U if a % g in (1, g-1)}, ("E_p meet E_q", p, q))
        orb = {(min(a % p, -a % p), min(a % q, -a % q)) for a in U}
        ph = lambda m: sum(gcd(a, m) == 1 for a in range(m))
        ck(2*len(orb) == len(U) and len(orb)*2*ph(g) == ph(p)*ph(q), ("joint orbit", p, q)); n += 1
print(f"B fields and joint orbits, p,q=12..120: {n} pairs, failures {fail}")
c = 0; f0 = fail
for p in range(12, 101, 4):
    for m in range(1, 221):                # E_p in K_m iff every unit = 1 mod m is +-1 mod p
        l = p*m//gcd(p, m)
        inside = all(a % p in (1, p-1) for a in range(1, l+1, m) if gcd(a, l) == 1)
        ck(inside == (m % p == 0), ("conductor", p, m)); c += 1
print(f"B conductor test E_p in K_n iff p|n, p=12..100, n=1..220: {c} cases, failures {fail-f0}")
print("RESULT", "FAIL" if fail else "PASS"); sys.exit(bool(fail))
