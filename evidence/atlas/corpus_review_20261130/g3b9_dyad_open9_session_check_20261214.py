"""OPEN 9 SESSION check in W_p. Python 3 and SymPy 1.14.0."""
if not __debug__:
    raise RuntimeError("Assertions required")
import sympy as s
from math import factorial
from sympy.polys.fields import field
K, t = field('t', s.QQ)

def bar(v):
    if not v:
        return K.zero
    n = max(v.numer.degree(), v.denom.degree())

    def rev(p):
        return K.ring.from_dict({(n - i,): c for (i,), c in p.to_dict().items()})
    return K(rev(v.numer)) / K(rev(v.denom))

def star(p):
    return {(b, a): bar(x) for (a, b), x in p.items()}

def add(*ps):
    out = {}
    for p in ps:
        for k, v in p.items():
            out[k] = out.get(k, 0) + v
    return out

def scale(p, c):
    return {k: c * v for k, v in p.items()}

def mul(p, q, D):
    out = {}
    for (a, b), x in p.items():
        for (i, j), y in q.items():
            if a + b + i + j <= D:
                out[a + i, b + j] = out.get((a + i, b + j), 0) + x * y
    return out

def sub(p, q, D):
    """Extract exactly degree D in the composition p after q."""
    u = [{(0, 0): K.one}]
    v = u.copy()
    qb = star(q)
    for i in range(D):
        u.append(mul(u[-1], q, D))
        v.append(mul(v[-1], qb, D))
    out = {}
    for (a, b), x in p.items():
        for k, y in mul(u[a], v[b], D).items():
            if sum(k) == D:
                out[k] = out.get(k, 0) + x * y
    return out

def jet():
    """Solve only slots needed for n32. The omitted 04 cannot feed 32."""
    h = {(1, 0): K.one}
    n = {(1, 0): t}
    f = {(1, 0): t}
    for d in range(2, 6):
        for a in range(d + 1):
            b = d - a
            f[a, b] = ((t - 1) * t ** b - t * [0, 1, 0, -1][d % 4] * (1 - t) ** d * (-1) ** b) / ((1 + t) ** d * factorial(a) * factorial(b))
        E = add(sub(f, h, d), scale(sub(h, n, d), -1))
        for a in range(d + 1):
            b = d - a
            if d == 4 and a == 0:
                continue
            if d == 5 and a != 3:
                continue
            if a - b == 1:
                n[a, b] = E[a, b]
            else:
                h[a, b] = E[a, b] / (t ** (a - b) - t)
    return (h, n)

def gap(h, n):
    """Solve R after h = h after N per unit cubic. Omit the common quintic and irrelevant 04."""
    ident = {(1, 0): K.one}
    g = {(2, 1): n[2, 1] / t}
    N = add(ident, g)
    R = add(ident, g)
    for k in (4, 5):
        diff = add(sub(h, N, k), scale(sub(R, h, k), -1))
        if k == 5:
            return -diff[3, 2]
        R.update({i: v for i, v in diff.items()})

def direct(p):
    """Iterate eta and rho directly over Q(zeta_p)."""
    C = s.QQ.cyclotomic_field(p)
    z = C.unit
    one = C.one
    k = 2 - z - z ** (p - 1)
    u = (one - z) / (one + z)
    eta = {(1, 0): u, (0, 1): -u}
    rho = {(1, 0): one / (one + z), (0, 1): z / (one + z)}
    for _ in range(p):
        e2 = mul(eta, eta, 5)
        e3 = mul(e2, eta, 5)
        sine = add(eta, scale(e3, -one / 6), scale(mul(e2, e3, 5), one / 120))
        expm1 = rho.copy()
        power = rho
        for j in range(2, 6):
            power = mul(power, rho, 5)
            expm1 = add(expm1, scale(power, one / factorial(j)))
        rho, eta = (add(rho, scale(sine, -one)), add(eta, scale(add(expm1, scale(sine, -one)), k)))
    return rho[3, 2] + (z - one) * eta[3, 2] / k

def evaluate(v, p):
    C = s.QQ.cyclotomic_field(p)

    def ev(poly):
        return sum((C.convert(c) * C.unit ** i for (i,), c in poly.to_dict().items()))
    return ev(v.numer) / ev(v.denom)
if __name__ == '__main__':
    h, n = jet()
    g = gap(h, n)
    A = n[2, 1] / t
    B = n[3, 2] / t
    for p in (5, 6, 7, 8, 12):
        normal = p * B + p * (p - 1) // 2 * (2 * A * A + A * bar(A))
        assert evaluate(normal - p * g, p) == direct(p)
        print('verified raw', p)
    r = 2 * (t + t ** 4) + 1
    assert not evaluate(n[3, 2] - (355 - 159 * r + (1106 * r - 2473) * 2 * (t - t ** 4)) / 48, 5)
    assert not evaluate(n[3, 2] + K.one * 5 / 432 - 23 * (2 * t - 1) / 3888, 6)
    assert not evaluate(n[2, 1] - K.one / 8 + 7 * (2 * t - 1) / 72, 6)
    P = [1, -5, -14, -7, -8, 25, 31, 62, 29, 25, -17, -14, -21, -11, 4, 1, 3]
    H = [6, -130, 1132, -4711, 6502, 21146, -100042, 124976, 62324, -247904, 85836, 80336, 10816]

    def horner(coeffs, z):
        v = K.zero
        for c in coeffs:
            v = v * z + c
        return v
    assert n[3, 2] == (t - 1) * horner(P, t) / (12 * t * (t + 1) ** 7 * (t * t + 1) * (t * t + t + 1) ** 3)
    x = 2 - t - 1 / t
    assert g * bar(g) == x * horner(H, x) / (16 * (4 - x) ** 7 * (3 - x) ** 6)
    for v in (n[3, 2], g):
        poly = s.Poly((v / (t - 1)).as_expr().as_numer_denom()[0], t.as_expr())
        assert poly.is_irreducible and (not poly.is_cyclotomic)
    assert (g / (t - 1)).as_expr().subs(t.as_expr(), 1) == s.Rational(13, 1728)
    print('n32 =', s.factor(n[3, 2].as_expr()))
    print('Delta32/p =', s.factor(g.as_expr()))
    print('PASS')
