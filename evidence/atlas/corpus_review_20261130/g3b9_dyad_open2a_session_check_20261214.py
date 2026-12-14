"""SESSION proposed OPEN 2A bound. Python 3 + python-flint 0.9.0, no input files."""
from flint import arb,ctx
from collections import Counter
import json,sys
from multiprocessing import Pool
alternate = "--alternate" in sys.argv
ctx.prec=128 if alternate else 80
sectors=23 if alternate else 16
rt=arb(3).sqrt()
pi=arb.pi()
unit=arb(0,1)
def check(r,t,dr,dt,steps):
    # Input radius r + dr*u and angle t + dt*v (|u|,|v|<=1).
    s,c=t.sin_cos()
    y=2*r*s/rt
    x=r*c+y/2
    R=r+unit*dr
    S,C=(t+unit*dt).sin_cos()
    yu=2*S*dr/rt
    yv=2*R*C*dt/rt
    xu=C*dr+yu/2
    xv=-R*S*dt+yv/2
    for i in range(steps):
        dx=xu.abs_upper()+xv.abs_upper()
        dy=yu.abs_upper()+yv.abs_upper()
        if not (dx<1 and dy<1 and abs(x)<6 and abs(y)+dy<pi):
            return False
        b=(y+unit*dy).cos()
        e=(x+unit*dx).exp()
        xu,yu=xu-b*yu,e*xu+(1-b)*yu
        xv,yv=xv-b*yv,e*xv+(1-b)*yv
        sy=y.sin()
        x,y=x-sy,y-sy+x.exp()-1
    X=x+unit*(xu.abs_upper()+xv.abs_upper())
    Y=y+unit*(yu.abs_upper()+yv.abs_upper())
    if not (abs(Y)<pi and (abs(X)>0 or abs(Y)>0)): return False
    # Mean value enclosure of Q_final - r^2 + r^4/4
    m=x*x-x*y+y*y-r*r+r**4/4
    du=(2*X-Y)*xu+(2*Y-X)*yu+(R**3-2*R)*dr
    dv=(2*X-Y)*xv+(2*Y-X)*yv
    return m+abs(du)+abs(dv)<0

def scan(i):
    # Endpoints i/20, (i+1)/20. The cutoff radius 2/5 is shared.
    steps=6 if i<8 else 18
    stats=Counter()
    def visit(r,t,dr,dt,depth):
        if check(r,t,dr,dt,steps):
            stats[depth]+=1
            return
        if depth>=36: raise ArithmeticError((r,t,dr,dt))
        # Floats only choose the bisection axis. Both children are checked.
        if float(dr)>float(r*dt):
            visit(r-dr/2,t,dr/2,dt,depth+1)
            visit(r+dr/2,t,dr/2,dt,depth+1)
        else:
            visit(r,t-dt/2,dr,dt/2,depth+1)
            visit(r,t+dt/2,dr,dt/2,depth+1)
    for k in range(sectors):
        visit(arb(2*i+1)/40,pi*(2*k+1-sectors)/sectors,arb(1)/40,pi/sectors,0)
    if sum(count*2**(36-d) for d,count in stats.items()) != sectors*2**36:
        raise ArithmeticError('coverage')
    return dict(i=i,steps=steps,leaves=sum(stats.values()),depths=dict(sorted(stats.items())))

def witness():
    # Q=3/5 and theta=-pi/2 give x=-1/sqrt(5), y=-2/sqrt(5).
    x=-1/arb(5).sqrt()
    y=2*x
    q=arb(3)/5
    bounds={}
    for i in range(1,19):
        x,y=x-y.sin(),y-y.sin()+x.exp()-1
        if not abs(y)<pi:
            raise ArithmeticError('seam')
        if i in (6,12,18):
            value=x*x-x*y+y*y
            if not (value>q if i<18 else 0<value<q-q*q/4):
                raise ArithmeticError('witness')
            bounds[i]=str(value)
    return bounds

if __name__=='__main__':
    with Pool(6) as pool:
        records=pool.map(scan,range(1,20))
    print(json.dumps(dict(bits=ctx.prec,sectors=sectors,leaves=sum(t['leaves'] for t in records),
                          witness=witness(),shells=records),indent=2))
