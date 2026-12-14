"""ATLAS SESSION G3-B9.11b.33. Python 3 + SymPy. Run from repository root."""
import hashlib,sys,zipfile,tempfile,json
from pathlib import Path
from fractions import Fraction as F
from collections import defaultdict
from math import isqrt,factorial
import sympy as sp

checks={}
def test(k,b):
    if not b: raise ArithmeticError(k)
    checks[k]=True
path=Path("upload/dyad-sources/NUMGEN_v1_20_8_DRAFT_r3_REVIEW.zip")
test("package",hashlib.sha256(path.read_bytes()).hexdigest()=="a7fc9ed63113e7f6f48296b9593b92467b94314d71f5117e106cf9dcdbe1ee84")
with zipfile.ZipFile(path) as src,tempfile.TemporaryDirectory() as d:
    for name,digest in [("qw.py","3a913062c1cdc6d151a2fb5b2f76d5354a367d1fa55df43f1f31d06e1b94cce8"),
                        ("tzw.py","f007d42cde36d2a70115b9db25f47b107c446735fa31c66664f620c3247a5609")]:
        b=src.read("NUMGEN_v1_20_8_DRAFT_r3_REVIEW/replay_inputs_dyad/"+name)
        test(name,hashlib.sha256(b).hexdigest()==digest)
        (Path(d)/name).write_bytes(b)
    sys.path.insert(0,d)
    from qw import K
    from tzw import Tn_zw
    name="dyad_numgen_lphase_rowA_cert.py"
    source=src.read("NUMGEN_v1_20_8_DRAFT_r3_REVIEW/replay_inputs_dyad/"+name)
    test("owner_script",hashlib.sha256(source).hexdigest()=="117484ae1a2509b6f6065d395840bfdfe2b0c977af0505f9fe6de68c13959cdb")
    ns={"__name__":"row_a"}
    exec(compile(source.decode().split('txt = json.dumps(out, indent=1, sort_keys=True); print(txt)')[0],name,'exec'),ns)
test("owner_gates",len(ns["g_"])==10 and all(ns["g_"].values()))
test("controls",len(ns["neg"])==6 and not any(ns["neg"].values()))
test("O6a",F("0.7924576152")<ns["cQ"]<F("0.7924576153")<F("0.79246"))
test("O6b",F("0.36915")<F("0.3691523046")<ns["tail_c"]<F("0.3691523047")<F("0.36916"))
def pin(file,h):
    b=(Path("upload/corpus-originals-20261123")/file).read_bytes()
    test(file,hashlib.sha256(b).hexdigest()==h)
    return b
m={}
exec(pin("dyad_return_qchi_exact.py","e45286fa100b2b31c4d547e8513e23f926b2bda36d31938577fa9f312ca350f6"),m)
m.update(N=6,Fr=F,factorial=factorial)
exec(pin("dyad_open3_p3_remainder_cert.py","b7df79b0f820f8431e6c2af54a03ef8fd93f869fb06470ed037cdca1126d258d").decode().split("N = 6\n",1)[1].split("chk = {}",1)[0],m)
P=m["P"]
h=P(m["h"].d,12)
dq=(h*h.conj()-P({(1,1):m["Q"](1)},12)).d
pairs=lambda p:{k:(x.a,x.b) for k,x in p.items()}
test("h_tables",pairs(h.d)==pairs(ns["h"]))
test("DQ_tables",pairs(dq)==pairs(ns["DQ"]))
test("degrees",set(sum(k) for k in dq)==set(range(3,13)))
test("branch_J",ns["Ub"]<F(1,2))
test("branch_map",ns["x7"]<F(1,2))
test("one_step",ns["eps"]<F("0.04654"))
from math import comb,lcm
from functools import reduce
L=12
t=sp.symbols('t',real=True)
D=sp.Poly((1+3*t*t)**L,t,domain=sp.QQ)
A={}
for n in range(3,13):
    p=0
    for (a,b),v in dq.items():
        if a+b!=n: continue
        k=a-b
        z=1+sp.I*sp.sqrt(3)*t*(1 if k>=0 else -1)
        p+=v.sym()*z**(2*abs(k))*(1+3*t*t)**(L-abs(k))
    A[n]=sp.Poly(sp.expand(p),t,domain=sp.QQ)
def certify(H):
    n=2*L
    a=[F(H.nth(i)) for i in range(n+1)]
    def walk(b,depth):
        if min(b)>0: return (1,depth)
        if depth>=24: raise ArithmeticError("unresolved angular cell")
        left,right=[b[0]],[b[-1]]
        for k in range(1,n+1):
            b=[x+y for x,y in zip(b,b[1:])]
            left.append(b[0]);right.append(b[-1])
        half=lambda z:[v<<(n-i) for i,v in enumerate(z)]
        m,d=walk(half(left),depth+1)
        j,e=walk(half(right)[::-1],depth+1)
        return (m+j,max(d,e))
    stats=[]
    for sign in [1,-1]:
        c=[x*sign**i for i,x in enumerate(a)]
        for p in (c,c[::-1]):
            b=[sum(p[i]*F(comb(k,i),comb(n,i)) for i in range(k+1)) for k in range(n+1)]
            den=reduce(lcm,[v.denominator for v in b])
            stats.append(walk([int(v*den) for v in b],0))
    return stats

cases={}
for k,low,high,t0 in [
    (3,"0.787929434830","0.787929434831","-4.5668019"),
    (4,"0.290186433047","0.290186433048","-4.5127756"),
    (2,"0.037963425054","0.037963425055","0.072832407")]:
    n=12-k
    low,high=F(low),F(high)
    stats=[]
    for j in range(n+1):
        p=sum((A[i+k]*sp.Rational(comb(j,i),comb(n,i)*20**i)
               for i in range(max(0,3-k),j+1)),sp.Poly(0,t))
        # For k=2 bound only (q-Q)/q. All other cases are absolute.
        for sign in ([1] if k==2 else [1,-1]):
            cap=high if j==n else low
            cells=certify(D*sp.Rational(cap)+sign*p)
            test(f"radial_{k}_{j}_{sign}",all(c>0 for c,depth in cells))
            stats.append(cells)
    T=sp.Rational(t0)
    val=F(p.eval(T)/D.eval(T))
    test("witness_"+str(k),low<(-val if k==2 else abs(val))<high)
    cases[k]=dict(lower=str(low),upper=str(high),t=t0,value_signed=str(val),
                  cells=sum(c for row in stats for c,d in row),depth=max(d for row in stats for c,d in row))
ratio=1-F(cases[2]["upper"])
test("positive",ratio>0)
test("bridge_upper",F("1.059772448677")**2*ratio**3>1)
test("bridge_lower",F("1.059772448674")**2*(1-F(cases[2]["lower"]))**3<1)
test("owner_rows",F(cases[3]["upper"])<F("0.79246") and F(cases[4]["upper"])<F("0.36915"))
print(json.dumps(dict(count=len(checks),checks=checks,cases=cases),indent=2))
