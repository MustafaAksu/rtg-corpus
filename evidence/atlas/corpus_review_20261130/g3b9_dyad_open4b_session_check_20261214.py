"""SESSION OPEN 4b. Python 3 and python-flint 0.9.0. No data files."""
from flint import arb, acb, ctx
import json
import sys

alternate = '--alternate' in sys.argv
ctx.prec = 192 if alternate else 128
rt = arb(3).sqrt()
tau = 2/rt
omega = acb(-1,rt)/2

def profile(s):
    # Complex power via the real logarithm of positive endpoints.
    out = deriv = arb(0)
    for k,c in [(1,acb(-5,-rt)/6),(3,acb(1,rt)/12)]:
        b = acb(arb(3)/2,-k*tau)
        l = (b*(1+s).log()).exp()
        h = (b*(1+2*s).log()).exp()
        avg = (h-l)/(b*s)
        slope = (2*h/(1+2*s)-l/(1+s)-avg)/s
        out += (c*omega**k*(1-avg)).real
        deriv -= (c*omega**k*slope).real
    return out,deriv

def certify_profile():
    n=8192 if alternate else 4096
    for i in range(n):
        s = arb(11)/100 + (2*i+1+arb(0,1))*2/(100*n)
        slope = profile(s)[1]
        if not (slope>arb(1)/5 and slope<arb(1)/2):
            raise ArithmeticError((i,s,slope))
    lo,hi=[profile(arb(t)/10**12)[0] for t in (125763496287,125763496289)]
    if not lo<0<hi:
        raise ArithmeticError('limiting bracket')
    return dict(cells=n,slope_bounds=['1/5','1/2'],endpoint_values=[str(lo),str(hi)])

def block(x,y):
    # Bound T^6 on the input rectangle from its center and derivative.
    X,Y=x.mid(),y.mid()
    dx,dy=x-X,y-Y
    a,b,c,d=arb(1),arb(0),arb(0),arb(1)
    for _ in range(6):
        if not abs(y)<arb.pi():
            raise ArithmeticError('seam')
        sn,cs=y.sin_cos()
        ex=x.exp()
        a,b,c,d=a-cs*c,b-cs*d,ex*a+(1-cs)*c,ex*b+(1-cs)*d
        x,y=x-sn,y+ex-1-sn
        u=Y.sin()
        X,Y=X-u,Y+X.exp()-1-u
    return X+a*dx+b*dy,Y+c*dx+d*dy,a,b,c,d

def estimate(M,s,derivative=False):
    Q=s/M
    x,y=arb(0),Q.sqrt()
    u,v=arb(0),y/(2*s)
    total=arb(0)
    for m in range(1,2*M):
        x,y,a,b,c,d=block(x,y)
        if derivative:
            u,v=a*u+b*v,c*u+d*v
        q=x*x-x*y+y*y
        if not (0<q<Q and abs(y)<arb.pi()):
            raise ArithmeticError((M,m,q))
        if m>=M:
            if derivative:
                total+=M/(s*s)-((2*x-y)*u+(2*y-x)*v)/(q*q)
            else:
                total+=1/q-m-1/Q
    return total/M

def run():
    report=dict(bits=ctx.prec,profile=certify_profile(),windows=[])
    for M,lower in [(128,12901634),(256,12800019),(512,12731392),(1024,12684442),
                    (2048,12652019),(4096,12629476)]:
        lo,hi=[estimate(M,arb(x)/10**8) for x in (lower,lower+1)]
        if not lo<0<hi:
            raise ArithmeticError((M,lo,hi))
        slope=estimate(M,(2*lower+1+arb(0,1))/(2*10**8),True)
        if not slope>0:
            raise ArithmeticError((M,slope))
        report['windows'].append(dict(M=M,local_slope=[str(slope.lower()),str(slope.upper())],s_numerators=[lower,lower+1],denominator=10**8,
                                      endpoint_values=[str(lo),str(hi)]))
    same=[estimate(M,arb(M)/2500) for M in (256,512)]
    if not same[0]<0<same[1]:
        raise ArithmeticError("window reversal")
    report["Q0_1_over_2500_M256_M512"]=list(map(str,same))
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    run()
