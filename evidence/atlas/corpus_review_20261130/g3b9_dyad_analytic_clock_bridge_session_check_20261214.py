"""ATLAS SESSION G3-B9.11b.35. Exact algebra for the clock bridge.
Local estimates and the construction of the orbit label are in the report.
"""
import json
import sympy as s
checks={}
def test(k,b):
    if not b: raise ArithmeticError(k)
    checks[k]=True
x,y,h,r,a,b,e=s.symbols('x y h r a b e',real=True)
tau=2*s.sqrt(3)/3
I=s.eye(2)
J=s.Matrix([[0,-1],[1,0]])
B=-I/2-tau*J
v=s.Matrix([x,y])
G=(x*x+y*y)*B*v
D=G.jacobian(v)
test("inward",s.expand(v.dot(G)+(x*x+y*y)**2/2)==0)
test("shear",s.expand(s.det(s.Matrix.hstack(v,G))+tau*(x*x+y*y)**2)==0)
test("odd",G.subs({x:-x,y:-y})==-G)
test("derivative_even",D.subs({x:-x,y:-y})==D)
test("order6_rotation",(I/2+s.sqrt(3)*J/2)**6==I)
# Homogeneous quadratic commutation constraint from degree four.
c=s.symbols('c0:6')
P=s.Matrix([c[0]*x*x+c[1]*x*y+c[2]*y*y,c[3]*x*x+c[4]*x*y+c[5]*y*y])
basis=[x**(4-k)*y**k for k in range(5)]
bracket=P.jacobian(v)*G-D*P
coeff=s.Matrix([s.Poly(f,x,y).coeff_monomial(m) for f in bracket for m in basis])
M=coeff.jacobian(c)
test("kernel_shape",M.shape==(10,6))
test("quadratic_injective",M.rank()==6)
idx=M.T.rref()[1]
det=s.simplify(M[list(idx),:].det())
test("nonzero_minor",det!=0)
test("cubic_involution",s.expand(-a*h**3+a*(-h)**3)==-2*a*h**3)
# Moving basis (radial, positive angular), h denotes radius squared.
E=D.subs({x:1,y:0})
moving=E+tau*J
test("moving",moving==s.Matrix([[-s.Rational(3,2),0],[-2*tau,-s.Rational(1,2)]]))
scaled=moving+3*I/2
S=s.Matrix([[1,0],[2*tau,1]])
test("basis",S.det()==1)
test("normalized_linear",S.inv()*scaled*S==s.diag(0,1))
test("normalized_step",(S.inv()*(I+h*scaled)*S).expand()==s.diag(1,1+h))
test("square_radial_ratio",s.expand((1-h/2)**2+(tau*h)**2)==1-h+s.Rational(19,12)*h*h)
test("critical_power",(moving+2*I/2).eigenvals()=={-s.Rational(1,2):1,s.Rational(1,2):1})
# Smooth-flow polar equation. a,b stand for smooth bounded remainders.
test("polar_cancellation",s.cancel((-tau+r*b)/(r*(-s.Rational(1,2)+r*a))-2*tau/r-(b-2*tau*a)/(-s.Rational(1,2)+r*a))==0)
test("log_phase_rate",s.simplify(-tau-2*tau*(-s.Rational(1,2)))==0)
theta=s.symbols("theta",real=True)
test("involution_shift",s.trigsimp(s.cos(theta+s.pi)+s.cos(theta))==0)
test("six_step_shift",s.trigsimp(s.cos(theta+2*s.pi)-s.cos(theta))==0)
test("primitive_failure",s.cos(s.pi/3)-s.cos(0)==-s.Rational(1,2))
test("nonzero_cubic_shift",B.det()==s.Rational(19,12))
test("log_period",s.simplify(2*tau*s.pi/tau)==2*s.pi)
test("half_period",s.simplify(2*tau*s.pi/(2*tau))==s.pi)
print(json.dumps(dict(checks=checks,count=len(checks),quadratic_rank=6,
    independent_rows=list(idx),minor=str(det),scaled_matrix=str(scaled),basis=str(S)),indent=2))
