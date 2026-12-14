"""SESSION. Exact generator obstruction and separate exponent replay. Python 3 + SymPy."""
import sympy as sp
from fractions import Fraction
from math import ceil

x, y = sp.symbols("x y", real=True)
v = sp.Matrix([x, y])
rot = sp.Matrix([-y, x])
i3 = sp.I*sp.sqrt(3)
q = sp.Rational
lam = (1+i3)/2
mu = -q(1,2)-2*i3/3
n05 = q(43,17280)-227*i3/155520
a05 = -q(49,8640)-307*i3/25920
a32 = -q(97,432)+197*i3/324
z = x+sp.I*y
def vector(expr):
    return sp.Matrix(sp.expand(expr).as_real_imag())
g = vector(mu*z**2*z.conjugate())
p = vector(a32*z**3*z.conjugate()**2 + a05*z.conjugate()**5)
def bracket(u, w):
    return u.jacobian(v)*w - w.jacobian(v)*u
def columns(k):
    return [sp.eye(2)[:,j]*x**(k-r)*y**r for j in (0,1) for r in range(k+1)]
def coeffs(w,k):
    return sp.Matrix([sp.Poly(c,x,y).coeff_monomial(x**(k-r)*y**r) for c in w for r in range(k+1)])
def pure(w):
    # Evaluate complexification at z=0, zbar=1.
    return sp.simplify((w[0]+sp.I*w[1]).subs({x:q(1,2), y:sp.I/2}))
def require(value):
    if not value:
        raise ArithmeticError("check failed")
require(sp.simplify(6*sp.conjugate(lam)*n05-a05)==0 and a05 != 0)
require(sp.simplify(pure(p)-a05)==0)
blocks=[]
for k in (1,2,3):
    block=sp.Matrix.hstack(*(coeffs(bracket(u,g),k+2) for u in columns(k)))
    blocks.append(block)
    print('degree',k,'shape',block.shape,'rank',block.rank())
    require(block.rank()=={1:3,2:6,3:7}[k])
require(coeffs(bracket(rot,g),3)==sp.zeros(8,1))
require(all(pure(bracket(u,g))==0 for u in columns(3)))
forcing=bracket(rot,p)
require(sp.simplify(pure(forcing)-6*sp.I*a05)==0)
require(blocks[2].row_join(coeffs(forcing,5)).rank()==8)
require(coeffs(bracket(rot,vector(a32*z**3*z.conjugate()**2)),5)==sp.zeros(12,1))
print('augmented rank 8, radial-only negative control gives zero obstruction')
count=0
for alpha in [Fraction(n,d) for n in range(1,8) for d in range(1,6)]:
    def A(k):
        return (2*alpha+1)*(k-1)+alpha if k else 0
    def B(k):
        return (7*alpha+1)*(k-1)+2*alpha
    def E(k):
        return (8*alpha+1)*k+2*alpha
    def X(k):
        return max(B(j+1)+(2*alpha+1)*(k-j)+j*alpha for j in range(1,k+1)) if k else B(1)
    for k in range(13):
        for j in range(2,k+1):
            require(2*alpha+A(j)+(7*alpha+1)*(k-j)+2*j*alpha <= B(k))
        require(max(X(i)+A(k-i) for i in range(k+1)) == E(k))
        require(2*E(k)-ceil(2*E(k)+3)<=-3)
        count+=1
print(count,'exponent cases PASS')
