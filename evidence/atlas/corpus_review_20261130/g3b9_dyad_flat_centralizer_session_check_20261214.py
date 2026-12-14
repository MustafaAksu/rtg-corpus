"""SESSION exact algebra for the raw cubic. Run with Python 3 and SymPy."""
import sympy as sp

x, y, t = sp.symbols("x y t", real=True)
a, b = -sp.Rational(1, 2), -2*sp.sqrt(3)/3
rot = sp.Matrix([[0, -1], [1, 0]])
eye = sp.eye(2)
v = sp.Matrix([x, y])
g = (x*x+y*y)*(a*eye+b*rot)*v
dg = g.jacobian(v)
radial = dg.subs({x: 1, y: 0})
m = radial - b*rot - 3*a*eye
s = sp.Matrix([[1, 0], [-2*b, 1]])
tests = {
    'cubic_norm': sp.expand(g.dot(g) - sp.Rational(19,12)*(x*x+y*y)**3) == 0,
    'radial_loss': sp.expand(2*v.dot(g)+(x*x+y*y)**2) == 0,
    'moving_frame': m == sp.Matrix([[0, 0], [2*b, 1]]),
    'diagonal': s.inv()*m*s == sp.diag(0, 1),
    'normalized_step': sp.simplify(sp.diff((1-3*a*t)*(eye-b*t*rot)*(eye+t*radial), t).subs(t,0)-m) == sp.zeros(2),
}
for k in (2, 3):
    variables = sp.symbols('p:'+str(2*(k+1)))
    basis = [x**(k-i)*y**i for i in range(k+1)]
    p = sp.Matrix([sum(variables[j*(k+1)+i]*mon for i, mon in enumerate(basis)) for j in range(2)])
    bracket = p.jacobian(v)*g - dg*p
    coeffs = [sp.Poly(f,x,y).coeff_monomial(x**(k+2-i)*y**i) for f in bracket for i in range(k+3)]
    matrix = sp.Matrix(coeffs).jacobian(variables)
    rank = matrix.rank()
    print(f'degree={k} shape={matrix.shape} rank={rank}')
    tests[f'rank_{k}'] = rank == (6 if k == 2 else 7)
    if k == 3:
        cubic = sp.Matrix([sp.Poly(f,x,y).coeff_monomial(mon) for f in g for mon in basis])
        tests['cubic_kernel'] = matrix*cubic == sp.zeros(12,1) and cubic != sp.zeros(8,1)
if not all(tests.values()):
    raise ArithmeticError([k for k,v in tests.items() if not v])
print(f'{len(tests)} exact checks PASS')
