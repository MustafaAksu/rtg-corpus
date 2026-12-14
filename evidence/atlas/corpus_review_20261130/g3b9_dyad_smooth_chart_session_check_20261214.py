"""ATLAS SESSION batch 43. Python 3 from repository root. Setup adapted from batch 24."""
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
# Fractional iterate via Newton series for pullback by the six-step return.
lam = Q(F(1,2),F(1,2))
delta = root = z
coef = F(1)
for k in range(1,6):
    delta = comp(delta,raw)-delta
    coef *= (F(-1,6)-k+1)/k
    root = root+delta.scale(Q(coef))
check("delta5",not delta.d)
j = comp(f,root)
check("j_commutes",comp(j,f).d==comp(f,j).d)
power, weight, phi = z, Q(1), P({},10)
for k in range(6):
    phi = phi+power.scale(weight*Q(F(1,6)))
    power = comp(j,power)
    weight = weight*lam.conj()
check("period",power.d==z.d)
check("average",comp(phi,j).d==phi.scale(lam).d)
H = z
for k in range(2,11):
    H = H-(comp(phi,H)-z).deg(k)
check("phiH",comp(phi,H).d==z.d)
check("Hphi",comp(H,phi).d==z.d)
check("all_23",through(H,6).d==h.d)
check("projection",all(a+b==1 or (a-b-1)%6 for a,b in H.d))
N = comp(phi,comp(f,H))
R = comp(phi,comp(raw,H))
for name,u in [("one",N),("six",R)]:
    check(name+"_equivariant",all((a-b-1)%6==0 for a,b in u.d))
check("nf6_table",through(R,6).d==J.d)
V = comp(g,H)
check("transition",comp(B,V).d==comp(V,R).d)
check("order7",through(V,6).d==z.d and bool(V.deg(7).d))
def directional(u,w):
    out=P({},10)
    for (a,b),c in u.d.items():
        if a:
            out=out+P({(a-1,b):c*a},10)*w
        if b:
            out=out+P({(a,b-1):c*b},10)*w.conj()
    return out
v8=H.deg(8)-directional(h.deg(2),H.deg(7))
check("v8",v8.d==V.deg(8).d)
cubic=raw.deg(3)
def defect(w):
    return directional(w,cubic)-directional(cubic,w)
check("all_degree10_slots",defect(v8).d==E.d and len(E.d)==10)
check("witness",E.get((5,5))==Q(F(-6113,839808),F(-3152683,403107840)))
check("omit_transport_rejected",defect(H.deg(8)).d!=E.d)
check("sign_control",defect(v8).scale(Q(-1)).d!=E.d)
print(json.dumps(dict(count=len(checks),checks=checks,representation="[u,v] = u+v*i*sqrt(3)",
                      H7=table(H.deg(7)),H8=table(H.deg(8)),V8=table(v8),degree10=table(E)),indent=2))
