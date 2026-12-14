"""Finite OPEN 20 interpolation check. No growth or sectorial inference."""
import json
from flint import ctx, fmpq as Q, fmpq_series as Series, fmpq_poly as Poly

if not __debug__:
    raise RuntimeError("Assertions required")
N = 13
ctx.cap = N+1
x = Series([0, 1])
zero = Series([0])
half, third, sixth = Q(1,2), Q(1,3), Q(1,6)

def primitive(r, a):
    sn = a.sin()
    return r-sn, a+r.exp()-1-sn

def orbit(u):
    r, a = x, u*x
    rows = [(r,a)]
    for j in range((N-1)//2+2):
        for _ in range(6):
            r,a = primitive(r,a)
        rows.append((r,a))
    return rows

def interpolate(values, first=0):
    y = list(values)
    polynomial = Poly([0])
    basis = Poly([1])
    for k in range(len(values)):
        polynomial += basis*y[0]
        y = [b-a for a,b in zip(y,y[1:])]
        basis = basis * Poly([-first-k,1]) / (k+1)
    return polynomial

def recover():
    table = [orbit(u) for u in range(N+3)]
    jets = {t:[[],[]] for t in (half,third,sixth)}
    for i in range(2):
        for n in range(1,N+1):
            d = (n-1)//2
            samples = []
            for rows in table:
                p = interpolate([r[i][n] for r in rows[:d+1]])
                assert all(p(j) == row[i][n] for j,row in enumerate(rows))
                samples.append(p)
            for t,jet in jets.items():
                line = interpolate([p(t) for p in samples[:n+1]])
                assert all(line(u) == p(t) for u,p in enumerate(samples))
                jet[i].append(line)
    return jets

def apply(jet, r, a):
    rp,ap = [Series([1])],[Series([1])]
    for _ in range(N):
        rp.append(rp[-1]*r)
        ap.append(ap[-1]*a)
    return tuple(sum((rp[n-j]*ap[j]*p[j] for n,p in enumerate(side,1)
                      for j in range(n+1)),zero) for side in jet)

def equal(left,right):
    return all(a.prec >= N+1 and b.prec >= N+1 and
               all(a[n] == b[n] for n in range(N+1)) for a,b in zip(left,right))

def check(jets,u):
    start = (x,x*u)
    target = orbit(u)[1]
    for t,k in [(half,2),(third,3),(sixth,6)]:
        r,a = apply(jets[t],*start)
        rt = apply(jets[t],*primitive(*start))[0]
        if not equal(((r-rt).asin(),),(a,)):
            return False
        point = start
        for _ in range(k):
            point = apply(jets[t],*point)
        if not equal(point,target):
            return False
    return equal(apply(jets[sixth],*apply(jets[third],*start)),apply(jets[half],*start))

jets = recover()
assert all(check(jets,u) for u in range(-N-1,0))
out = {str(t):[[str(side[-1][j]) for j in range(N+1)] for side in jet]
       for t,jet in jets.items()}
jets[half][0][-1] += Poly([1])
assert not check(jets,-1)
print(json.dumps(dict(degree=N,negative_control_detected=True,top_degree=out)))
