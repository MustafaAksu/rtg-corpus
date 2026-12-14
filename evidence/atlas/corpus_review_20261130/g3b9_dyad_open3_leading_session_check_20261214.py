"""ATLAS SESSION G3-B9.11b.25. Python 3 + SymPy. No floating point gates."""
import json
from fractions import Fraction as F
import sympy as s

checks = {}
def test(name, ok):
    if not ok:
        raise ArithmeticError(name)
    checks[name] = True

X,Y,t = s.symbols('X Y t', real=True)
u,I = s.sqrt(3),s.I
z,q = X+I*Y,X**2+Y**2
b = s.conjugate(z)
h2 = -(1+I*u)*z**2/12-z*b/3+(1-I*u)*b**2/24
mu = -s.Rational(1,2)-I*2*u/3
D = s.expand(2*s.re(b*h2))
A = s.expand(s.im(b*h2))/q
def flow(p,m=mu):
    v = m*q*z
    return s.cancel(p.diff(X)*s.re(v)+p.diff(Y)*s.im(v))
def eq(a,b):
    return s.cancel(a-b)==0

S,L = flow(D),flow(A)
C3,T3 = X**3-3*X*Y**2,3*X**2*Y-Y**3
def modes(n,a,b,c,d):
    return q**((n-3)//2)*(q*(a*X+b*Y)+c*C3+d*T3)
R = s.Rational
test("D3",eq(D,modes(3,-R(5,6),u/6,R(1,12),-u/12)))
test("DTheta1",eq(A,modes(1,-u/12,R(1,4),-u/24,-R(1,24))))
test("SQ5",eq(S,modes(5,R(11,12),-29*u/36,R(3,8),7*u/24)))
test("LTheta",eq(L,modes(3,-u/8,-R(7,24),5*u/48,-R(11,48))))
test("cartesian",eq(48*L,-u*X**3-47*X**2*Y-21*u*X*Y**2-3*Y**3))
def P5(y):
    rho,eta=X+y/u,2*y/u
    return q*(5*eta**3-43*eta**2*rho+4*eta*rho**2-5*rho**3)/24
test("transport",eq(P5(Y),S+2*q*D))
test("reject_missing_cross",not eq(P5(Y),S))
test("reject_wrong_cross",not eq(P5(Y),S-2*q*D))
test("reject_reversed_frame",not eq(P5(-Y),S+2*q*D))
test("reject_reversed_angle",not eq(-L,L))
test("reject_conjugate_mu",not eq(flow(A,s.conjugate(mu)),L))
test("triangle",eq(s.sqrt(3*9+49)/24+s.sqrt(75+121)/48,(7+2*s.sqrt(19))/24))
# Projective coordinate Y = sqrt(3) t X. Absolute value is antipodally invariant.
P = 1+47*t+63*t**2+9*t**3
test("projective",eq(L.subs({X:1,Y:u*t}),-u*P/48))
test("stationary",eq((1+3*t**2)*P.diff(t)-9*t*P,47+117*t-255*t**2-189*t**3))
test("vertical",eq(L.subs({X:0,Y:1}),-R(1,16)))
def G(a):
    return 47+117*a-255*a*a-189*a**3

# Three disjoint sign changes exhaust a cubic. Bound P and (1+3t²)^3
# separately using a Lipschitz bound |P'| <= 407 on [-2,2].
rows = []
for k,(lo,hi) in enumerate([(-2,-1),(-1,0),(0,1)]):
    a,b=F(lo),F(hi)
    test("isolate_"+str(k),G(a)*G(b)<0)
    for _ in range(90):
        m=(a+b)/2
        if G(a)*G(m)<0:
            b=m
        else:
            a=m
    test("bracket_"+str(k),G(a)*G(b)<0 and a*b>0)
    v=abs(1+47*a+63*a*a+9*a**3)
    err=407*(b-a)
    test("positive_"+str(k),v>err)
    low=(v-err)**2/(768*(1+3*max(a*a,b*b))**3)
    high=(v+err)**2/(768*(1+3*min(a*a,b*b))**3)
    if k<2:
        test("minor_"+str(k),high<F(1,5)**2)
    else:
        test("maximum_lower",F("0.64938064537722")**2<low)
        test("maximum_upper",high<F("0.64938064537723")**2)
    rows.append(dict(t=[str(a),str(b)],squared_ratio=[str(low),str(high)]))
test("strict_improvement",(24*F('0.64938064537723')-7)**2 < 76)
print(json.dumps(dict(checks=checks,count=len(checks),intervals=rows,
                      lower="0.64938064537722",upper="0.64938064537723",
                      L=str(L),SQ5=str(S)),indent=2))
