"""OPEN 4 SESSION. Python 3 and python-flint 0.9.0. No external data."""
from flint import arb, ctx
from collections import Counter
import json
import sys

alternate = '--alternate' in sys.argv
ctx.prec = 160 if alternate else 96
pi, rt, unit = arb.pi(), arb(3).sqrt(), arb(0,1)
def start(t):
    s,c = t.sin_cos()
    y = 4*s/rt
    return 2*c+y/2,y

def step(x,y):
    s = y.sin()
    return x-s, y+x.exp()-1-s

def q(x,y):
    return x*x-x*y+y*y

def end6(t):
    x,y = start(t)
    for _ in range(6):
        x,y = step(x,y)
    y = y-2*pi
    if not abs(y)<pi:
        raise ArithmeticError('endpoint sheet')
    return q(x,y)

def verify(t,h,k):
    # Recenter the lifted orbit using its interval derivative in initial angle.
    x,y = start(t)
    s,c = (t+unit*h).sin_cos()
    b = 4*c/rt
    a = -2*s+b/2
    for i in range(1,19):
        X,Y = x+unit*h*a,y+unit*h*b
        if not (abs(X)<6 and abs(Y)<20):
            return False
        w = Y.cos()
        a,b = a-w*b,X.exp()*a+(1-w)*b
        x,y = step(x,y)
        X,Y = x+unit*h*a,y+unit*h*b
        sheet = 0 if i<=4 else (1 if i<=7 else k)
        z = Y-2*pi*sheet
        if not abs(z)<pi:
            return False
        if i==6:
            slope = (2*X-z)*a+(2*z-X)*b
            if not ((z<-1 and slope<-25) if k==2 else (z>2 and slope>90)):
                return False
        if i==7:
            # One-step threshold for passing the upper wrap seam on sheet 1.
            threshold=(1+pi-z+z.sin()).log()
            if not ((X>2 and X>threshold) if k==2 else (X<0 and X<threshold)):
                return False
        if i==12 and not ((q(X,z)>arb(3)/2) if k==2 else (q(X,z)<arb(7)/10)):
            return False
        if i==18 and not (0<q(X,z)<1):
            return False
    return True

def arc(lo,hi,k):
    low,high = arb(lo)/1000,arb(hi)/1000
    ql,qr = end6(low),end6(high)
    lower,upper = (qr,ql) if k==2 else (ql,qr)
    if not (lower<arb(443)/100 and upper>arb(457)/100):
        raise ArithmeticError('image coverage')
    leaves=Counter()
    def visit(t,h,d):
        if verify(t,h,k):
            leaves[d]+=1
            return
        if d>=28:
            raise ArithmeticError((t,h,k))
        visit(t-h/2,h/2,d+1)
        visit(t+h/2,h/2,d+1)
    n = 7 if alternate else 1
    for i in range(n):
        visit(low+(high-low)*(2*i+1)/(2*n),(high-low)/(2*n),0)
    if sum(count*2**(28-d) for d,count in leaves.items()) != n*2**28:
        raise ArithmeticError('partition')
    return dict(milliradians=[lo,hi],endpoints=[str(ql),str(qr)],sheet8_to_18=k,
                initial_parts=n,leaves=sum(leaves.values()),depths=dict(sorted(leaves.items())))

if __name__=='__main__':
    arcs=[arc(-2174,-2169,2),arc(-1594,-1592,1)]
    for t,k in [(-2172,2),(-1593,1)]:
        if not verify(arb(t)/1000,arb(0),k) or verify(arb(t)/1000,arb(0),3-k):
            raise ArithmeticError('label control')
    print(json.dumps(dict(bits=ctx.prec,arcs=arcs,label_controls=2),indent=2))
