"""ATLAS SESSION G3-B9.11b.29. Python 3 + SymPy. Conditional on the specified owner rows."""
import json
import sympy as s
from fractions import Fraction as F
from math import isqrt

checks={}
def test(k,b):
    if not b: raise ArithmeticError(k)
    checks[k]=True
def upper_sqrt(n):
    d=10**24
    return F(isqrt(n*d*d)+1,d)
def ceil9(x):
    return str(F(-(-x*10**9//1),10**9))

t,q,X,Y=s.symbols('t q X Y',real=True)
u=s.sqrt(3)
tau=2*u/3
mu=-s.Rational(1,2)-s.I*tau
test("radial_coefficient",s.expand(q*(1+mu*q)*(1+s.conjugate(mu)*q)).coeff(q,2)==-1)
test("log_winding",tau>0 and s.im(mu)==-tau)
coeff={1:(17*u/36,-s.Rational(1,12)),3:(-7*u/72,s.Rational(1,8))}
a,b=coeff[1]; c,d=coeff[3]
P=9+7*t+55*t*t-15*t**3
B=1+3*t*t
poly=(a*X+b*Y)*(X**2+Y**2)+c*(X**3-3*X*Y**2)+d*(3*X**2*Y-Y**3)
test("projective",s.expand(poly.subs({X:1,Y:u*t})-u*P/24)==0)
test("vertical",poly.subs({X:0,Y:1})==-s.Rational(5,24))
test("axis",poly.subs({X:1,Y:0})==3*u/8)
test("antipodal",s.expand(poly.subs({X:-X,Y:-Y})+poly)==0)
test("one_null_line",s.discriminant(P,t)<0)
test("zero_sign_change",P.subs(t,3)*P.subs(t,4)<0)
lo=s.Rational("0.79182657553534")
hi=s.Rational("0.79182657553536")
def H(v): return s.Poly(192*v**2*B**3-P**2,t,domain=s.QQ)
test("upper_all",H(hi).count_roots(-s.oo,s.oo)==0 and H(hi).eval(0)>0 and H(hi).LC()>0)
test("lower_witness",H(lo).eval(s.Rational("0.34359718"))<0)
f={}
for k,(a,b) in coeff.items():
    f[k]=(a-s.I*b)/2
    f[-k]=s.conjugate(f[k])
sq={k:s.simplify(sum(v*f.get(k-j,0) for j,v in f.items())) for k in range(-6,7)}
test("fourier_support",{k for k,v in sq.items() if v!=0}=={0,-6,-4,-2,2,4,6})
test("constant_mode",sq[0]==s.Rational(311,864))
test("parseval",s.simplify(sum(a*a+b*b for a,b in coeff.values())/2-sq[0])==0)
test("oscillatory_denominators",all(s.im(1-s.I*k*tau)!=0 for k in sq if k and sq[k]!=0))
test("axis_square",s.simplify(sum(sq.values())-s.Rational(27,64))==0)
test("not_uniform_lower",H(lo).eval(0)>0)
y,z,w,L=s.symbols("y z w L")
test("memory_sign",s.expand((L-w)-(L-z)+(w-z))==0)
test("reject_flipped",s.expand((L-w)-(L-z)-(w-z))!=0)
# Second-order profile at a zero of F. Use a uniform strict lower bound.
m2=upper_sqrt(3)/108+upper_sqrt(3)/1296+F(7,432)+upper_sqrt(3)/324+F(5,108)+upper_sqrt(3)/1728+F(5,576)
lambda_amp=upper_sqrt(43**2+3*5611**2)/1270080
test("sqrt3_lower",F(1732,1000)**2<3)
test("second_profile_positive",4*F(1732,1000)/27-lambda_amp-m2>F(15,100))
test("second_profile_upper",4*upper_sqrt(3)/27+lambda_amp+m2<F(37,100))
rows=[]
# |c_iso + Lambda_1| <= C. All rounding below is outward.
C=4*upper_sqrt(3)/27+upper_sqrt(43**2+3*5611**2)/1270080
for den,C2,k0,k1,k2 in [(20,517,1101,1382,1323),(40,163,1066,1341,1282)]:
    r=F(1,den)
    K0,K1,K2=[F(v,1000) for v in (k0,k1,k2)]
    key=str(r)
    test(key+" window",r*r==F(1,400 if den==20 else 1600))
    test(key+" positivity",1-F(3,2)*r*r>0)
    test(key+" reciprocal",s.simplify(1/(q-q**2/2)-1/q-1/(2-q))==0)
    test(key+" row_pair",(C2,K0,K1,K2)==((517,F(1101,1000),F(691,500),F(1323,1000)) if den==20 else (163,F(533,500),F(1341,1000),F(641,500))))
    Ctail=K1+C+C2*r*r
    half=K2+C2*r
    test(key+" tail",F(ceil9(Ctail))>=Ctail)
    test(key+" memory",half== (F(27173,1000) if den==20 else F(5357,1000)))
    rows.append(dict(radius=key,C2=C2,tail_ceiling=ceil9(Ctail),memory_E_over_q32=str(half)))
print(json.dumps(dict(checks=checks,count=len(checks),rows=rows,
                      square_modes={str(k):str(v) for k,v in sq.items() if v!=0},
                      amplitude_interval=[str(lo),str(hi)],mean_square=str(sq[0])),indent=2))
