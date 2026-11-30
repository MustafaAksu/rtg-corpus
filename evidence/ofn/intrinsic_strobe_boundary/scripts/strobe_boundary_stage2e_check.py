#!/usr/bin/env python3
"""Stage 2E SESSION: exact leading-observable, lag and folded-character checks.
Finite regressions of written proofs; not owner replay or physical selection.
"""
from math import gcd
import sympy as sp


def need(ok, label):
    if not ok:
        raise AssertionError(label)


def charges_and_lags():
    horizons = roots = lags = monomials = 0
    for p in range(12, 257, 4):
        n = p // 2
        h = n & -n
        m = n // h
        a = 2 * h
        js = [j for j in range(n) if (2*h*j-h) % n == 0]
        need(len(js) == h, 'root count')
        for j in js:
            delta = 2*j-1
            need(p//gcd(p, delta) == a, 'twist order')
            need((delta*n) % p == n, 'complement twist')
            need((2*j*(p//4)) % p in (0,n), 'quarter-lag real')
            need((2*delta) % p != 0, 'not parity-only')
            for ell in range(p):
                complex_equal = (delta*ell) % p == 0
                real_equal = complex_equal or ((2*j+1)*ell) % p == 0
                need(complex_equal == (ell % a == 0), 'complex lag')
                need(real_equal == (ell % a == 0), 'real lag')
                lags += 1
            roots += 1
        delta = 2*js[0]-1
        for d in range(a+3):
            for u in range(d+1):
                v = d-u
                invariant = (delta*(u-v)) % p == 0
                need(invariant == ((u-v) % a == 0), 'invariant monomial')
                if d < a:
                    need(invariant == (u == v), 'only radial below order')
                if invariant:
                    c = min(u,v)
                    r,t = (u-c)//a,(v-c)//a
                    need((c+a*r,c+a*t) == (u,v) and r*t == 0, 'generator normal form')
                monomials += 1
        horizons += 1
    print(f'ROOT_LAG_PASS {horizons} horizons; {roots} roots; {lags} root-lag pairs')
    print(f'LEADING_ALGEBRA_PASS {monomials} monomials; quarter/half-lag and parity controls')


def F(x,n):
    return ((x<<1)&((1<<n)-1)) | (1^(x>>(n-1)))


def fold(x,n,h):
    out = 0
    for i in range(0,n,h):
        out ^= (x>>i)&((1<<h)-1)
    return out


def zcoef(x,h):
    b = [(x>>i)&1 for i in range(h)]
    return (1-b[0]-b[-1],)+tuple(b[i-1]-b[i] for i in range(1,h))


def shift(v,r=1):
    for _ in range(r):
        v = (-v[-1],)+v[:-1]
    return v


def mul(a,b):
    h=len(a); c=[0]*h
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            k=i+j
            c[k%h] += x*y*(1 if k<h else -1)
    return tuple(c)


def power(a,r):
    out=(1,)+(0,)*(len(a)-1)
    for _ in range(r):out=mul(out,a)
    return out


def folded_character():
    states = powers = zeros = 0
    t=sp.symbols('t')
    for n in (6,8,10,12,14,16):
        h=n&-n; m=n//h; p=2*n; mask=(1<<n)-1; hm=(1<<h)-1
        need(sp.cyclotomic_poly(2*h,t)==t**h+1,'dyadic minimal polynomial')
        for x in range(1<<n):
            y=fold(x,n,h)
            z=zcoef(y,h)
            need(any(z),'folded character nonzero')
            need(fold(F(x,n),n,h)==F(y,h),'fold F')
            need(fold(x^mask,n,h)==(y^hm),'fold C')
            need((y.bit_count()-x.bit_count())%2==0,'fold parity')
            need(zcoef(F(y,h),h)==shift(z),'character F')
            need(zcoef(y^hm,h)==tuple(-c for c in z),'character C')
            states += 1
        for j in range(n):
            if (2*j-1)%m:continue
            r=((2*j-1)//m)%(2*h)
            for x in (0,1,mask,sum(1<<i for i in range(0,n,2))):
                y=fold(x,n,h);z=zcoef(y,h);v=power(z,r)
                need(any(v),'nonzero power')
                need(power(zcoef(F(y,h),h),r)==shift(v,r),'powered F')
                need(power(zcoef(y^hm,h),r)==tuple(-c for c in v),'powered C')
                powers += 1
        if m>1:
            x=sum(hm<<i for i in range(h,n,2*h))
            pol=sum(((x>>i)&1)*t**i for i in range(n))
            need(sp.rem(1-(1-t)*pol,sp.cyclotomic_poly(p,t),t)==0,'primitive zero witness')
            need(any(zcoef(fold(x,n,h),h)),'fold survives primitive zero')
            zeros += 1
    print(f'FOLDED_CHARACTER_PASS {states} states; {powers} powered samples; {zeros} primitive-zero witnesses')


def pair_rigidity():
    L,W,V=sp.symbols('L W V',nonzero=True)
    rho=(W+L*V)/(1+L)
    f2=sp.cancel((L-1)*rho**2/2)
    c20=sp.Poly(f2,W,V).coeff_monomial(W**2)
    need(sp.cancel(c20-(L-1)/(2*(1+L)**2))==0,'raw W quadratic')
    x,y,u,v,a,b,c,A,B,C,z=sp.symbols('x y u v a b c A B C z')
    # Normalized unit derivative. Independent bidegrees of the cubic pair defect.
    defect=y*(a*u*u+b*u*v+c*v*v)+(A*x*x+B*x*y+C*y*y)*u
    co=sp.Poly(defect,x,y,u,v).coeffs()
    mat,_=sp.linear_eq_to_matrix(co,(a,b,c,A,B,C))
    need(mat.rank()==6,'all quadratic corrections killed')
    # The common target W^2 coefficient is proportional to the inverse chart phase.
    need(sp.cancel(z*(L-1)/(2*(1+L)**2)/z**2-c20/z)==0,'phase coefficient')
    print('PAIR_RIGIDITY_PASS; quadratic-source coefficient and rank-6 cubic pair defect')


if __name__=='__main__':
    print('SymPy',sp.__version__,flush=True)
    charges_and_lags()
    folded_character()
    pair_rigidity()
    print('ALL_STAGE2E_CHECKS_PASS')
