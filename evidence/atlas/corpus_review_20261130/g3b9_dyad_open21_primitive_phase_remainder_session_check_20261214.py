"""ATLAS SESSION G3-B9.11b.30. Python 3 + SymPy, from repository root."""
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

# Baseline reconstruction of the seven bounds from the v0.1.2 proof record.
k=F(16,15)
mc={2:F(7,12),3:F(39,500),4:F(14,125),5:F(11,250),6:F(1,20)}
for n in mc:
    test("M_upper_"+str(n),G[n-1]<=mc[n])
test("negative_M3",sum(F(isqrt((v.a*v.a+3*v.b*v.b)*10**24//1),10**12) for v in h.deg(3).d.values())>F(39,600))
a,b=root(F(73,108)),root(F(19,432))
d1,d2=a+3*b,8*b
e1=2*root(F(3,108**2))+2*root(F(3,1296**2)+F(49,432**2))+4*root(F(3,324**2)+F(25,108**2))+6*root(F(3,1728**2)+F(25,576**2))
lam=root(F(481897,90720**2))
test("lambda_norm",F(43**2+3*5611**2,1270080**2)==F(481897,90720**2))
test("reject_mixed",k*F(3,64)>F(1,40))
# Polynomials indexed by (radial degree, angular frequency), divided by sqrt(3)
# for real phase quantities. Multiplication has no cutoff.
def times(p,b):
    v=defaultdict(Q)
    for (m,i),c in p.items():
        for (n,j),d in b.items(): v[m+n,i+j]+=c*d
    return {k:x for k,x in v.items() if not x.iszero()}
def add(*args):
    v=defaultdict(Q)
    for p in args:
        for i,c in p.items(): v[i]+=c
    return {i:c for i,c in v.items() if not c.iszero()}
def bar(p): return {(n,-k):v.conj() for (n,k),v in p.items()}
def scale(p,c): return {k:v*c for k,v in p.items()}
def power(p,n):
    v={(0,0):Q(1)}
    for _ in range(n): v=times(v,p)
    return v
W={(a+b,a-b):v for (a,b),v in h.d.items()}
rho=times(W,bar(W))
# Re((c-i*d/sqrt(3))*W^j) for c*sqrt(3) cosine + d sine, divided by sqrt(3).
def harmonic(j,c,d):
    v=scale(power(W,j),Q(c/2,-d/6))
    return add(v,bar(v))
iso=F(-4,27)
lc,ls=F(-5611,1270080),F(43,1270080)
mu=ns["J"].get((2,1))
a32=ns["J"].get((3,2))
a05=ns["J"].get((0,5))
factor=Q(1,F(-4,3))
test("isotropic_log",(factor*(a32-mu*mu*Q(F(1,2)))).b==iso)
v6=factor*a05
test("lambda_cos",lc+4*ls==v6.b)
test("lambda_sin",ls-12*lc==-v6.a)
test("lambda_wrong_sign",ls+12*lc!=-v6.a)
H={(2,0):Q(iso),(2,6):Q(lc/2,-ls/6),(2,-6):Q(lc/2,ls/6)}
L={(n,i):v for n,row in M.items() for i,v in row.items()}
# Q_W^2 times Delta1(W), and Q_W^2 times [Q_W H(angle W)+P_W2(W)].
first=add(times(power(rho,2),harmonic(1,F(17,36),-F(1,12))),
          times(rho,harmonic(3,-F(7,72),F(1,8))))
second=add(scale(power(rho,3),Q(iso-F(5,27))),
           times(power(rho,2),harmonic(2,F(47,1296),-F(19,432))),
           times(rho,harmonic(4,-F(11,324),F(1,54))),
           harmonic(6,lc-F(1,1728),ls-F(5,576)))
num=add(times(power(rho,2),add(H,scale(L,Q(-1)))),first,scale(second,Q(-1)))
test("signed_order",min(n for n,i in num)==7)
test("full_degree",max(n for n,i in num)<=36)
test("real_numerator",bar(num)==num)
test("reject_sign",min(n for n,i in add(num,scale(first,Q(-2))))==5)
def part(p,n):
    return {i:v for i,v in p.items() if i[0]==n}
d1poly=part(L,1)
dh=part(add(first,scale(times(power(rho,2),d1poly),Q(-1))),6)
test("transport_nonzero",bool(dh))
test("drop_Dh_rejected",min(n for n,i in add(num,dh))==6)
test("reject_missing_lambda",min(n for n,i in add(num,harmonic(6,lc,ls)))==6)
rows=[]
for d,c2,K2,kp,ks,inv in [(20,517,1323,3951,35324,934),(40,163,1282,3884,8830,927)]:
    r=F(1,d); w=r/k; label=str(r)
    gmax=ev(G,r); m=ev(mc,r)/r**2
    cinv=(F(7,6)*r*ev(mc,r)+ev(mc,r)-mc[2]*r**2)/w**3
    test(label+" domain",w<=F(9,100) and k*w==r and gmax<F(1,16) and ev(mc,F(1,10))<F(1,160))
    test(label+" inverse",ceil(cinv,1000)==F(inv,1000))
    ratio=ev(U,r)*r**2/w**3
    parts=[F(K2,1000)*k**3,d2*F(15,28)*k**4*m*m,d1*cinv,e1*k**3*m,
           root(F(16,243))*ratio,lam*ratio,6*lam*gmax/((1-gmax)*w)]
    K=F(kp,1000)
    test(label+" primary",ceil(sum(parts),1000)==K)
    primary=c2*k**4
    test(label+" R9",primary==F(33882112 if d==20 else 10682368,50625))
    test(label+" single",ceil(K+primary*w,1000)==F(ks,1000))
    test(label+" reject_lower",F(ks-1,1000)<K+primary*w)
    # |W| >= (1-gmax) s, s=|z|. Numerator after clearing |W|^4 starts at s^7.
    a=1-gmax
    t1=root(3)*sum(mag(v)*r**(n-7) for (n,i),v in num.items())/a**7
    t2=tail(r)/(a*r)**3
    test(label+" stricter_factor",a>F(15,16))
    newK=ceil(t1+t2,10**6)
    newR=ceil(c2/a**4,10**6)
    single=ceil(newK+newR*w,10**6)
    test(label+" improvement",newK<K and newR<primary and single<F(ks,1000))
    rows.append(dict(r=str(r),w=str(w),baseline_parts_up=list(map(show,parts)),Kp_up=show(sum(parts)),
                baseline_single_before_rounding=str(K+primary*w),lower_factor_floor=str(1-ceil(gmax)),
                signed_up=show(t1),tail_up=show(t2),Kp=show(newK),R9_factor=show(newR),single=show(single)))
print(json.dumps(dict(count=len(checks),checks=checks,rows=rows,terms=len(num)),indent=2))
