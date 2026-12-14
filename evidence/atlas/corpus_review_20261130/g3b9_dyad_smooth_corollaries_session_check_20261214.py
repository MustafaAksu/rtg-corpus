"""Finite SESSION checks for F3. Run with Python 3 and SymPy."""
from sympy import Rational, Symbol, expand, simplify, pi, sin, cos, sqrt, diff

e = Symbol('e', positive=True)
t = Symbol('t', real=True)
h = t + sin(2*pi*t)/(4*pi)
def value(u):
    return h.subs(t, u)

checks = {
    'lift': simplify(value(t+1)-h-1) == 0,
    'derivative': simplify(diff(h,t)-1-cos(2*pi*t)/2) == 0,
    'half_at_zero': value(Rational(1,2))-value(0) == Rational(1,2),
    'clock_gap': simplify(value(Rational(2,3))-value(Rational(1,6))-Rational(1,2)) == -sqrt(3)/(4*pi),
}
for m in (1, 2, 3, 6, 12, 31):
    # Bound error in the sum of increments by summing their relative errors.
    delta = 0
    total = 0
    for j in range(m):
        total += delta
        delta = (1+e)*delta + e
    checks[f'sum_{m}'] = expand(e*(total+m)-((1+e)**m-1)) == 0
    checks[f'first_order_{m}'] = expand(total).coeff(e,1) == m*(m-1)//2
    checks[f'small_{m}'] = expand(total).subs(e, Rational(1,4*m)) < Rational(m,2)
    if m > 1:
        checks[f'nonconstant_{m}'] = simplify(
            value(t+Rational(1,m))-h-Rational(1,m)).subs(t,Rational(1,4)).simplify() < 0
failed = [name for name, ok in checks.items() if not ok]
if failed:
    raise ArithmeticError(failed)
print(f'{len(checks)} exact checks PASS')
