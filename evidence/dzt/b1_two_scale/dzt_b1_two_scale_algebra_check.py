#!/usr/bin/env python3
"""Exact Laurent-polynomial identities for the two-scale B1 candidate.
K, C, D are independent formal scalars and T is invertible. This checks
only the recurrence and Hankel algebra, not the analytic orbit limit.
"""


def mon(k=0, c=0, d=0, t=0, coef=1):
    return {(k, c, d, t): coef} if coef else {}


def add(*ps):
    out = {}
    for p in ps:
        for m, v in p.items():
            out[m] = out.get(m, 0) + v
    return {m: v for m, v in out.items() if v}


def scale(p, n):
    return {m: n*v for m, v in p.items() if n*v}


def mul(p, q):
    out = {}
    for m, a in p.items():
        for n, b in q.items():
            k = tuple(x+y for x, y in zip(m, n))
            out[k] = out.get(k, 0) + a*b
    return {m: v for m, v in out.items() if v}


def w(j):
    return add(mon(k=1), mon(c=1, t=j), mon(d=1, t=-j))


def delta(j):
    return add(w(j+1), scale(w(j), -1))


s = add(mon(t=1), mon(t=-1))
# At j=0 the difference amplitudes are C*(T-1), D*(T^-1-1).
amp_product = mul(add(mon(t=1), mon(coef=-1)),
                  add(mon(t=-1), mon(coef=-1)))
expected_det = mul(mul(mon(c=1, d=1), amp_product),
                   add(mon(t=2), mon(coef=-2), mon(t=-2)))
for j in range(8):
    d0, d1, d2 = (delta(j+i) for i in range(3))
    assert not add(d2, scale(mul(s, d1), -1), d0)
    det = add(mul(d0, d2), scale(mul(d1, d1), -1))
    assert det == expected_det
    assert det  # not the zero Laurent polynomial
    assert add(d2, mul(s, d1), d0)  # reversed recurrence sign
    assert not add(w(j+3), scale(mul(add(mon(), s), w(j+2)), -1),
                   mul(add(mon(), s), w(j+1)), scale(w(j), -1))
print('exact Laurent recurrence: 8/8')
print('exact Hankel determinant identity: 8/8')
print('exact weight cubic recurrence: 8/8')
print('wrong recurrence sign rejected: 8/8')
print('RESULT PASS')
