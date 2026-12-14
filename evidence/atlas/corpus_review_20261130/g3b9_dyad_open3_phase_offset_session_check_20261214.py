"""ATLAS SESSION, G3-B9.11b.27. Run at repository root with Python + SymPy."""
from pathlib import Path
from fractions import Fraction
from hashlib import sha256
from math import factorial
import json
import sympy as s
checks={}
def test(k,v):
    if not v: raise ArithmeticError(k)
    checks[k]=True
def pinned(name,digest):
    b=(Path("upload/corpus-originals-20261123")/name).read_bytes()
    test(name,sha256(b).hexdigest()==digest)
    return b
ns={}
exec(pinned("dyad_return_qchi_exact.py","e45286fa100b2b31c4d547e8513e23f926b2bda36d31938577fa9f312ca350f6"),ns)
p3=pinned("dyad_open3_p3_remainder_cert.py","b7df79b0f820f8431e6c2af54a03ef8fd93f869fb06470ed037cdca1126d258d")
ns.update(N=6,Fr=Fraction,factorial=factorial)
exec(p3.decode().split("N = 6\n",1)[1].split("chk = {}",1)[0],ns)
h=ns["h"]
test("chart",len(h.d)==23 and all((a-b-1)%6 for a,b in h.d if a+b>1))
X,Y,t=s.symbols("X Y t",real=True)
u,I=s.sqrt(3),s.I
z=X+I*Y
q=X**2+Y**2
tau=2*u/3
def eq(a,b):
    return s.cancel(a-b)==0
def jet(n):
    return s.expand(sum(v.sym()*z**a*s.conjugate(z)**b for (a,b),v in h.deg(n).d.items()))
h2,h3=jet(2),jet(3)
test("h2",eq(h2,-(1+I*u)*z**2/12-z*s.conjugate(z)/3+(1-I*u)*s.conjugate(z)**2/24))
def ratio(p):
    return s.expand(p*s.conjugate(z))
def offset(v):
    return s.cancel(s.im(v)-2*tau*s.re(v))
g1,g2=ratio(h2)/q,ratio(h3)/q
D1=offset(g1)
D2=offset(g2-g1*g1/2)
# Separate real log Q/q route.
U1,U2=2*s.re(g1),2*s.re(g2)+s.re(g1)**2+s.im(g1)**2
test("log_Q_linear",eq(D1,s.im(g1)-tau*U1))
test("log_Q_quadratic",eq(D2,s.im(g2)-s.re(g1)*s.im(g1)-tau*(U2-U1**2/2)))
corr=s.cancel(D1.diff(X)*s.re(h2)+D1.diff(Y)*s.im(h2))
PW=s.cancel(corr-D2)
def mode(n,k,a,b):
    w=s.expand(z**k)
    return (a*s.re(w)+b*s.im(w))*q**((n-k)//2)
R=s.Rational
first=mode(1,1,17*u/36,-R(1,12))+mode(1,3,-7*u/72,R(1,8))
six=mode(2,6,-u/1728,-R(5,576))
second=q*u/108+mode(2,2,u/1296,R(7,432))+mode(2,4,-u/324,-R(5,108))+six
raw=-5*u*q/27+mode(2,2,47*u/1296,-R(19,432))+mode(2,4,-11*u/324,R(1,54))+six
test("Delta1",eq(D1,first))
test("Delta2",eq(D2,second))
test("PW2",eq(PW,raw))
test("axis",eq(D1.subs({X:1,Y:0}),3*u/8))
test("odd",eq(D1.subs({X:-X,Y:-Y}),-D1))
test("even",eq(D2.subs({X:-X,Y:-Y}),D2))
test("isotropic_R9",eq(-4*u/27-5*u/27,-u/3))
test("reject_drop_log_square",not eq(offset(g2),second))
test("reject_drop_transport",not eq(-D2,raw))
test("reject_wrong_sign",not eq(-D2-corr,raw))
test("reject_wrong_log_factor",not eq(s.im(g1)-tau*s.re(g1),first))
B=1+3*t**2
P=9+7*t+55*t**2-15*t**3
G=7+29*t-87*t**2-165*t**3
ray={X:1,Y:u*t}
test("D1_projective",eq(D1.subs(ray),u*P/(24*B)))
test("stationary",eq(B*P.diff(t)-9*t*P,G))
test("vertical",eq(D1.subs({X:0,Y:1}),-R(5,24)))
def isolate(p):
    return [i for i,m in s.intervals(p,eps=R(1,10**24))]
zeros=isolate(P)
critical=isolate(G)
test("zero_count",len(zeros)==1 and s.discriminant(P,t)<0)
test("critical_count",len(critical)==3 and s.discriminant(G,t)>0)
def mul(a,b):
    w=[x*y for x in a for y in b]
    return (min(w),max(w))
def poly(p,i):
    a,b=0,0
    for v in s.Poly(p,t,domain=s.QQ).all_coeffs():
        a,b=mul((a,b),i)
        a,b=a+v,b+v
    return (a,b)
def interval(expr,i):
    n,d=s.fraction(s.cancel(expr))
    a,b=poly(d,i)
    if a*b<=0: raise ValueError("denominator")
    return mul(poly(n,i),(1/b,1/a))
def enclose(i,places=14):
    d=10**places
    return [str(s.floor(i[0]*d)/d),str(s.ceiling(i[1]*d)/d)]
bounds=[interval(P**2/(192*B**3),i) for i in critical]
test("minor_extrema",all(b<R(7,10)**2 for a,b in bounds[:2]))
test("max_interval",R("0.79182657553534")**2<bounds[2][0]<bounds[2][1]<R("0.79182657553536")**2)
a,b=zeros[0]
test("null_slope",R("3.82944417181102")<a<b<R("3.82944417181104"))
# Bounds for Delta2/q on the null line. Separate sqrt(3) with integer comparisons.
e=s.cancel(D2.subs(ray)/(B*u))
lo=R(17320508075688772935,10**19)
hi=lo+R(1,10**19)
test("sqrt3",lo**2<3<hi**2)
d2=mul(interval(e,zeros[0]),(lo,hi))
test("second_nonzero",d2[0]*d2[1]>0)
test("second_interval",R("0.03504375882275")<d2[0]<d2[1]<R("0.03504375882276"))
# Consequence conditional on the separate adopted row B offset bound.
test("row_B_sign",d2[0]-R(641,500)*R(1,40)>R("0.00299375882275"))
test("row_B_upper",d2[1]+R(641,500)*R(1,40)<R("0.06709375882276"))
print(json.dumps(dict(count=len(checks),checks=checks,h3=str(h3),critical_intervals=[enclose(i,20) for i in critical],
 squared_extrema=[enclose(i,18) for i in bounds],zero_t=enclose(zeros[0],20),
 delta2_over_q_at_zero=enclose(d2),delta2_over_q_sqrt3=str(s.factor(e))),indent=2))
