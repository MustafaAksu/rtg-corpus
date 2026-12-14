"""SESSION exact finite tests for DYAD §6.16. Run with Python 3, no arguments."""
from pathlib import Path
import sys
import hashlib
from fractions import Fraction
from math import factorial

folder = Path(__file__).resolve().parents[3] / 'upload/corpus-originals-20261123'
engine = folder / 'dyad_return_qchi_exact.py'
if hashlib.sha256(engine.read_bytes()).hexdigest() != 'e45286fa100b2b31c4d547e8513e23f926b2bda36d31938577fa9f312ca350f6':
    raise ValueError('engine mismatch')
sys.path.insert(0, str(folder))
from dyad_return_qchi_exact import P, Q


def compose(a, b):
    return a.compose(b, b.conj())


def power(a, n):
    result = a
    for _ in range(1, n):
        result = compose(a, result)
    return result


def order(a):
    return min((sum(k) for k, v in a.d.items() if not v.iszero()), default=float('inf'))


def test(n):
    limit = n + 1
    z = P({(1, 0): Q(1)}, limit)
    one = P({(0, 0): Q(1)}, limit)
    lam = Q(Fraction(1, 2), Fraction(1, 2))
    eta = (z-z.conj()).scale(Q(0, Fraction(-1, 3)))
    omega = lam*lam
    rho = z-eta.scale(omega)
    # Raw dyad map in the linear frame, as in the owner R0 certificate.
    sine = exponential = z-z
    u = v = one
    for i in range(1, limit+1):
        u, v = u*eta, v*rho
        if i % 2:
            sine = sine + u.scale(Q(Fraction((-1)**(i//2), factorial(i))))
        exponential = exponential + v.scale(Q(Fraction(1, factorial(i))))
    t = rho-sine+(eta+exponential-sine).scale(omega)
    f = power(t, 6)
    # Degree i correction to the sixth iterate is six times the correction.
    k = z
    for i in range(2, limit+1):
        k = k + (f-power(k, 6)).deg(i).scale(Q(Fraction(1, 6)))
    inv = z
    for _ in range(limit):
        inv = inv + (z-compose(k, inv))
    j = compose(t, inv)
    g, r = power(j, 2), power(j, 3)
    checks = {
        'cubic': f.get((2, 1)) == Q(Fraction(-1, 2), Fraction(-2, 3)),
        'K6': order(power(k, 6)-f) > limit,
        'DJ': order(j-z.scale(lam)) >= 2,
        'J6': order(power(j, 6)-z) > limit,
        'JT': order(compose(j,t)-compose(t,j)) > limit,
        'JF': order(compose(j,f)-compose(f,j)) > limit,
        'G K2': order(compose(g,power(k,2))-power(t,2)) > limit,
        'R K3': order(compose(r,power(k,3))-power(t,3)) > limit,
    }
    # Perturb by conjugacy at m=n-1. Pick a nonresonant monomial.
    m = n-1
    term = (m,0) if m % 3 != 1 else (0,m)
    h = z + P({term: Q(1)}, limit)
    hi = z
    for _ in range(limit):
        hi = hi + (z-compose(h,hi))
    for label, base, period in [('J',j,6), ('G',g,3)]:
        other = compose(h,compose(base,hi))
        checks[label+' period'] = order(power(other,period)-z) > limit
        checks[label+' discrepancy'] = order(other-base) == m
        checks[label+' obstruction'] = order(compose(other,f)-compose(f,other)) == n+1
    failed = [name for name, ok in checks.items() if not ok]
    if failed:
        raise ArithmeticError((n, failed))
    print(f'N={n} precision={limit} checks={len(checks)} PASS')


if __name__ == '__main__':
    for degree in (3, 4, 5, 6, 8, 9):
        test(degree)
