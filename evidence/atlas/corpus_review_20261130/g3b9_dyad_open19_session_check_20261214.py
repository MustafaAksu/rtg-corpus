"""Finite algebra for the OPEN 19 SESSION argument. Python 3 + SymPy."""
import sympy as S
if not __debug__:
    raise RuntimeError("Run with assertions enabled")

z, w, c, d, a, b, A, B = S.symbols("z w c d a b A B")
I, sqrt, Q = S.I, S.sqrt, S.Rational
mu = -Q(1, 2) - 2*I*sqrt(3)/3
v = mu*z*z*w
vb = S.conjugate(mu)*w*w*z
lam = (1+I*sqrt(3))/2
n05 = Q(43,17280)-I*sqrt(3)*Q(227,155520)
q = -Q(49,8640)-I*sqrt(3)*Q(307,25920)
assert S.expand(6*S.conjugate(lam)*n05-q) == 0 and q != 0

def coeff(p, i, j):
    return S.expand(p).coeff(z,i).coeff(w,j)

linear = a*z+b*w
assert S.expand(coeff(mu*linear**2*(A*w+B*z),3,0)-mu*a*a*B) == 0
assert S.simplify(S.im(mu)) != 0
for k in (2, 3, 4):
    xs = S.symbols('x0:'+str(2*k+2), real=True)
    y = sum((xs[2*j]+I*xs[2*j+1])*z**j*w**(k-j) for j in range(k+1))
    yb = S.conjugate(y).subs({S.conjugate(z):w,S.conjugate(w):z})
    bracket = S.diff(y,z)*v+S.diff(y,w)*vb-S.diff(v,z)*y-S.diff(v,w)*yb
    rows = []
    for j in range(k+3):
        rows.extend(coeff(bracket,j,k+2-j).as_real_imag())
    M = S.Matrix(rows).jacobian(xs)
    assert M.rank() == 2*k+2-int(k==3)
    if k == 3:
        assert M*S.Matrix([0,0,0,0,S.re(mu),S.im(mu),0,0]) == S.zeros(12,1)
        # Independent cubic displacement in the two components.
        residual = c*q*w**5+S.diff(y,z)*v+S.diff(y,w)*vb
        residual -= q*(d*w)**5+mu*(2*c*z*d*w*y+(c*z)**2*yb)
        assert S.expand(coeff(residual,0,5)-q*(c-d**5)) == 0
    print(k, M.shape, M.rank())

u = S.symbols("u")
J = S.Matrix([[3*S.re(mu),-S.im(mu)],[3*S.im(mu),S.re(mu)]])
symmetric = (J+J.T)/2
assert S.expand(symmetric.charpoly(u).as_expr()-(u+1)**2+Q(19,12)) == 0
assert Q(19,12) < (Q(7,3)-1)**2
assert Q(7,3)/Q(19,20) == Q(140,57) < Q(5,2)
print("PASS: multiplier, lattice slot, kernels, radial separation exponent")
