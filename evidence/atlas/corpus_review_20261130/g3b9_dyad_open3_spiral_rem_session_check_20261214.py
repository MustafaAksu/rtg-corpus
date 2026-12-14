"""ATLAS SESSION G3-B9.11b.26. Run from repo root with Python 3."""
import hashlib, json
from pathlib import Path
from fractions import Fraction as F
from math import isqrt

root = Path("upload/corpus-originals-20261123")
def source(name,digest):
    data=(root/name).read_bytes()
    if hashlib.sha256(data).hexdigest()!=digest:
        raise ValueError(name)
    return data

engine=source("dyad_return_qchi_exact.py","e45286fa100b2b31c4d547e8513e23f926b2bda36d31938577fa9f312ca350f6")
gate=source("dyad_open3_p3_remainder_cert.py","b7df79b0f820f8431e6c2af54a03ef8fd93f869fb06470ed037cdca1126d258d")
cert=json.loads(source("p3_certificate.json","bd533725b8c562fae708becdfa6b58ab3601ac5698b1ab00da6afd6493ddfcde"))
ns={}
exec(compile(engine,"kernel","exec"),ns)
P,Q=ns["P"],ns["Q"]
# Only the pinned reconstruction through the jet. No file writes.
src=gate.decode().split("N = 6\n",1)[1].split("chk = {}",1)[0]
from math import factorial
ns.update(N=6,Fr=F,factorial=factorial)
exec(src,ns)
N=60
h,J,z=[P(ns[k].d,N) for k in ("h","J","z")]
Z=z.conj()
checks={}
def test(k,b):
    if not b: raise ArithmeticError(k)
    checks[k]=True
def mag(v):
    x=v.a*v.a+3*v.b*v.b
    n,b=isqrt(x.numerator),isqrt(x.denominator)
    if n*n==x.numerator and b*b==x.denominator: return F(n,b)
    d=10**18
    a=isqrt(x.numerator*d*d//x.denominator)
    return F(a+(a*a*x.denominator<x.numerator*d*d),d)
def bound(p,r,shift=0):
    return sum(mag(v)*r**(a+b-shift) for (a,b),v in p.d.items())
def degree(p):
    return min(map(sum,p.d))
def ceil(x,d=1000000):
    return str(F(-(-x*d//1),d))

test("chart",len(h.d)==23 and max(map(sum,h.d))==6 and h.deg(1).d==z.d)
test("jet",set(J.d)=={(1,0),(2,1),(3,2),(0,5)} and J.deg(1).d==z.d)
test("mu",J.get((2,1))==Q(F(-1,2),F(-2,3)))
for k,m in enumerate([F(7,12),F(39,500),F(14,125),F(11,250),F(1,20)],2):
    test("strict_M_"+str(k),bound(h.deg(k),F(1))<=m)
powers=[J.pw(i) for i in range(7)]
hj=P({},N)
for (a,b),v in h.d.items():
    hj=hj+(powers[a]*powers[b].conj()).scale(v)
test("composition_degree",max(map(sum,hj.d))<=30)
dq=h*h.conj()-z*Z
dr=hj*hj.conj()-J*J.conj()-dq
# Owner's P2 basis: r^5 times first and third harmonics.
q=z*Z
def harmonic(k,c,d):
    v=z.pw(k).scale(Q(c,d))
    return (v+v.conj()).scale(Q(F(1,2)))
# d multiplies i sqrt(3), so the sine coefficient is -sqrt(3)*d.
sq=q*q*harmonic(1,F(11,12),F(29,36))+q*harmonic(3,F(3,8),F(-7,24))
test("radial_leading",degree(dr)==5 and dr.deg(5).d==sq.d)
rad=dr-sq
test("radial_tail",degree(rad)==6)
# i L is in Q(i sqrt(3))[z,zbar] via the real Cartesian cubic.
X=(z+Z).scale(Q(F(1,2)))
iY=(z-Z).scale(Q(F(1,2)))
iL=(X.pw(3).scale(Q(0,-1))+(X*X*iY).scale(Q(-47))+
    (X*iY*iY).scale(Q(0,21))+iY.pw(3).scale(Q(3))).scale(Q(F(1,48)))
den=J*h
num=hj*z-den
v=num*den.conj()
ang=(v-v.conj()).scale(Q(F(1,2)))-iL*den*den.conj()
test("relative_increment",degree(num)==5)
test("angular_cancellation",degree(ang)==8)
test("imaginary",not (iL+iL.conj()).d)
test("wrong_sign_rejected",degree(ang+(iL*den*den.conj()).scale(Q(2)))==7)
rows=[]
for d,c7,kt,kq,pt,pq in [(20,100,984,2353,1274,3466),(40,30,909,2064,1177,3041)]:
    r=F(1,d)
    key=str(r)
    row=cert['rows'][key]
    test(key+" owner",row['C7']==c7 and F(row['K_Theta_stated'])==F(kt,1000) and F(row['K_Q_stated'])==F(kq,1000))
    test(key+" primitive",F(kt,1000)*F(256,225)**2<=F(pt,1000) and F(kq,1000)*F(256,225)**3<=F(pq,1000))
    beta=bound(J-z,r,1)+c7*r**6
    m=1+beta
    t=m*r
    G=bound(h-z,t,1)
    Gp=sum(mag(v)*(abs(a-1)+b)*t**(a+b-2) for (a,b),v in (h-z).d.items())
    g0=bound(h-z,r,1)
    g1=sum(mag(v)*(abs(a-1)+b)*r**(a+b-2) for (a,b),v in (h-z).d.items())
    test(key+" static_offset",bound(h-z-h.deg(2),r,3)+g0**2/(2*(1-g0)*r**2)<=F(row["c1"]))
    test(key+" static_gradient",g1/(1-g0)<=F(row["c2"]))
    test(key+" static_curvature",8*mag(h.get((0,2)))==F(2,3))
    test(key+" segment",beta<F(1,2) and t<=F(1,10) and G<F(1,16))
    low=(1-bound(J-z,r,1))*(1-bound(h-z,r,1))
    u=bound(num,r,5)/low
    test(key+" log",low>0 and u*r**3<F(1,2))
    theta=bound(ang,r,8)/low**2+u**2*r**2/(2*(1-u*r**3))+Gp*c7*r**3/(1-G)
    radial=bound(rad,r,6)+sum(mag(v)*(a+b)*t**(a+b-1) for (a,b),v in dq.d.items())*c7*r
    test(key+" improve",theta<F(kt,1000) and radial<F(kq,1000))
    test(key+" stated_pair",theta<=F(304714 if d==20 else 257745,10**6) and radial<=F(1390997 if d==20 else 1255676,10**6))
    rows.append(dict(radius=key,C7=c7,theta_upper=ceil(theta),radial_upper=ceil(radial),
                     theta_millionths=int(F(ceil(theta))*10**6),radial_millionths=int(F(ceil(radial))*10**6)))
print(json.dumps(dict(checks=checks,count=len(checks),rows=rows),indent=2))
