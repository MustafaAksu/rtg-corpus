"""OPEN 15 SESSION. Rational Cauchy bounds and a separate real interval cover."""
from fractions import Fraction as F
from flint import ctx, fmpq_series as Series, arb, arb_series
import json
import sys

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = int(sys.argv[1]) if len(sys.argv)>1 else 128
N = 40
ctx.cap = N+1
s,R = F(1,20),F(3,20)

def up(v):
    return F(-(-v*10**10//1),10**10)

# Variation of constants. All propagated forcing columns have sup norm one.
D = R
bounds = []
for step in range(10):
    assert D < 1
    D = up(D + D**2/(2*(1-D/3)) + D**3/(6*(1-D/4)))
    bounds.append(str(D))
assert D < F(2,3)

r,e = Series([0]),Series([0,1])
rho,eta,energy = [r],[e],[e*e]
for _ in range(10):
    sn = e.sin()
    r,e = r-sn,e+r.exp()-1-sn
    rho.append(r)
    eta.append(e)
    energy.append(r*r-r*e+e*e)

def coeff(P,k):
    return F(str(P[k]))

def error(P,start,cap,order=0):
    # Bound the order-th derivative of the terms of degree >= start
    # after division by q**(start-order). Orders through three.
    assert P.prec > N and order in (0,1,2,3) and start>=order
    def falling(k):
        return (1,k,k*(k-1),k*(k-1)*(k-2))[order]
    known = sum(abs(coeff(P,k))*falling(k)*s**(k-start) for k in range(start,N+1))
    ratio = s/R*F(N+2,N+2-order)
    assert ratio<1
    tail = cap*falling(N+1)*s**(N+1-start)/R**(N+1)/(1-ratio)
    return up(known+tail)

def positive(P,cap):
    k=next(i for i in range(N+1) if P[i])
    gap=coeff(P,k)-s*error(P,k+1,cap)
    assert gap>0,(k,gap)
    return [k,str(coeff(P,k)),str(gap)]

state,rad = F(2,3),F(4,3)
signs = {}
for n in (1,2,3,4,5,7,8,9,10):
    signs[str(n)] = positive(rho[n] if n in (4,5,10) else -rho[n],state)
for n in (3,4,9,10):
    signs["eta"+str(n)] = positive(-eta[n],state)
gaps = {"0-1":positive(energy[0]-energy[1],2*rad)}
for n in range(2,7):
    gaps["1-"+str(n)]=positive(energy[1]-energy[n],2*rad)
gaps["4-10"]=positive(energy[4]-energy[10],2*rad)

P = energy[10]
assert [coeff(P,k) for k in range(6)] == [0,0,1,F(-3,2),F(1,12),F(65,24)]
remainders=[error(P,6,rad,j) for j in range(4)]
assert remainders[3]<417
assert remainders[0]<F(7,2) and remainders[1]<21 and remainders[2]<106
assert 2-F(9,2)*s-21*s**4>F(177,100)
assert 2-9*s-106*s**4>F(154,100)

def value(x):
    return arb(x.numerator)/x.denominator

def jet(lo,hi):
    # Center and mean-value state, derivatives through order three.
    width=arb(0,1)*value((hi-lo)/2)
    a=arb(0)
    b=value((lo+hi)/2)
    r,e=a,b+width
    u,v=arb(0),arb(1)
    h,j=arb(0),arb(0)
    g,k=arb(0),arb(0)
    rs=[]
    for _ in range(10):
        sn,cs=e.sin_cos()
        t=r.exp()
        a,b=a-b.sin(),b+a.exp()-1-b.sin()
        extra=cs*v**3+3*sn*v*j
        g,k=g+extra-cs*k,t*(g+3*u*h+u**3)+(1-cs)*k+extra
        h,j=h+sn*v*v-cs*j,t*(h+u*u)+(1-cs)*j+sn*v*v
        u,v=u-cs*v,t*u+(1-cs)*v
        r,e=a+width*u,b+width*v
        rs.append(r)
    first=(2*r-e)*u+(2*e-r)*v
    second=2*(u*u-u*v+v*v)+(2*r-e)*h+(2*e-r)*j
    third=3*((2*u-v)*h+(2*v-u)*j)+(2*r-e)*g+(2*e-r)*k
    return rs,first,second,third

def good(l,h):
    rs,first,second,third=jet(l,h)
    signs=[-1,-1,-1,1,1,0,-1,-1,-1,1]
    return all(not sign or sign*x>0 for sign,x in zip(signs,rs)) and third<0

FLOOR=arb(57987582)/10**8
end=F(4,9)
pieces=1 if ctx.prec==128 else 7
cuts=[s+(end-s)*i/pieces for i in range(pieces+1)]
todo=list(reversed(list(zip(cuts,cuts[1:]))))
cursor=s
count=0
while todo:
    l,h=todo.pop()
    assert l==cursor
    if good(l,h):
        count+=1
        cursor=h
    else:
        assert h-l>F(1,10**12)
        m=(l+h)/2
        todo.extend([(m,h),(l,m)])
assert cursor==end
_,d1,d2,_=jet(end,end)
assert d1>FLOOR*value(end) and d2<0
assert -9+2*s+F(325,2)*s**2+remainders[3]*s**3<0
l,h=F(3,10),F(2,5)
assert jet(l,l)[2]>0 and jet(h,h)[2]<0
for _ in range(60):
    m=(l+h)/2
    test=jet(m,m)[2]
    if test>0:l=m
    else:
        assert test<0
        h=m
turn=value((l+h)/2)+arb(0,1)*value((h-l)/2)
peak=jet(l,h)[1]
# Check the derivative propagation against series at six point inputs.
for center in (s,F(1,10),F(1,5),F(3,10),F(2,5),end):
    ar,ae=arb_series([0],4),arb_series([value(center),1],4)
    for _ in range(10):
        sn=ae.sin()
        ar,ae=ar-sn,ae+ar.exp()-1-sn
    qjet=ar*ar-ar*ae+ae*ae
    for i,factor in enumerate((1,2,6),1):
        assert jet(center,center)[i].overlaps(qjet[i]*factor)
assert d1 < arb(57987583)/10**8*value(end)
print(json.dumps(dict(bits=ctx.prec,caps=bounds,signs=signs,gaps=gaps,
                      remainder=list(map(str,remainders)),boxes=count,
                      derivative=str(d1),second=str(d2),turn=str(turn),peak=str(peak)),indent=2))
