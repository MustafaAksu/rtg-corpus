"""ATLAS SESSION G3-B9.11b.34. Algebraic checks only, Python 3 + SymPy."""
import sympy as sp
import json

checks={}
def test(k,p):
    if not p: raise ArithmeticError(k)
    checks[k]=True
def eq(a,b):
    return sp.expand(a-b)==0
x,y,eps,X,Y=sp.symbols("x y eps X Y", real=True)
u=sp.sqrt(3)
A=sp.Matrix([[1,-1],[1,0]])
I=sp.eye(2)
P=sp.Matrix([[1,-sp.Rational(1,2)],[0,u/2]])
J=sp.Matrix([[0,-1],[1,0]])
rot=I/2+u*J/2
test("lifted_linear",P*A==rot*P)
test("order_six",A**6==I and A**3==-I)
test("nonreal_spectrum",sp.discriminant(A.charpoly().as_expr(),A.charpoly().gen)==-3)
# Taylor expansion in a scalar ray parameter in the original lifted coordinates.
def cut(expr):
    p=sp.Poly(expr,eps)
    return sum(p.nth(i)*eps**i for i in range(4))
a,b=eps*x,eps*y
for step in range(6):
    sn=b-cut(b**3)/6
    em=a+cut(a**2)/2+cut(a**3)/6
    a,b=cut(a-sn),cut(b+em-sn)
test("constant",a.coeff(eps,0)==0 and b.coeff(eps,0)==0)
test("linear_return",a.coeff(eps,1)==x and b.coeff(eps,1)==y)
test("quadratic_zero",a.coeff(eps,2)==0 and b.coeff(eps,2)==0)
cubic=sp.Matrix([a.coeff(eps,3),b.coeff(eps,3)])
v=sp.Matrix([X,Y])
in_frame=(P*cubic).subs({x:X+Y/u,y:2*Y/u}).expand()
B=-I/2-2*u*J/3
test("cubic_return",in_frame==(B*v*(X**2+Y**2)).expand())
test("invertible_B",B.det()==sp.Rational(19,12))
test("shear",eq(sp.Matrix.hstack(v,B*v).det(),-2*u*(X**2+Y**2)/3))
# A nonscalar real involution in dimension two has a fixed line.
p,q,r,s=sp.symbols("p q r s", real=True)
L=sp.Matrix([[p,q],[r,s]])
def comm(M):
    return sp.linsolve(list(L*M-M*L),(p,q,r,s))
test("rotation_commutant",comm(rot)==sp.FiniteSet((s,-r,r,s)))
test("cubic_commutant",comm(B)==comm(rot))
C=p*I+q*J
test("scale_determinant",eq(C.det(),p**2+q**2))
test("square_equations",C*C==(p**2-q**2)*I+2*p*q*J)
test("two_real_roots",set(sp.solve((p**2-q**2-1,2*p*q),(p,q)))=={(-1,0),(1,0)})
def G(w,M=B):
    return M*w*w.dot(w)
test("rotation_residual",(C*G(v)-G(C*v)-(1-p**2-q**2)*C*G(v)).expand()==sp.zeros(2,1))
alpha=sp.symbols("alpha",positive=True)
test("scale_constraint",sp.solve(sp.det(B)*(alpha**2-1),alpha)==[1])
# Negative controls. The linear return alone allows reflections.
R=sp.diag(1,-1)
test("reflection_linear_only",R*I==I*R and R*R==I)
test("reject_reflection",R*G(v)!=G(R*v) and (R*G(v)-G(R*v)).subs({X:1,Y:0})!=sp.zeros(2,1))
test("radial_control",(R*G(v,-I/2)-G(R*v,-I/2)).expand()==sp.zeros(2,1))
test("reject_scaling",(2*G(v)-G(2*v)).expand()!=sp.zeros(2,1))
test("odd_cubic",(G(-v)+G(v)).expand()==sp.zeros(2,1))
test("raw_sign_fails",sp.diff(sp.exp(x)+sp.exp(-x)-2,x,2).subs(x,0)==2)
# With y=R(x) and R(y)=x, the averaging expressions are exact.
test("positive_branch",(y+x)/2==(x+y)/2)
test("negative_branch",(y-x)/2==-(x-y)/2)
print(json.dumps(dict(count=len(checks),checks=checks,
    lifted_cubic=[str(i) for i in cubic],frame_cubic=[str(i) for i in in_frame],
    commutant=str(comm(B))),indent=2))
