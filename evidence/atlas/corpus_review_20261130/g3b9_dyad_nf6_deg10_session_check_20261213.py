"""ATLAS SESSION G3-B9.11b.24. Python 3, from repository root. Fixed h6 only."""
from fractions import Fraction as F
from hashlib import sha256
from math import factorial
from pathlib import Path
import json
import zipfile

checks = {}
def check(name, ok):
    checks[name] = bool(ok)
    if not ok:
        raise ArithmeticError(name)

def pinned(path, digest):
    b = Path(path).read_bytes()
    check(path, sha256(b).hexdigest() == digest)
    return b

pinned("upload/corpus-originals-20261123/DYAD_CHECK_degree10_even_term_hatF.md",
       "dcfd808c0270202768b4422acb474cda08f693a1cf69e8ec368e7faac414f4d4")
engine = pinned("upload/corpus-originals-20261123/dyad_return_qchi_exact.py",
                "e45286fa100b2b31c4d547e8513e23f926b2bda36d31938577fa9f312ca350f6")
ns = {}
exec(compile(engine, "dyad_return_qchi_exact.py", "exec"), ns)
Q, P = ns["Q"], ns["P"]
archive = "upload/dyad-sources/DYAD_RETURN_ENCLOSURE_P2B_v2_evidence.zip"
pinned(archive, "e4e2bab004d4e39b76920e486607acc34749037ae2638809a9c2117d548fdbe4")
with zipfile.ZipFile(archive) as src:
    cert = src.read("DYAD_RETURN_ENCLOSURE_P2B_v2/outputs/certificate.json")
check("certificate", sha256(cert).hexdigest() == "d59b0ff68b4341debf5e8a7542bf3865b63dd63e36546952db95298c2bd5c6ce")
jets = json.loads(cert)["jets"]

def read(name):
    return P({tuple(map(int,k.split(","))): Q(*v) for k,v in jets[name].items()},10)

def through(p,n):
    return P({k:v for k,v in p.d.items() if sum(k)<=n},10)

def comp(p,g):
    return p.compose(g,g.conj())

def table(p):
    return {f"{a},{b}":[str(v.a),str(v.b)] for (a,b),v in sorted(p.d.items())}

z = P({(1,0):Q(1)},10)
h,J = read("h_degree6"),read("J_through6")
check("fixed_gauge", len(h.d)==23 and h.deg(1).d==z.d and
      all(a+b<=6 and (a+b==1 or (a-b-1)%6) for a,b in h.d))
eta = (z.conj()-z).scale(Q(0,F(1,3)))
rho = (z+z.conj()+eta).scale(Q(F(1,2)))
sn,ex = P({},10),P({},10)
for k in range(1,11):
    ex = ex + rho.pw(k).scale(Q(F(1,factorial(k))))
    if k%2:
        sn = sn + eta.pw(k).scale(Q(F((-1)**(k//2),factorial(k))))
f = rho-sn+(eta+ex-sn).scale(Q(F(-1,2),F(1,2)))
raw = z
for _ in range(6):
    raw = comp(f,raw)
check("raw_one_step_9",through(f,9).d==read("one_step_through9").d)
check("raw_return_9",through(raw,9).d==read("F6_through9").d)
g = z
for k in range(2,11):
    g = g - (comp(h,g)-z).deg(k)
check("left_inverse",comp(g,h).d==z.d)
check("right_inverse",comp(h,g).d==z.d)
target = comp(raw,h)
B = comp(g,target)
check("conjugacy_10",comp(h,B).d==target.d)
check("jet_J",through(B,6).d==J.d)
for k in (2,4,6,8):
    check("even_"+str(k),not B.deg(k).d)
E = B.deg(10)
check("support",len(E.d)==10)
check("witness",E.get((5,5))==Q(F(-6113,839808),F(-3152683,403107840)))
check("sign_defect", (comp(B,z.scale(Q(-1)))+B).d==E.scale(Q(2)).d)
check("wrong_truncated_inverse_rejected",comp(through(g,6),target).d!=B.d)
check("wrong_raw_return_rejected",raw.d!=B.d)
check("no_pure_antiholomorphic_10",(0,10) not in E.d)
L = P({(a-1,b):v*Q(-2) for (a,b),v in E.d.items()},10)
check("chi1_leading_term", (z*L).d==E.scale(Q(-2)).d and L.deg(9).d==L.d)
check("chi1_witness", L.get((4,5))==Q(F(6113,419904),F(3152683,201553920)))
print(json.dumps(dict(checks=checks, count=len(checks), representation="[a,b] means a+b*i*sqrt(3)",
                      normalized_jet=table(B), degree10=table(E), chi1_sign_difference_degree9=table(L),
                      missing=[k for k in range(11) if (k,10-k) not in E.d]),indent=2))
