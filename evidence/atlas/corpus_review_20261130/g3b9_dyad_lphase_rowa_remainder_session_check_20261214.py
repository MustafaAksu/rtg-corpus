"""ATLAS SESSION G3-B9.11b.32. Python 3 + SymPy. Run from repository root."""
import hashlib,sys,zipfile,tempfile,json
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from math import isqrt,factorial
import sympy as sp

checks={}
def test(k,b):
    if not b: raise ArithmeticError(k)
    checks[k]=True
path=Path("upload/dyad-sources/NUMGEN_v1_20_8_DRAFT_r3_REVIEW.zip")
test("package",hashlib.sha256(path.read_bytes()).hexdigest()=="a7fc9ed63113e7f6f48296b9593b92467b94314d71f5117e106cf9dcdbe1ee84")
with zipfile.ZipFile(path) as src,tempfile.TemporaryDirectory() as d:
    for name,digest in [("qw.py","3a913062c1cdc6d151a2fb5b2f76d5354a367d1fa55df43f1f31d06e1b94cce8"),
                        ("tzw.py","f007d42cde36d2a70115b9db25f47b107c446735fa31c66664f620c3247a5609")]:
        b=src.read("NUMGEN_v1_20_8_DRAFT_r3_REVIEW/replay_inputs_dyad/"+name)
        test(name,hashlib.sha256(b).hexdigest()==digest)
        (Path(d)/name).write_bytes(b)
    sys.path.insert(0,d)
    from qw import K
    from tzw import Tn_zw
    raw,_=Tn_zw(16,6)

def up(x,d=10**30): return F(-(-x*d//1),d)
def root(x):
    d=10**25
    return F(isqrt(x.numerator*d*d//x.denominator)+1,d)
def mag(v): return root(v.norm())
# psi(s)=s+sum_{n>=2} (1 or 2)(a s)^n/n!, a=7/6.
a=F(7,6)
r=F(1,25)
test("frame",a*a>F(4,3))
def psi(s):
    x=a*s
    if not 0<x<1: raise ArithmeticError("tail")
    return up(s+sum((1+i%2)*x**i/factorial(i) for i in range(2,31))+4*x**31/factorial(31))
w=F(47,1000)
eps=(psi(w)-w)/w
test("branch",eps<F("0.04654")<F(1,2))
test("six_steps",36*eps**2<9*(1-eps**2))
# Coefficients through 16 of psi iterated six times.
p=[F(0),F(1)]+[F(0)]*15
top=r
for j in range(6):
    test("tube_"+str(j),top<w)
    top=psi(top)
    power=p[:]
    h=p[:]
    for i in range(2,17):
        power=[sum((power[k]*p[n-k] for k in range(n+1)),F()) for n in range(17)]
        h=[v+(1+i%2)*a**i*y/factorial(i) for v,y in zip(h,power)]
    p=h
tail=(top-sum(v*r**i for i,v in enumerate(p)))/r
test("tail_positive",tail>0)
test("linear",raw[1,0]==K(1) and not any(i+j<=2 and (i,j)!=(1,0) for i,j in raw))
test("cubic",raw[2,1]==K(F(-1,2),F(-2,3)) and sum(i+j==3 for i,j in raw)==1)
# U=F_W/W - 1. Radial degree n, frequency k.
U=defaultdict(dict)
for (i,j),v in raw.items():
    if i+j>1: U[i+j-1][i-j-1]=v
G={n:sum(mag(v) for v in m.values()) for n,m in U.items()}
test("raw_dominance",all(G[n]<p[n+1] for n in G))
u=sum(y*r**i for i,y in G.items())
test("log_disk",u+tail<F(1,2))
C={}; M={}
for n in range(2,16):
    v=defaultdict(K,U[n])
    for i in range(2,n-1):
        for k,x in C[i].items():
            for j,y in U[n-i].items():
                v[k+j]-=x*y*F(i,n)
    C[n]=dict(v)
    # Imaginary log divided by sqrt(3).
    M[n]={k:(v.get(k,K())-v.get(-k,K()).conj())*K(0,F(-1,6)) for k in set(v)|{-k for k in v}}
test("lag_cancel",M[2]=={0:K(F(-2,3))})
test("leading",M[3].get(1)==K(F(-49,144),F(-1,144)) and M[3].get(3)==K(F(23,288),F(19,288)))
test("no_fifth_harmonic",all(abs(k) in (1,3) or v.iszero() for k,v in M[3].items()))
test("wrong_lag",M[2][0]!=K(F(2,3)))
# Scalar log of finite U: keep the degrees above fifteen in powers 1..7.
power={0:F(1)}
high=F()
for i in range(1,8):
    h=defaultdict(F)
    for k,x in power.items():
        for j,y in G.items(): h[k+j]+=x*y
    power=h
    high+=sum((x*r**k for k,x in h.items() if k>=16),F())/i
rest=(tail/(1-u-tail)+high+u**8/(8*(1-u)))/r**3

# Joint bound in radius x=s/r and angle t=tan(theta/2)/sqrt(3).
from math import comb
from functools import reduce
from math import lcm
t=sp.symbols('t',real=True)
L=14
D=sp.Poly((1+3*t*t)**L,t,domain=sp.QQ)
polys=[]
for n in range(3,11):
    test("reality_"+str(n),all(v==M[n][-k].conj() and (abs(k)<=L or v.iszero()) for k,v in M[n].items()))
    expr=0
    for k,v in M[n].items():
        if v.iszero(): continue
        z=1+sp.I*sp.sqrt(3)*t*(1 if k>=0 else -1)
        expr+=(sp.Rational(v.a)+sp.I*sp.sqrt(3)*sp.Rational(v.b))*z**(2*abs(k))*(1+3*t*t)**(L-abs(k))
    polys.append(sp.Poly(sp.expand(expr*r**(n-3)),t,domain=sp.QQ))
# Convert a degree-28 polynomial to Bernstein form on [0,1].
# Positive scaled coefficients certify the cell. Otherwise bisect exactly.
def certify(H):
    n=2*L
    a=[F(H.nth(i)) for i in range(n+1)]
    def walk(b,depth):
        if min(b)>0: return (1,depth)
        if depth>=24: raise ArithmeticError("unresolved angular cell")
        left,right=[b[0]],[b[-1]]
        for k in range(1,n+1):
            b=[x+y for x,y in zip(b,b[1:])]
            left.append(b[0]);right.append(b[-1])
        half=lambda z:[v<<(n-i) for i,v in enumerate(z)]
        m,d=walk(half(left),depth+1)
        j,e=walk(half(right)[::-1],depth+1)
        return (m+j,max(d,e))
    stats=[]
    for sign in [1,-1]:
        c=[x*sign**i for i,x in enumerate(a)]
        for p in (c,c[::-1]):
            b=[sum(p[i]*F(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
            den=reduce(lcm,[v.denominator for v in b])
            stats.append(walk([int(v*den) for v in b],0))
    return stats
cap=F("1.428488569")
stats={}
for j in range(8):
    b=sum((polys[i]*sp.Rational(comb(j,i),comb(7,i)) for i in range(j+1)),sp.Poly(0,t))
    for sign in [1,-1]:
        key="bernstein_"+str(j)+"_"+str(sign)
        stats[key]=certify(D*sp.Rational(cap/root(F(3)))+sign*b)
        test(key,all(n>0 for n,d in stats[key]))
rest+=root(F(3))*sum(mag(v)*r**(n-3) for n in range(11,16) for v in M[n].values())
t0=sp.Rational(167972,10**6)
at=abs(F(b.eval(t0)/D.eval(t0)))
lo=F("1.73205080756887729352")
test("sqrt3_lower",lo*lo<3)
lower=at*lo-rest
upper=cap+rest
test("owner",upper<F(403,250))
test("no_float",all(isinstance(v,F) for v in (upper,lower,tail,rest)))
test("bracket",F("1.42848856")<lower<upper<F("1.42848858"))
print(json.dumps(dict(count=len(checks),checks=checks,cells=stats,eps=str(eps),
    remainder_up=str(up(rest,10**12)),lower_floor=str(-up(-lower,10**9)),upper_ceil=str(up(upper,10**9)),
    diagnostic=[float(lower),float(upper),float(rest)]),indent=2))
