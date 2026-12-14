"""ATLAS SESSION G3-B9.11b.28. Python 3 + SymPy, from repository root."""
from fractions import Fraction as F
from math import factorial,isqrt
from pathlib import Path
from hashlib import sha256
from collections import defaultdict
import sympy as sp
import json

checks={}
def test(k,x):
    if not x: raise ArithmeticError(k)
    checks[k]=True
def pinned(name,digest):
    b=(Path("upload/corpus-originals-20261123")/name).read_bytes()
    test(name,sha256(b).hexdigest()==digest)
    return b
ns={}
exec(pinned("dyad_return_qchi_exact.py","e45286fa100b2b31c4d547e8513e23f926b2bda36d31938577fa9f312ca350f6"),ns)
src=pinned("dyad_open3_p3_remainder_cert.py","b7df79b0f820f8431e6c2af54a03ef8fd93f869fb06470ed037cdca1126d258d")
ns.update(N=6,Fr=F,factorial=factorial)
exec(src.decode().split("N = 6\n",1)[1].split("chk = {}",1)[0],ns)
Q,P=ns["Q"],ns["P"]
h=P(ns["h"].d,12)
test("fixed_chart",len(h.d)==23 and h.deg(1).d=={(1,0):Q(1)} and
     all((a-b-1)%6 for a,b in h.d if a+b>1))
def root(x):
    x=F(x)
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    if a*a==x.numerator and b*b==x.denominator: return F(a,b)
    d=10**24
    return F(isqrt(x.numerator*d*d//x.denominator)+1,d)
def mag(v): return root(v.a**2+3*v.b**2)
def ceil(x,d=10**9): return F(-(-x*d//1),d)
def show(x):
    n=int(ceil(x)*10**9)
    return f"{n//10**9}.{n%10**9:09d}"
g=defaultdict(dict)
for (a,b),v in h.d.items():
    if a+b>1: g[a+b-1][a-b-1]=v
G={n:sum(map(mag,p.values())) for n,p in g.items()}
dq=h*h.conj()-P({(1,1):Q(1)},12)
U={n:sum(map(mag,dq.deg(n+2).d.values())) for n in range(1,11)}
test("g1",G[1]==F(7,12))
def ev(a,r): return sum(v*r**n for n,v in a.items())
def major(a,r):
    x=ev(a,r)
    # linear and quadratic Taylor residuals of log(1+x)
    return ((x-a[1]*r+x*x/(2*(1-x)))/r**2,
            (x-a[1]*r-a[2]*r**2+(x*x-(a[1]*r)**2)/2+x**3/(3*(1-x)))/r**3)
# Coefficients of Log(1+g) via differentiation in radius.
def prod(p,b):
    v=defaultdict(Q)
    for k,c in p.items():
        for l,d in b.items(): v[k+l]+=c*d
    return v
N=8
C={}; M={}; amps={}; witnesses={}
for n in range(1,N+1):
    p=defaultdict(Q,g[n])
    for k in range(1,n):
        for l,v in prod(C[k],g[n-k]).items(): p[l]-=v*Q(F(k,n))
    C[n]=dict(p)
    # Fourier coefficients of Delta_n / sqrt(3), with radius removed
    m={}
    for k in set(p)|{-i for i in p}:
        a,b=p.get(k,Q()),p.get(-k,Q()).conj()
        m[k]=(a-b)*Q(0,F(-1,6))-(a+b)*Q(F(2,3))
    M[n]=m
    test("parity_reality_"+str(n),all((k-n)%2==0 and abs(k)<=3*n and v==m[-k].conj() for k,v in m.items()))
    amps[n]=root(3)*sum(map(mag,m.values()))
test("first",M[1][1]==Q(F(17,72),F(1,72)) and M[1][3]==Q(F(-7,144),F(-1,48)))
test("second",M[2][0]==Q(F(1,108)) and M[2][2]==Q(F(1,2592),F(-7,2592)) and
     M[2][4]==Q(F(-1,648),F(5,648)) and M[2][6]==Q(F(-1,3456),F(5,3456)))
t=sp.symbols('t',real=True)
B=1+3*t*t
for n in (1,2,3):
    D=3*n
    a=1+sp.I*sp.sqrt(3)*t
    poly=sp.Poly(sp.expand(sum(v.sym()*(a if k>=0 else sp.conjugate(a))**abs(k)*B**((D-abs(k))//2)
                               for k,v in M[n].items())),t,domain=sp.QQ)
    p=poly.as_expr()
    upper=F([0,791826576,71175047,131727567][n],10**9)
    H=sp.Poly(sp.Rational(upper)**2*B**D-3*p**2,t,domain=sp.QQ)
    test("infinity_"+str(n),H.degree()==2*D and H.LC()>0)
    test("angular_bound_"+str(n),H.eval(0)>0 and H.count_roots(-sp.oo,sp.oo)==0)
    amps[n]=upper
    witnesses[n]=dict(numerator=str(p),D=D,upper=str(upper))
# Scalar majorant for the omitted radial degrees, after signed cancellation.
def tail(r):
    a={0:F(1)}
    total=F()
    for k in range(1,N+1):
        p=defaultdict(F)
        for i,v in a.items():
            for j,w in G.items(): p[i+j]+=v*w
        a=p
        total+=sum((v*r**i for i,v in a.items() if i>N),F())/k
    x=ev(G,r)
    return root(F(19,3))*(total+x**(N+1)/((N+1)*(1-x)))
A=(root(57)+2*root(219))/36
rows=[]
for d,vals in [(20,(1101,1382,1323)),(40,(1066,1341,1282))]:
    r=F(1,d)
    key=str(r)
    test(key+" domains",ev(G,r)<F(1,16) and ev(U,r)<F(1,2))
    k1,k2=[a+2*root(3)*b/3 for a,b in zip(major(G,r),major(U,r))]
    orig=[F(i,1000) for i in vals]
    test(key+" K1",ceil(k1,1000)==orig[1])
    test(key+" K2",ceil(k2,1000)==orig[2])
    test(key+" K0",ceil(A+orig[1]*r,1000)==orig[0])
    test(key+" A1_rounding",(A-F(1,10**20))+orig[1]*r>orig[0]-F(1,1000))
    test(key+" reject_floor",all(v>u-F(1,1000) for v,u in zip((k1,k2),orig[1:])))
    reduced=[(sum(amps[n]*r**n for n in range(k,N+1))+tail(r))/r**k for k in (1,2,3)]
    test(key+" rational",all(isinstance(x,F) for x in reduced+[A,k1,k2]))
    test(key+" improvement",all(ceil(x)<y for x,y in zip(reduced,orig)))
    rows.append(dict(radius=key,majorants_up=list(map(show,[A+orig[1]*r,k1,k2])),
                     session_up=list(map(show,reduced)),rational_ceilings=[str(ceil(v)) for v in reduced],
                     tail=str(ceil(tail(r),10**20))))
# Supplemental NUM diagnostic only, evaluated directly from h, Delta1 and Delta2.
import math,cmath
samples={}
for row in rows:
    r=float(F(row["radius"]))
    peaks=[0.,0.,0.]
    a=math.sqrt(3)
    for s0 in [r,r/2,r/4]:
        for i in range(4096):
            w=2*math.pi*i/4096
            z=s0*cmath.exp(1j*w)
            v=sum(complex(float(c.a),a*float(c.b))*z**(p-1)*z.conjugate()**b
                  for (p,b),c in h.d.items() if p+b>1)
            D0=cmath.phase(1+v)-2*a/3*math.log1p(2*v.real+abs(v)**2)
            C,S=math.cos,math.sin
            D1=s0*(17*a/36*C(w)-S(w)/12-7*a/72*C(3*w)+S(3*w)/8)
            D2=s0*s0*(a/108+a/1296*C(2*w)+7/432*S(2*w)-a/324*C(4*w)
                       -5/108*S(4*w)-a/1728*C(6*w)-5/576*S(6*w))
            for k,value in enumerate([D0,D0-D1,D0-D1-D2]):
                peaks[k]=max(peaks[k],abs(value)/s0**(k+1))
    samples[row["radius"]]=peaks
    if not all(x<float(y) for x,y in zip(peaks,row["session_up"])):
        raise ArithmeticError("sample exceeds bound")
print(json.dumps(dict(numeric_samples=samples,checks=checks,count=len(checks),rows=rows,witnesses=witnesses,
                      degree_bounds={k:str(v) for k,v in amps.items()}),indent=2))
