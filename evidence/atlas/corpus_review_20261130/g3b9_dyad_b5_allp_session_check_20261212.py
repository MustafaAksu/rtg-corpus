import sympy as sp
from sympy.polys.fields import field
from sympy import QQ
from math import factorial
from functools import reduce
from collections import defaultdict

def symbolic():
    F,L=field('L',QQ); zero=F.zero; one=F.one
    u=1/(1-L); ub=1/(1-1/L); d=u-ub; K=2-L-1/L
    # Both complex components as analytic series in two formal variables.
    def c(a,b):
        n=a+b
        return (-ub*K*u**a*ub**b + ((ub*K-1)*(-1)**((n-1)//2) if n%2 else zero))/(d*factorial(a)*factorial(b))
    def cb(a,b):
        n=a+b
        return (-u*K*ub**b*u**a + ((u*K-1)*(-1)**((n-1)//2) if n%2 else zero))/(-d*factorial(a)*factorial(b))
    # cb above is conjugated and exchanged coefficient: u^a ub^b unchanged.
    def add(*ps):
        out={}
        for p in ps:
            for k,v in p.items():out[k]=out.get(k,zero)+v
        return {k:v for k,v in out.items() if v}
    def mul(p,r,cut):
        out={}
        for (j,b,m),v in p.items():
            for (k,c,n),w in r.items():
                if j+k<=cut:
                    key=(j+k,b+c,m+n);out[key]=out.get(key,zero)+v*w
        return {k:v for k,v in out.items() if v}
    def scale(p,c):return {k:v*c for k,v in p.items() if v*c}
    def powers(p,cut):
        out=[{(0,0,0):one}]
        for _ in range(cut):out.append(mul(out[-1],p,cut))
        return out
    U={};V={(1,-1,0):one}
    logs={}
    def source(n):
        up,vp=powers(U,n),powers(V,n)
        s,t={},{}
        for a in range(n+1):
            for b in range(n+1-a):
                if a+b<2:continue
                p={k:v for k,v in mul(up[a],vp[b],n).items() if k[0]==n}
                s=add(s,scale(p,c(a,b)));t=add(t,scale(p,cb(a,b)))
        return s,t
    def solve(src,r):
        out={}
        for (j,b,m),v in src.items():
            if m!=0:raise ValueError(('unexpected polynomial source',j,b,m,r))
            if b==r:out=add(out,{(j,r,1):v/L**r})
            else:
                x=v/(L**b-L**r)
                out=add(out,{(j,b,0):x,(j,r,0):-x})
        return out
    for n in range(2,5):
        s,t=source(n);logs[str(n)]={'U':sorted([list(k[1:]) for k in s]),'V':sorted([list(k[1:]) for k in t])}
        U=add(U,solve(s,1));V=add(V,solve(t,-1))
    s,_=source(5)
    S=s[(5,1,0)];C=s[(5,-2,1)]; ratio=(S-C/(1-L**-3))/S
    N=2*L**6+L**5-5*L**4-3*L**3-4*L**2+2*L+1
    factor=lambda x: str(sp.factor(x.as_expr()))
    # report denominator and numerator factorizations of every source / solved coefficient, for domain checks
    all_coeff=list(U.values())+list(V.values())+list(s.values())
    den_factors=sorted(set(str(f) for v in all_coeff for f,e in sp.factor_list(v.denom.as_expr())[1]))
    return {'lower_source_modes':logs,'source05_modes':sorted([list(k[1:]) for k in s]),'S':factor(S),'C':factor(C),'ratio':factor(ratio),'ratio_num':str(ratio.numer.as_expr()),'ratio_den':str(ratio.denom.as_expr()),'ratio_N_check':ratio.numer==N.numer or ratio.numer==-N.numer,'Seff_identity':S-C/(1-L**-3)==-L**8*N/(8*(L-1)**3*(L+1)**3*(L**2+L+1)**3),'S_num':factor(F(S.numer)),'S_den':factor(F(S.denom)),'den_factors':den_factors,'limit':str(sp.limit(ratio.as_expr(),sp.Symbol('L'),1))}

def finite_and_division():
    from sympy.polys.domains import QQ
    from sympy import Poly, cyclotomic_poly, symbols, invert
    L=symbols('L')
    def run(p):
        phi=Poly(cyclotomic_poly(p,L),L,domain=QQ); d=phi.degree()
        zero=Poly(0,L,domain=QQ); one=Poly(1,L,domain=QQ); lam=Poly(L,L,domain=QQ)
        def mul(a,b):return (a*b).rem(phi)
        def power(a,n):
            v=one
            for _ in range(n):v=mul(v,a)
            return v
        lb=power(lam,p-1)
        def bar(a):
            return reduce(lambda s,i:s+power(lb,i)*a.nth(i),range(d),zero).rem(phi)
        u=invert(one-lam,phi);ub=bar(u);D=u-ub;di=invert(D,phi);K=2*one-lam-lb
        def coeff(a,b):
            n=a+b
            v=-mul(mul(ub,K),mul(power(u,a),power(ub,b)))
            if n%2:v+=(mul(ub,K)-one)*(-1)**((n-1)//2)
            return mul(v,di).mul_ground(QQ(1,factorial(a)*factorial(b)))
        raw={(1,0):lam}
        for n in range(2,6):
            for a in range(n+1):
                c=coeff(a,n-a)
                if not c.is_zero:raw[(a,n-a)]=c
        def pm(a,b):
            out={}
            for (i,j),v in a.items():
                for (k,l),w in b.items():
                    if i+j+k+l<=5:
                        key=(i+k,j+l);out[key]=out.get(key,zero)+mul(v,w)
            return {k:v for k,v in out.items() if not v.is_zero}
        def powers(a):
            out=[{(0,0):one}]
            for _ in range(5):out.append(pm(out[-1],a))
            return out
        g={(1,0):one}
        for _ in range(p):
            P=powers(g);Q=powers({(b,a):bar(v) for (a,b),v in g.items()});out={}
            for (a,b),c in raw.items():
                for k,v in pm(P[a],Q[b]).items():out[k]=out.get(k,zero)+mul(c,v)
            g={k:v for k,v in out.items() if not v.is_zero}
        c=g.get((0,5),zero)
        return {'p':p,'coefficients_ascending':[str(c.nth(i)) for i in range(d)],'nonzero':not c.is_zero,'linear_identity':g.get((1,0),zero)==one and g.get((0,1),zero).is_zero}
    # phi(p)<=6 implies each prime divisor q satisfies q-1<=6, and q^(a-1)(q-1)<=6.
    candidates=[]
    for a in range(4):
      for b in range(3):
       for c in range(2):
        for d in range(2):
         p=2**a*3**b*5**c*7**d
         phi=1
         for q,e in [(2,a),(3,b),(5,c),(7,d)]:
          if e:phi*=q**(e-1)*(q-1)
         if phi<=6:candidates.append(p)
    candidates=sorted(candidates)
    N=Poly(2*L**6+L**5-5*L**4-3*L**3-4*L**2+2*L+1,L,domain=QQ)
    D=Poly(L**5-L**4-L**3-2*L**2+1,L,domain=QQ)
    div=[{'p':p,'N_remainder':str(N.rem(Poly(cyclotomic_poly(p,L),L,domain=QQ)).as_expr())} for p in candidates]
    rows=[run(p) for p in range(6,13)]
    return {'candidate_orders':candidates,'N_division':div,'finite':rows,'checks':{'all_candidates':candidates==[1,2,3,4,5,6,7,8,9,10,12,14,18],'N_nondivision':all(x['N_remainder']!='0' for x in div),'D_degree':D.degree()==5,'all_finite_nonzero':all(x['nonzero'] and x['linear_identity'] for x in rows),'p7_value':rows[1]['coefficients_ascending']==['17/2','-1/8','15/2','21/8','23/8','15/2']}}

if __name__=='__main__':
    import json
    r={'symbolic':symbolic(),'finite_and_division':finite_and_division()}
    a=r['symbolic']; b=r['finite_and_division']
    checks={'ratio_N':a['ratio_N_check'],'Seff_identity':a['Seff_identity'],'source_modes':a['source05_modes']==[[-5,0],[-4,0],[-3,0],[-2,0],[-2,1],[-1,0],[0,0],[1,0],[2,0]],'lower_sources_no_polynomial':all(m==0 for n in a['lower_source_modes'].values() for modes in n.values() for _,m in modes),'denominator_factors':a['den_factors']==['L + 1','L - 1','L**2 + 1','L**2 + L + 1','L**4 + L**3 + L**2 + L + 1'],'limit':a['limit']=='3',**b['checks']}
    r['checks']=checks
    print(json.dumps(r,indent=2))
    assert all(checks.values())
