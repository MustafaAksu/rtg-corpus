"""Exact coefficient check for the relayed RER R2 native-flat age-pair proofs.

Checks algebra of the supplied modal cubic only. No full-map iteration,
C2 chart construction, analytic remainder certificate, or reviewer replay.
"""
import sympy as s

b, h, x, y = s.symbols('b h x y', real=True)
t = s.symbols('t', real=True)
vr, vi, wr, wi = s.symbols('vr vi wr wi', real=True)
i = s.I
mu = -s.Rational(1, 2) - 2*i*s.sqrt(3)/3
u = x + i*y
q = x*x + y*y
z = t*u
Q = t*t*q
D = s.expand(i*b*(mu/4 - 3*(mu + 2*s.re(mu))/4))
assert s.simplify(D - b*(-1/s.sqrt(3) + i)) == 0
print('degree-five graph defect coefficient: PASS')
a = h*D
K = s.expand(2*i*b*mu*s.conjugate(a)/3)
assert s.simplify(K - h*b*b*(-s.Rational(7, 9) - i*s.sqrt(3)/3)) == 0
print('complex parent-successor coefficient K: PASS')

# Keep generic higher graph terms to test the leading order, not just a
# pair of truncated leading monomials with the corrections set to zero.
dm = i*b*Q*z + t**5*(vr + i*vi)
delta = a*Q**2*z + t**7*(wr + i*wi)
dn = dm + delta

def fs(d):
    return mu*(3*Q*z/4 + d*d*s.conjugate(z)/3
               + 2*d*s.conjugate(d)*z/3)

p = s.Poly(s.expand(fs(dn) - fs(dm)), t)
assert all(p.nth(j) == 0 for j in range(9))
assert s.simplify(p.nth(9) - K*q**4*u) == 0
assert p.nth(10) == 0
print('parent cubic difference through degree 10, generic corrections: PASS')

# The leading parent value is z; its O(t**3) correction contributes to
# the squared-norm difference only from degree 12 onward.
scalar10 = s.simplify(2*s.re(s.conjugate(u)*K*q**4*u))
assert s.simplify(scalar10 + s.Rational(14, 9)*h*b*b*q**5) == 0
print('squared-parent-norm degree-ten coefficient: PASS')
print('PASS; coefficient algebra only; analytic remainder and embedding proofs in review record')
