"""OPEN 16. Exact polynomial checks and rigorous integer-window examples."""
import json
import sys
from flint import arb, arb_mat, ctx
import sympy as sp

if not __debug__:
    raise RuntimeError("Assertions required")
ctx.prec = int(sys.argv[1]) if len(sys.argv)>1 else 160
tau = 2*arb(3).sqrt()/3
ratio = (arb.pi()/arb(3).sqrt()).exp()
assert 613 < 100*ratio < 614
assert 230 < ratio**3 < 231

# Degree-two dual on the arc and the two nonconstant Fourier moments.
u = sp.symbols("u")
assert sp.expand((1-u)*(u+sp.Rational(1,2))-(u-(2*u*u-1))/2) == 0
for n in range(2,13):
    x = sp.symbols("x")
    # Continuant of the n by n cosine compression.
    a,b = sp.S.One,x
    for k in range(2,n+1):
        a,b = b,sp.expand(x*b-a/4)
    assert sp.expand(2**n*b-sp.chebyshevu(n,x)) == 0

def column(m):
    theta = 2*tau*(arb(m)/100).log()
    return [arb(1),theta.cos(),theta.sin(),(2*theta).cos(),(2*theta).sin()]

nodes = [100,247,248,613,614]
cols = {m:column(m) for m in range(100,615)}
A = arb_mat([[cols[m][i] for m in nodes] for i in range(5)])
assert not A.det().contains(0)
target = [arb(1),arb(0),arb(0),arb(0),arb(0)]
examples = []
for mass in [arb(0),arb(1)/10**5]:
    baseline = mass/len(cols)
    rhs = arb_mat([[v-baseline*sum(c[i] for c in cols.values())]
                   for i,v in enumerate(target)])
    weights = A.solve(rhs)
    assert all(weights[i,0] > 0 for i in range(5))
    full = dict.fromkeys(cols,baseline)
    for i,m in enumerate(nodes):
        full[m] += weights[i,0]
    for j in range(5):
        error = sum(full[m]*cols[m][j] for m in cols)-target[j]
        assert error.contains(0) and abs(error) < arb(10)**-22
    examples.append(dict(uniform_mass=str(mass),extra_weights=[str(weights[i,0]) for i in range(5)]))

# The shorter window violates the necessary arc width.
assert tau*(arb(613)/100).log() < 2*arb.pi()/3
# At 614, uniform block weights on the scaled residual fail already at k=1.
assert abs(sum(c[1] for c in cols.values())/len(cols)) > arb(1)/100
print(json.dumps(dict(bits=ctx.prec,ratio=str(ratio),period_ratio=str(ratio**3),
                      nodes=nodes,examples=examples),indent=2))
