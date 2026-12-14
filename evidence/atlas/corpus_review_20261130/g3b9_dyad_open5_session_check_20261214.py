"""SESSION OPEN 5 radial projection. Run with Python 3, SymPy, NumPy and python-flint."""
import json
import math
import sympy as sp
import numpy as np
from flint import acb, arb, ctx

checks = []
def check(label, condition):
    if not condition:
        raise ArithmeticError(label)
    checks.append(label)

I, r = sp.I, sp.sqrt(3)
tau = 2*r/3
def G(k):
    return sp.simplify(sp.expand_complex(1/(1-I*k*tau)))
g=G(1)
den=sp.simplify(1-g*G(-1))
A=(6-8*I*r)/19
B=(51-8*I*r)/133
c=(-5-I*r)/6
d=(1+I*r)/12
check('alias',sp.simplify(g-(3+2*I*r)/7)==0)
check('determinant',den==sp.Rational(4,7))
check('direct normal equation',sp.simplify(A+g*sp.conjugate(B)-G(-1))==0)
check('conjugate normal equation',sp.simplify(B+g*sp.conjugate(A)-G(2))==0)
check('radial amplitudes',abs(c)==sp.sqrt(7)/3 and abs(d)==sp.Rational(1,6))
check('lower',sp.simplify((abs(A)-abs(B))*abs(d)-sp.sqrt(57)/114)==0)
check('upper',sp.simplify((abs(A)+abs(B))*abs(d)-sp.sqrt(57)/38)==0)
check('no zero',abs(c)>(abs(A)+abs(B))*abs(d))
check('wrong orientation rejected',sp.simplify(A+G(-1)*sp.conjugate(B)-G(-1))!=0)
ctx.prec=128
R=arb(3).sqrt()
T=2*R/3
U=arb.pi()/T
for k in [-2,-1,1,2]:
    lam=acb(-2,2*k*T)
    kernel=2*(lam*U).sinh()/(lam*(2*U).sinh())
    check('kernel '+str(k),abs(kernel-1/acb(1,-k*T))<arb(10)**(-32))
witness=[]
for j,lo,hi in [(0,159,160),(1,-135,-134)]:
    z=acb(0,j*arb.pi()/6).exp()
    a=acb(-5,-R)*z/6
    b=acb(1,R)*z**3/12
    e=acb(6,-8*R)/19*b+acb(51,-8*R)/133*b.conjugate()
    angle=(1+e/a).arg()
    check('phase '+str(j),arb(lo)/1000<angle<arb(hi)/1000)
    witness.append(str(angle))

# A complementary floating-point check on the primitive orbit. The exact
# arithmetic above and the asymptotic argument do not use these numbers.
t=2/math.sqrt(3)
u=math.pi/t
windows=[256,1024,4096]
last=math.floor(windows[-1]*math.exp(2*u))
x,y=0.04,0.0
Q=np.empty(last+1)
Q[0]=x*x
for m in range(1,last+1):
    for _ in range(6):
        sy=math.sin(y)
        x,y=x-sy,y+math.expm1(x)-sy
    Q[m]=x*x-x*y+y*y
num=[]
for M in windows:
    n=math.floor(M*math.exp(2*u))
    ms=np.arange(M,n+1,dtype=float)
    angle=t*(np.log(ms/M)-u)
    design=np.column_stack([np.cos(angle),np.sin(angle),np.cos(3*angle),np.sin(3*angle)])
    yobs=ms**1.5*(Q[M:n+1]-1/(ms+625))
    def fit(cols, exponent):
        weight=(ms/M)**exponent
        v=np.linalg.lstsq(design[:,:cols]*weight[:,None],yobs*weight,rcond=None)[0]
        return [complex(a,b) for a,b in zip(v[::2],v[1::2])]
    single,=fit(2,-1.5)
    joint,third=fit(4,-1.5)
    log_single,=fit(2,-0.5)
    log_joint,_=fit(4,-0.5)
    predicted=complex(A)*third+complex(B)*third.conjugate()
    # Pure leading profile, beta=0. Test the finite sampling error separately.
    yobs=design@np.array([complex(c).real,complex(c).imag,complex(d).real,complex(d).imag])
    synth=fit(2,-1.5)[0]
    target=complex(c)+complex(A)*complex(d)+complex(B)*complex(d).conjugate()
    num.append(dict(start=M,end=n,profile_sampling_error=abs(synth-target),
                    profile_log_error=abs(fit(2,-0.5)[0]-complex(c)),ordinary_gap=abs(single-joint),
                    log_gap=abs(log_single-log_joint),transfer_error=abs(single-joint-predicted)))
print(json.dumps(dict(checks=checks,phase_rad=witness,illustrations=num),indent=2))
