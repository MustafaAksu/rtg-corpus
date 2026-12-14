"""OPEN 21 direct phase estimate. Run from repository root with Python 3 and SymPy."""
import contextlib
import hashlib
import io
import json
import runpy
from fractions import Fraction as F
from pathlib import Path

if not __debug__:
    raise RuntimeError("Assertions required")
source = Path(__file__).with_name("g3b9_dyad_open21_sharp_rows_session_check_20261214.py")
assert hashlib.sha256(source.read_bytes()).hexdigest() == "57304935c616dd0d489f60587bcb79de76e1a4436a7b8d1a2eaec7d27f9957f2"
with contextlib.redirect_stdout(io.StringIO()):
    prior = runpy.run_path(str(source))
a = prior["a"]
Q, mu, a32, a05, factor, mag, root, ceil = [a[k] for k in
    ("Q", "mu", "a32", "a05", "factor", "mag", "root", "ceil")]
G = Q(-a["ls"], a["lc"])
assert mu.a == F(-1,2) and mu.b == F(-2,3)
assert (factor*mu).b == 0
assert (factor*(a32-mu*mu*Q(F(1,2)))).b == F(-4,27)
assert Q(1,-4)*G == factor*a05
assert Q(4)*mu.conj()-Q(2)*mu == Q(-1,4)
assert Q(1,4)*G != factor*a05

def upper(z):
    return ceil(z,10**9)

def display(z):
    n = int(ceil(z,10**6)*10**6)
    return f"{n//10**6}.{n%10**6:06d}"

rows = []
for j,(d,C,base,sharp) in enumerate([(20,F("85.1"),517,F("259.2")),(40,F("27.7"),163,F("81.49"))]):
    old = prior["rows"][j]
    r = F(1,d)
    w = F(15,16)*r
    assert w == F(old["primitive"]) and r == F(old["radius"])
    assert sharp == F(old["C2"])
    Kp = (F("3.951"),F("3.884"))[j]
    assert ceil(Kp + base*F(16,15)**4*w,1000) == (F("35.324"),F("8.830"))[j]
    assert ceil(Kp + sharp*F(16,15)**4*w,1000) == F(old["owner_single"])
    cap = r*r
    b = upper(mag(a32)+mag(a05)+C*cap)
    D = upper(mag(mu)+b*cap)
    x = D*cap
    assert x < F(1,100)
    B = upper(2*b+D**2)
    alpha = 1-B*cap
    assert 0 < alpha < 1 and alpha*cap < 1
    denom = alpha*(2-alpha*cap)
    assert denom > F(19,10)
    log = upper(C+b*(D+mag(mu))/2+D**3/(3*(1-x)))
    harm = upper(6*b+D**2*(19+10*x+x*x)/(1-x)**2)
    K = upper(mag(factor)*log+root(3)*F(4,27)*B+mag(G)*harm)
    chart = ceil(K/denom,10**6)
    L = F(old["lower_bound"])
    assert L <= prior["lower"](F(old["chart_bound"]))
    cubic = F(old["Kp"])
    quartic = ceil(chart/L**4,10**6)
    single = ceil(cubic+quartic*w,10**6)
    assert single < F(old["single"]) < F(old["owner_single"])
    assert (chart-F(1,10**6))*denom < K <= chart*denom
    assert (single-F(1,10**6)) < cubic+quartic*w <= single
    rows.append({k:display(v) for k,v in dict(C7=C,b=b,D=D,B=B,
        log=log,harm=harm,K=K,chart=chart,cubic=cubic,quartic=quartic,single=single).items()})
    rows[-1].update(domain=str(w),alpha=str(alpha),denominator=str(denom),L=str(L),
                    K_exact_ceiling=str(K),old_single=old["owner_single"])
print(json.dumps(dict(transport_checks=len(prior["checks"]),rows=rows),indent=2))
