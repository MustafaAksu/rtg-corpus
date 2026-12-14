import sympy as S
from sympy.polys.domains import QQ
from sympy.polys.rings import ring
L,I,t=S.symbols('L I t')
K=2-L-1/L; g=S.cancel((L-1)/K); gb=S.cancel((1/L-1)/K)
a=S.cancel(-gb/(g-gb)); b=S.cancel(g/(g-gb))
u=S.cancel(g*K*b*b/(2*L)); v=S.cancel(g*K*a*b/L); w=S.cancel(L*gb*K*b*b/2)
assert S.cancel(a-1/(L+1))==0 and S.cancel(b-L/(L+1))==0
assert S.cancel(u-L*(L-1)/(2*(L+1)**2))==0
assert S.cancel(v-(L-1)/(L+1)**2)==0 and S.cancel(w+L*u)==0
s1=(1+I)*L/(L-1); s3=(1-I)*L**3/(L**3-1)
q=S.cancel(2*u*w*s3*L/(L-1)+v*u*s1*L**3/(L**3-1))
expected=L**5*(I*L**2+I-L**2+1)/(2*(L+1)**4*(L**2+L+1))
assert S.cancel(q-expected)==0
assert S.cancel(q.subs({L:1/L,I:-I}, simultaneous=True)+L**(-6)*q)==0
M=(S.cos(t)-S.sin(t))/(4*(1+S.cos(t))**2*(1+2*S.cos(t)))
assert S.simplify(M.subs(t,S.pi/6)-(13-15*S.sqrt(3)/2))==0
assert S.simplify(M.subs(t,S.pi/4))==0
series=S.series(M,t,0,4)
assert S.expand(series.removeO()-(S.Rational(1,48)-t/48+t*t/144-t**3/72))==0
print('symbolic: PASS; M series:',series)
R,x=ring('x',QQ)
def finite(p):
    P=R.from_expr(S.cyclotomic_poly(p,S.Symbol('x')))
    red=lambda a: a%P
    def inv(a):
        u,v,gcd=a.gcdex(P)
        assert gcd==1 and red(a*u)==1
        return red(u)
    z=x; zb=red(x**(p-1)); K=red(2-z-zb)
    g=red((z-1)*inv(K)); gb=red((zb-1)*inv(K)); d=inv(red(g-gb))
    def add(*ps):
        r={}
        for P0 in ps:
            for k,v in P0.items(): r[k]=red(r.get(k,R.zero)+v)
        return {k:v for k,v in r.items() if v}
    def scale(a,c): return {k:w for k,v in a.items() if (w:=red(v*c))}
    def mul(a,b):
        r={}
        for (i,j),u in a.items():
            for (k,l),v in b.items():
                if i+j+k+l<=3:
                    m=(i+k,j+l); r[m]=red(r.get(m,R.zero)+u*v)
        return {k:v for k,v in r.items() if v}
    def powp(a,n):
        r={(0,0):R.one}
        for _ in range(n): r=mul(r,a)
        return r
    def compose(a,b,c): return add(*(scale(mul(powp(b,i),powp(c,j)),v) for (i,j),v in a.items()))
    W={(1,0):R.one}; B={(0,1):R.one}
    rho=scale(add(scale(B,g),scale(W,-gb)),d); eta=scale(add(W,scale(B,-1)),d)
    sn=add(eta,scale(powp(eta,3),-QQ(1,6)))
    ex=add(rho,scale(powp(rho,2),QQ(1,2)),scale(powp(rho,3),QQ(1,6)))
    r1=add(rho,scale(sn,-1)); e1=add(eta,scale(add(ex,scale(sn,-1)),K))
    F=add(r1,scale(e1,g)); G=add(r1,scale(e1,gb))
    assert F.get((1,0))==z and G.get((0,1))==zb and (0,1) not in F and (1,0) not in G
    A,B0=W,B
    for _ in range(p//4): A,B0=compose(F,A,B0),compose(G,A,B0)
    q=red(A.get((0,3),R.zero)*x**(p-p//4)); i=red(x**(p//4))
    expect=red(x**5*(i*x*x+i-x*x+1)*inv(red(2*(x+1)**4*(x*x+x+1))))
    assert q==expect and (q==0)==(p==8)
    if p==12: assert q==red(-13+QQ(15,2)*(x+zb))
    print(p, str(q))
for p in range(8,53,4): finite(p)
print('12/12 full cubic checks PASS')
