#!/usr/bin/env python3
"""Independent exact algebra for GPTDYADREV01. No RTG campaign imports or runs."""
import sympy as sp
from sympy import QQ
from sympy.polys.rings import ring

K = QQ.algebraic_field(sp.sqrt(-3))
R, z, w = ring('z,w', K)
J = K.from_sympy(sp.sqrt(-3))
def Q(a, b=0):
    return K.convert(sp.Rational(a)) + K.convert(sp.Rational(b))*J

def cut(p, n=5):
    return R.from_dict({m:v for m,v in p.items() if m[0]+2*m[1] <= n})

def series(p, coeff):
    out, pw = R.zero, R.one
    for a in coeff:
        out += pw*K.convert(a)
        pw = cut(pw*p)
    return cut(out)

om, omb = Q('-1/2','1/2'), Q('-1/2','-1/2')
eta = (z-w)*K.quo(K.one, om-omb)
rho = z-om*eta
# Direct weighted composition in the eigenframe, not the package's
# total-degree primitive-frame composition followed by conversion.
for _ in range(6):
    sn = series(eta, [0,1,0,sp.Rational(-1,6),0,sp.Rational(1,120)])
    em = series(rho, [0,1,sp.Rational(1,2),sp.Rational(1,6),sp.Rational(1,24),sp.Rational(1,120)])
    rho,eta = rho-sn,eta+em-sn
Fz,Fw = cut(rho+om*eta),cut(rho+omb*eta)
mu,mub = Q('-1/2','-2/3'),Q('-1/2','2/3')
C,D,H = Q('-1/16','7/144'),Q('1/3','-1/9'),Q('-61/2160','43/6480')
assert cut(Fz,4) == z+mu*z*z*w+C*z**4
assert Fw == w+mub*z*w*w+D*z**3*w+H*z**5
assert Fz.get((0,2),K.zero) == K.zero
ks = Q('-64/19','-16/19')
alpha = Q('-102/19','-16/19')
assert D == ks*C
assert 2*(mub-mu) == ks*mu
assert 2+alpha == ks
A,B = mub-2*mu,D-2*C
assert B*B-4*A*H == Q('1277/4320','281/12960')
a0 = K.quo(-C,mu)
assert a0 == Q('1/24','1/24')
assert A*a0*a0+B*a0+H == Q('-49/8640','307/25920')
assert A*a0*a0+B*a0+H != K.zero
assert sp.Rational(18)-sp.Rational(102,19) == sp.Rational(240,19)
assert 39-sp.Rational(240,19) == sp.Rational(501,19)
print('Fz_weight_le_5 =', Fz.as_expr())
print('Fw_weight_le_5 =', Fw.as_expr())
print('S1-S3/S5 and absence of w^2 in Fz: exact weighted identities verified')
print('kstar identities and nonzero ell at either quadratic root: exact identities verified')
print('seed exponents: 240/19, 501/19')
print('EXACT_ALGEBRA_PASS (not a run/replay/certificate)')
