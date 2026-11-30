#!/usr/bin/env python3
"""Stage 3A SESSION: exact orbit, root and resonant-source finite controls.
Written proofs establish the all-horizon results; this is not owner replay.
"""
from math import gcd, factorial
import sympy as sp
from sympy import QQ


def require(ok, label):
    if not ok:
        raise AssertionError(label)


def F(x, n):
    return ((x << 1) & ((1 << n) - 1)) | (1 ^ (x >> (n - 1)))


def orbit(x, n):
    out = [x]
    y = F(x, n)
    while y != x:
        out.append(y)
        y = F(y, n)
    return out


def beta(x):
    return (x ^ (x >> 1)) & 1


def witness(n, N):
    return sum(((1 << N) - 1) << j for j in range(N, n, 2*N))


def z(K, L, x, n):
    return 1 - (1-L)*sum((L**j for j in range(n) if (x >> j) & 1), K.zero)


def norm(K, L, x, n):
    return z(K,L,x,n)*z(K,L**(2*n-1),x,n)


def arithmetic():
    horizons = lengths = coprime = bad = squarefree = 0
    for p in range(12,257,4):
        n = p//2; h = n & -n; m = n//h
        local_bad = 0
        for k in range(1,m+1):
            if m % k: continue
            d = 2*h*k; r = m//k; N = d//2
            x = witness(n,N); o = orbit(x,n)
            require(len(o)==d, 'all divisor periods attained')
            require(o[N]==x^((1<<n)-1),'complement half orbit')
            require([j for j,y in enumerate(o) if beta(y)]==[1,N+1], 'local recognition pulses')
            lengths += 1
            if gcd(d,r)==1:
                u = pow(d,-1,r) if r>1 else 0
                require((d*u-1)%r==0, 'Bezout finite part')
                coprime += 1
            else:
                local_bad += 1; bad += 1
                a = p-2*r; D = a-1
                require(n-1<D<p-1 and a%r==0, 'high-degree window')
                require(not any((d*j-a//r)%a==0 for j in range(a)), 'root obstruction')
                require((a*N)%p==0, 'phase agreement at pulses')
                phases = [(-a*j)%p for j in range(p) if beta(o[j%d])]
                require(phases==[(-a)%p]*(2*r), 'nonzero pulse sum')
                a0 = 2*r
                require(not any((d*j-2)%a0==0 for j in range(a0)), 'low-degree root obstruction')
                require(all((-a0*j)%p==(-a0)%p for j in range(p) if beta(o[j%d])), 'low-degree phase')
        sf = all(e==1 for e in sp.factorint(m).values())
        require((local_bad==0)==sf, 'squarefree classification')
        squarefree += int(sf); horizons += 1
    print(f'PERIOD_ROOT_PASS {horizons} horizons; {lengths} attained lengths; {coprime} coprime, {bad} obstructable; {squarefree} squarefree horizons',flush=True)


def alpha_checks():
    count=0
    for p in (12,16,20,24,36,48):
        K=QQ.cyclotomic_field(p); L=K.unit; n=p//2; h=n&-n; m=n//h
        a=norm(K,L,0,n); b=norm(K,L,2,n)
        require(a==K.one and b==(L+L**(p-1)-1)**2 and a!=b,'two norm witnesses')
        for x in (0,2,witness(n,h)):
            require(all(norm(K,L,y,n)==norm(K,L,x,n) for y in orbit(x,n)), 'alpha invariant')
        if m>1: require(norm(K,L,witness(n,h),n)==K.zero,'short-orbit zero')
        count+=1
    print(f'ALPHA_PASS {count} horizons; norm witnesses, invariance, short-orbit zeros',flush=True)


def mul(K,a,b,D):
    out=[K.zero]*(D+1)
    for i in range(1,D+1):
        if a[i]:
            for j in range(1,D-i+1):
                if b[j]:out[i+j]+=a[i]*b[j]
    return out


def analytic_jet(K,x,D,sine):
    y=x.copy(); v=x.copy()
    for k in range(2,D+1):
        v=mul(K,v,x,D)
        if not sine or k%2:
            c=K.convert(sp.Rational((-1)**((k-1)//2) if sine else 1,factorial(k)))
            for i in range(k,D+1):y[i]+=c*v[i]
    return y


def pure_v(K,L,p,D,weights,eps):
    k=2-L-L**(p-1); inv=(1+L)**(-1)
    rho=[K.zero,L*inv]+[K.zero]*(D-1)
    eta=[K.zero,(L-1)*inv]+[K.zero]*(D-1)
    for b in weights:
        G=analytic_jet(K,rho,D,False); S=analytic_jet(K,eta,D,True)
        G[D]+=eps*b*rho[1]**D
        rho,eta=([a-b for a,b in zip(rho,S)],[a+k*(b-c) for a,b,c in zip(eta,G,S)])
    return [a+(L-1)/k*b for a,b in zip(rho,eta)]


def raw_checks():
    p=36; n=18; d=12; r=3; K=QQ.cyclotomic_field(p); L=K.unit
    o=orbit(witness(n,d//2),n); weights=[beta(o[j%d]) for j in range(p)]
    eps=K.convert(sp.Rational(1,7))
    D=2*r-1; a=D+1
    base=pure_v(K,L,p,D,[0]*p,K.zero)
    got=pure_v(K,L,p,D,weights,eps)
    kap=(L-1)*L**(D-1)/(1+L)**D
    require(got[:D]==base[:D], 'raw lower pure-V jets')
    require(got[D]-base[D]==2*r*eps*kap*L**((-a)%p), 'raw resonant coefficient')
    print(f'RAW_BETA_PASS p={p} d={d} D={D}; exact pure-V return contrast',flush=True)
    # High-degree contrast is computed from its linear path transport only.
    D=p-2*r-1; a=D+1
    kap=(L-1)*L**(D-1)/(1+L)**D
    path=sum((weights[j]*L**((-a*j)%p) for j in range(p)),K.zero)
    require(eps*kap*path==2*r*eps*kap*L**((-a)%p) and path!=K.zero,'high-degree path')
    print(f'HIGH_DEGREE_PATH_PASS p={p} d={d} D={D}; exact linear-source sum',flush=True)


if __name__=='__main__':
    print('SymPy',sp.__version__,flush=True)
    arithmetic(); alpha_checks(); raw_checks()
    print('ALL_STAGE3A_CHECKS_PASS',flush=True)
