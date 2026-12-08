#!/usr/bin/env python3
"""Exact rational truncated-ideal checks for the complexified NF6 fixed algebra.
Use z=x+i*sqrt(3)*y and the real vector components, then extend scalars.
The finite check supports, but does not replace, the written all-tail proof.
"""
from fractions import Fraction as Q
from math import comb


def cmul(a, b):
    return (a[0]*b[0]-3*a[1]*b[1], a[0]*b[1]+a[1]*b[0])


def cpow(a, n):
    v = (Q(1), Q(0))
    for _ in range(n):
        v = cmul(v, a)
    return v


def real_components(terms):
    p = [{}, {}]
    for j, k, coeff in terms:
        for a in range(j+1):
            for b in range(k+1):
                t = (j+k-a-b, a+b)
                v = cmul(coeff, cmul(cpow((0, 1), a), cpow((0, -1), b)))
                for i in range(2):
                    p[i][t] = p[i].get(t, Q(0)) + comb(j, a)*comb(k, b)*v[i]
    return [{t: v for t, v in q.items() if v} for q in p]


def monomials(n):
    return [(j, d-j) for d in range(n+1) for j in range(d+1)]


def rank(rows):
    if not rows:
        return 0
    rows = [r[:] for r in rows]
    k = 0
    for col in range(len(rows[0])):
        p = next((i for i in range(k, len(rows)) if rows[i][col]), None)
        if p is None:
            continue
        rows[k], rows[p] = rows[p], rows[k]
        v = rows[k][col]
        for i in range(k+1, len(rows)):
            if rows[i][col]:
                a = rows[i][col]/v
                rows[i] = [x-a*y for x, y in zip(rows[i], rows[k])]
        k += 1
    return k


def length_components(terms, n):
    basis = monomials(n)
    rows = []
    for p in real_components(terms):
        if not p:
            continue
        d = min(sum(t) for t in p)
        for j, k in monomials(n-d):
            rows.append([p.get((a-j, b-k), Q(0)) for a, b in basis])
    return len(basis)-rank(rows)


mu = (Q(-1, 2), Q(-2, 3))
A = (Q(-97, 432), Q(197, 324))
B = (Q(-49, 8640), Q(-307, 25920))
actual = [(2, 1, mu), (3, 2, A), (0, 5, B)]
control = actual[:2]
# Degree-seven perturbations of both types; not the unknown exact remainder.
perturbed = actual + [(7, 0, (Q(3, 7), Q(2, 9))), (0, 7, (Q(-5, 11), Q(1, 4)))]
expected = [1, 3, 6, 8, 10, 12, 13, 13]
expected_control = [1, 3, 6, 8, 10, 12, 14, 16]
lengths = [length_components(actual, n) for n in range(8)]
negative = [length_components(control, n) for n in range(8)]
variant = [length_components(perturbed, n) for n in range(8)]
hilbert = [lengths[0]]+[b-a for a, b in zip(lengths, lengths[1:])]
print('degrees:', list(range(8)))
print('NF6 quotient dimensions:', lengths)
print('NF6 associated graded dimensions:', hilbert)
print('B=0 negative control:', negative)
print('degree-7 perturbation:', variant)
assert lengths == expected and negative == expected_control and variant == expected
assert hilbert == [1, 2, 3, 2, 2, 2, 1, 0]
print('RESULT PASS')
