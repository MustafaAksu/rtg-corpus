"""ATLAS SESSION G3-B9.11b.31. Run at repository root with Python 3 and SymPy."""
from fractions import Fraction as F
import contextlib, hashlib, io, json, runpy
from pathlib import Path
import sympy as sp

checks={}
def test(name,value):
    if not value: raise ArithmeticError(name)
    checks[name]=True

prior=Path("evidence/atlas/corpus_review_20261130/g3b9_dyad_open21_primitive_phase_remainder_session_check_20261214.py")
test("prior_source",hashlib.sha256(prior.read_bytes()).hexdigest()=="2a6dcd26eb6eea4062656a6eb25791ee44f801afd5c8c2b7078c69c57bcd3f0b")
with contextlib.redirect_stdout(io.StringIO()):
    a=runpy.run_path(str(prior))
test("prior_checks",len(a["checks"])==49 and all(a["checks"].values()))
num,G,mag,tail,root,ceil,ev=[a[k] for k in ("num","G","mag","tail","root","ceil","ev")]
test("signed_order",min(n for n,k in num)==7)
t=sp.symbols("t",real=True)
B=1+3*t*t
# Certify bounds on the real part via the projective parameter tan(theta)/sqrt(3).
def certify(label,v,cap):
    D=max(abs(k) for k in v)
    test(label+"_parity",all((k-D)%2==0 for k in v))
    z=1+sp.I*sp.sqrt(3)*t
    p=sp.Poly(sp.re(sp.expand(sum(c.sym()*(z if k>=0 else sp.conjugate(z))**abs(k)*B**((D-abs(k))//2)
                                   for k,c in v.items()))),t,domain=sp.QQ)
    H=sp.Poly(sp.Rational(cap)**2*B**D-p.as_expr()**2,t,domain=sp.QQ)
    test(label+"_vertical",H.degree()==2*D and H.LC()>0)
    test(label+"_positive",H.eval(0)>0 and H.count_roots(-sp.oo,sp.oo)==0)
    return dict(D=D,numerator=str(p.as_expr()),cap=str(cap))

c=F(386711,10**6)
caps={7:F(192452,10**6),8:F(400640,10**6),9:F(398322,10**6)}
proofs={"g1":certify("g1",a["g"][1],c)}
for m,b in caps.items():
    v={k:x for (n,k),x in num.items() if n==m}
    test(str(m)+"_real",all(v[-k]==x.conj() for k,x in v.items()))
    proofs[m]=certify(str(m),v,b)
def lower(s):
    return 1-c*s-sum(x*s**n for n,x in G.items() if n>=2)
def six(x):
    y=int(ceil(x,10**6)*10**6)
    return f"{y//10**6}.{y%10**6:06d}"
rows=[]
for d,C,Kp,base,secondary,old,excluded in [
        (20,F("259.2"),F("3.951"),F(1048576,3125),F("19.680"),F("35.324"),F("221.4")),
        (40,F("81.49"),F("3.884"),F(133513216,1265625),F("6.357"),F("8.830"),F("75.69"))]:
    key=str(d)
    r=F(1,d)
    w=F(15,16)*r
    test(key+"_domain",w*F(16,15)==r and r*r==F(1,d**2))
    test(key+"_primary",C*F(256,225)**2==base)
    S=Kp+base*w
    test(key+"_S",ceil(S,1000)==secondary<old)
    test(key+"_not_C7",ceil(Kp+excluded*F(256,225)**2*w,1000)!=secondary)
    test(key+"_not_floor",S>secondary-F(1,1000))
    R=r
    for _ in range(5):
        R=min(R,ceil(w/lower(R),10**12))
    L=lower(R)
    test(key+"_radius",w<R<r and R*L>=w and L>1-ev(G,r)>F(15,16))
    total=sum(b*R**(m-7) for m,b in caps.items())+sum(mag(x)*R**(n-7) for (n,k),x in num.items() if n>=10)
    cubic=ceil(root(3)*total/L**7+tail(R)/(L*R)**3,10**6)
    quartic=ceil(C/L**4,10**6)
    single=ceil(cubic+quartic*w,10**6)
    test(key+"_gain",cubic<Kp and quartic<base and single<secondary)
    test(key+"_round",single-F(1,10**6)<cubic+quartic*w<=single)
    prev=a["rows"][len(rows)]
    same_transport=ceil(F(prev["Kp"])+ceil(C/(1-ev(G,r))**4,10**6)*w,10**6)
    test(key+"_compare",single<same_transport<secondary)
    rows.append(dict(radius=str(r),primitive=str(w),C2=str(C),owner_exact=str(S),
          owner_single=str(secondary),prior_transport_with_new_C2=six(same_transport),
          chart_bound=str(R),lower_bound=str(1-ceil(1-L,10**12)),Kp=six(cubic),B=six(quartic),single=six(single)))
print(json.dumps(dict(checks=checks,count=len(checks),rows=rows,witnesses=proofs),indent=2))
