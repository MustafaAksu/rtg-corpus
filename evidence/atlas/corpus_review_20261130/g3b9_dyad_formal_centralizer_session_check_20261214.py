"""SESSION G3-B9.11b.37. Run from repository root with frozen archive available."""
import hashlib, json, subprocess, sys
from pathlib import Path
from fractions import Fraction as Fr
base=Path("upload/corpus-originals-20261123").resolve()
cert=base/"dyad_open19_R0_identity_cert.py"
engine=base/"dyad_return_qchi_exact.py"
for path,digest in [(cert,"c8c144426b2c9e795df19a997b181209fce6ab7edeaa1b9c04e731ad0d059cf8"),
                    (engine,"e45286fa100b2b31c4d547e8513e23f926b2bda36d31938577fa9f312ca350f6")]:
    if hashlib.sha256(path.read_bytes()).hexdigest()!=digest: raise ValueError(path)
sys.path.insert(0,str(base))
from dyad_return_qchi_exact import P,Q
from math import factorial
# Reuse only the certified return-map construction with local imports.
src=cert.read_text()
setup=src[src.index("chi=Q"):src.index("# inverse of F")]
rows=[]
for N in (6,8,12):
    result=subprocess.run([sys.executable,str(cert),str(N)],capture_output=True,text=True,check=True)
    if not result.stdout.strip().endswith("CHECKS 7 PASS []"): raise ArithmeticError(result.stdout)
    exec(setup)
    tests=[]
    def test(name,val):
        if not val: raise ArithmeticError((N,name))
        tests.append(name)
    mu=Q(Fr(-1,2),Fr(-2,3))
    test("return jet",eq(F,z+P({(2,1):mu},N),3))
    def flow(t):
        # (I + Delta)^t applied to z, Delta h = h o F - h
        h=out=z
        c=Fr(1)
        for i in range(1,(N-1)//2+1):
            h=comp(h,F)-h
            c=c*(t-i+1)/i
            out=out+h.scale(Q(c))
        return out
    t=Fr(2,3)
    g=flow(t)
    test("addition",eq(comp(g,flow(-Fr(1,2))),flow(Fr(1,6)),N))
    test("commutes",eq(comp(g,F),comp(F,g),N))
    test("clock",eq((g-z).deg(3),(F-z).deg(3).scale(Q(t)),N))
    for k in range(2,N+1):
        p=g+P({(0,k):Q(1)},N)
        err=comp(p,F)-comp(F,p)
        expected=P({(1,k+1):mu.conj()*Q(k)-mu*Q(2),(k+2,0):-mu},N) if k+2<=N else P({},N)
        test("defect_order_"+str(k),eq(err,expected,min(N,k+2)))
    rows.append(dict(N=N,archived_checks=7,session_checks=len(tests),tests=tests))
print(json.dumps(rows,indent=2))
