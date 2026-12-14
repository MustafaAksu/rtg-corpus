"""Atlas OPEN 14 SESSION. Canonical crossing convention only. Python-flint 0.9.0."""
from flint import arb,ctx
from fractions import Fraction as F
import json,sys
ctx.prec=int(sys.argv[1]) if len(sys.argv)>1 else 128
if not __debug__:
    raise RuntimeError("Assertions required")
unit=arb(0,1)
def val(x):
    return arb(x.numerator)/x.denominator

def orbit(q):
    r,e,u,v=arb(0),q,arb(0),arb(1)
    states=[(r,e,u,v)]
    for _ in range(12):
        s,c=e.sin_cos()
        t=r.exp()
        r,e,u,v=r-s,e+t-1-s,u-c*v,t*u+(1-c)*v
        states.append((r,e,u,v))
    return states

def micro():
    # R=rho/q, E=eta/q, u=dR/dq, v=dE/dq.
    q=(1+unit)/2000
    R,E,u,v=arb(0),arb(1),arb(0),arb(0)
    for k in range(1,11):
        x,y=q*R,q*E
        assert abs(y)<1
        # Integral forms for expm1(qR)/q and sin(qE)/q.
        a=(x*(1+unit)/2).exp()
        b=1+(unit-1)*y**2/12
        B,S=R*a,E*b
        dB=x.exp()*u+R**2*a/2
        dS=y.cos()*v-q*E**3*b/3
        R,E,u,v=R-S,E*(1-b)+B,u-dS,(1-y.cos())*v+dB+q*E**3*b/3
        if k in (1,2,7,8): assert R<0,(k,R)
        if k in (3,9): assert u<0 and E<0 and q*E > -arb.pi(),(k,u,E)
        if k in (4,10):
            assert R>0 and v<0,(k,R,v)
            assert 2*(R**2-R*E+E**2)+q*((2*R-E)*u+(2*E-R)*v)>0
        if k in (3,4,9,10):
            assert 2*(R**2-R*E+E**2)+q*((2*R-E)*u+(2*E-R)*v)>0
            assert R*v-E*u<0,(k,R*v-E*u)
        if k==5:assert R>0
micro()

def box(l,h):
    mid=val((l+h)/2)
    width=unit*val((h-l)/2)
    ctr=orbit(mid)
    r,e,u,v=arb(0),mid+width,arb(0),arb(1)
    st=[(r,e,u,v)]
    for j in range(1,13):
        _,c=e.sin_cos()
        u,v=u-c*v,r.exp()*u+(1-c)*v
        r,e=ctr[j][0]+width*u,ctr[j][1]+width*v
        st.append((r,e,u,v))
    return st

def energy(pt):
    r,e,u,v=pt
    return r*r-r*e+e*e

def dq(pt):
    r,e,u,v=pt
    return (2*r-e)*u+(2*e-r)*v

def angular(pt):
    r,e,u,v=pt
    return r*v-e*u

# Rational isolation by signs. Uniqueness comes from the cover.
cuts=[]
roots=[]
for n,left,right in [(10,'0.90049','0.90050'),(4,'1.26021','1.26022'),(11,'1.62806','1.62807')]:
    l,h=F(left),F(right)
    assert orbit(val(l))[n][0]>0 and orbit(val(h))[n][0]<0
    for _ in range(65):
        m=(l+h)/2
        r=orbit(val(m))[n][0]
        if r>0:l=m
        else:
            assert r<0
            h=m
    cuts.append((l,h))
    st=box(l,h)
    assert st[n][2]<0 and energy(st[n])>energy(st[n+1])
    roots.append(dict(n=n,lo=str(l),hi=str(h),q=str(val((l+h)/2)+unit*val((h-l)/2)),
                      slope=str(st[n][2]),at=str(energy(st[n])),right=str(energy(st[n+1]))))

def valid(st,i):
    if not all(st[j][0]<0 for j in (1,2,3,8,9)):return False
    if not (st[5][0]>0 and (st[6][0]>0 or st[7][0]<0)):return False
    for j,n in enumerate((10,4,11)):
        if i==2*j+1:
            if not st[n][2]<0:return False
        elif i<2*j+1:
            if not st[n][0]>0:return False
        elif not st[n][0]<0:return False
    for n in choices[i]:
        if not (-arb.pi()<st[n-1][1]<0 and -arb.pi()<st[n][1]<0):return False
        if not (dq(st[n-1])>0 and dq(st[n])>0 and angular(st[n-1])<0 and angular(st[n])<0):return False
        if n==12 and not st[n][0]>0:return False
    return True

choices=[(4,10),(4,10,11),(4,11),(4,5,11),(5,11),(5,11,12),(5,12)]
edges=[F(1,1000)]+[x for c in cuts for x in c]+[F(2)]
counts=[]
for i,(l,h) in enumerate(zip(edges,edges[1:])):
    pieces=1 if ctx.prec==128 else 5
    ends=[l+(h-l)*j/pieces for j in range(pieces+1)]
    todo=list(reversed(list(zip(ends,ends[1:]))))
    cursor=l
    count=0
    while todo:
        left,right=todo.pop()
        assert left==cursor
        if valid(box(left,right),i):
            cursor=right
            count+=1
        else:
            assert right-left>F(1,10**32),(i,float(left),float(right))
            m=(left+right)/2
            todo.extend([(m,right),(left,m)])
    assert cursor==h
    counts.append(count)
end=energy(orbit(arb(2))[12])
assert end>energy(box(*cuts[0])[10]) and end>energy(box(*cuts[2])[11])
# Candidate pre-crossing ratio suprema by one-sided continuity.
def ratio(pt):
    return pt[0]/pt[1]
limits = [ratio(box(*cuts[1])[3]),ratio(orbit(arb(2))[4]),
          ratio(box(*cuts[0])[9]),ratio(box(*cuts[2])[10]),ratio(orbit(arb(2))[11])]
assert all(0 < z < limits[2] for j,z in enumerate(limits) if j!=2)
assert limits[2] < 1
angle = arb.atan2(-arb(3).sqrt()/2,arb(1)/2-limits[2])*180/arb.pi()
assert -120 < angle < -60
witness=[]
for n,l,h in [(10,"0.90049","0.90050"),(11,"1.62806","1.62807")]:
    l,h=F(l),F(h)
    before,after=energy(orbit(val(l))[n]),energy(orbit(val(h))[n+1])
    assert before>after
    witness.append([str(l),str(h),str(before),str(after)])
print(json.dumps(dict(limits=list(map(str,limits)),angle=str(angle),witness=witness,bits=ctx.prec,roots=roots,counts=counts,maximum=str(end)),indent=2))
