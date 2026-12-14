"""OPEN 12. Finite outward arc of the positive unstable branch in the lift."""
import json
import sys
from flint import arb, ctx

ctx.prec = int(sys.argv[1]) if len(sys.argv) > 1 else 128
if not __debug__:
    raise RuntimeError("Assertions required")
phi = (1 + arb(5).sqrt()) / 2
unit = arb(0, 1)
c = arb(1) / 10**14
scale = 10**15
grid = 10**15
limit = 2619 * grid // 1000
join = 2618 * grid // 1000

def step(r, a, u, v):
    # a = eta - pi, (u,v) tangent wrt s
    sn, cs = a.sin_cos()
    e = r.exp()
    return r + sn, a + sn + e - 1, u + cs*v, e*u + (1+cs)*v

def initial(s):
    w = unit*c*s
    m = unit*c
    return s+w, phi*s-w/phi, 1+m, phi-m/phi

def local():
    box = 3*unit/scale
    _, _, u, v = step(box+box, phi*box-box/phi, 1+unit*c, phi-unit*c/phi)
    # The two slope occurrences were bounded independently.
    ds = (v+u/phi)/(phi+1/phi)
    dw = (phi*u-v)/(phi+1/phi)
    assert ds > arb(2618)/1000 and ds < arb(2619)/1000 and abs(dw) < c*ds
    assert 2-(box+box).exp() > 0

def test(l, h, k):
    s = (arb(l+h)+unit*(h-l))/(2*grid*scale)
    r,a,u,v = initial(s)
    for _ in range(k):
        r,a,u,v = step(r,a,u,v)
    sn,cs = a.sin_cos()
    e = r.exp()
    return 1-(e-1)*cs, ((e-1)*sn*v-e*cs*u)/scale, r, a+arb.pi()

def sign(x):
    return 1 if x > 0 else -1 if x < 0 else 0

def cover(k):
    if k == 0:
        todo = [(0,grid)]
    else:
        cuts = [grid, join, limit]
        if ctx.prec > 128:
            cuts = [grid + (join-grid)*i//7 for i in range(8)] + [limit]
        todo = list(reversed(list(zip(cuts, cuts[1:]))))
    hits = []
    count = 0
    cursor = grid if k else 0
    while todo:
        l,h = todo.pop()
        assert cursor == l
        f,d,r,eta = test(l,h,k)
        if not sign(f):
            if sign(d) and h-l <= 4096:
                hits.append((l,h,sign(d)))
            else:
                assert h-l > 1, (k,l,h)
                m = (l+h)//2
                todo.extend([(m,h),(l,m)])
                continue
        count += 1
        cursor = h
    assert cursor == (limit if k else grid)
    blocks = []
    for l,h,b in hits:
        if blocks and l == blocks[-1][1]:
            assert blocks[-1][2] == b
            blocks[-1][1] = h
        else:
            blocks.append([l,h,b])
    roots = []
    for l,h,b in blocks:
        assert grid < l < h < join
        assert sign(test(l,l,k)[0]) == -b and sign(test(h,h,k)[0]) == b
        _,d,r,eta = test(l,h,k)
        assert sign(d) == b
        fold = r.exp()*eta.cos()**2 - (r.exp()-1)*eta.sin()
        assert sign(fold)
        roots.append(dict(lo=l,hi=h,direction=b,rho=str(r),eta=str(eta),
                          slope=str(d),fold=str(fold)))
    return dict(k=k,boxes=count,roots=roots)

if __name__ == '__main__':
    local()
    # k=0 checks the initial arc. The first fundamental segment is local too.
    rows = [cover(k) for k in range(43)]
    assert [len(row["roots"]) for row in rows] == [0]*37 + [2,2,4,4,26,78]
    roots = [z for row in rows for z in row["roots"]]
    radii = []
    for i,z in enumerate(roots):
        radius = arb(z["rho"])
        assert all(not radius.overlaps(y) for y in radii)
        assert z["direction"] == (-1)**(i+1)
        assert sign(arb(z["fold"])) and sign(arb(z["slope"])) == z["direction"]
        radii.append(radius)
    assert radii[0] > arb(203334)/100000 and radii[0] < arb(203342)/100000
    assert arb(roots[0]["eta"]) > arb(5003)/625 and arb(roots[0]["eta"]) < arb(80059)/10000
    print(json.dumps(dict(bits=ctx.prec,rows=rows)))
