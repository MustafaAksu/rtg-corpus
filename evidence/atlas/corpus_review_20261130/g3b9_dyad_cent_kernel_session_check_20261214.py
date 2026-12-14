"""ATLAS SESSION G3-B9.11b.36. Python 3 + SymPy. Exact identities and finite checks."""
import sympy as sp
import json
from pathlib import Path
from hashlib import sha256
from subprocess import run
import sys
pins={
 "DYAD_OPEN19_FORMAL_CENTRALIZER_PROOF_SESSION.md":"6749df1126b36453f1f860dd797a872f291fcc7926412225f839acfb2e60e1c6",
 "dyad_open19_kernel_check.py":"1cb40446c0289424fcb8539c77aec6d43f4e6a0873434645b8cc3dc4397a291e",
 "dyad_open19_a0_boundary_check.py":"a2aedc51acef70738e5b6006c601c036d5ee182a5d2eb899beb92c5dc4303a45"}
checks={}
def test(k,b):
    if not b: raise ArithmeticError(k)
    checks[k]=True
replays={}
for name,digest in pins.items():
    path=Path('upload/corpus-originals-20261123')/name
    test(name,sha256(path.read_bytes()).hexdigest()==digest)
    if name.endswith('.py'):
        res=run([sys.executable,str(path)],capture_output=True,text=True,check=True)
        test('replay_'+name,res.stdout.strip().endswith("PASS"))
        replays[name]=res.stdout.splitlines()
A,B,k,m=sp.symbols('A B k m',real=True,nonzero=True)
I=sp.I
C=sp.Matrix([[(k-3)*A+I*m*B,0],[-2*B,(k-1)*A+I*m*B]])
S=sp.Matrix([[1,0],[B/A,1]])
test('diagonal',sp.simplify(S.inv()*C*S-sp.diag(C[0,0],C[1,1]))==sp.zeros(2))
test('zero_mode',C.subs({k:3,m:0})*sp.Matrix([A,B])==sp.zeros(2,1))
test('real_mu_control',C.subs({k:3,B:0}).det()==0)
test('imaginary_mu_control',C.subs({k:5,A:0,m:0}).det()==0)
test('degree_one_excluded',C.subs({k:1,m:0}).det()==0)
test('gap',sp.simplify(sp.expand_complex(C[1,1]*sp.conjugate(C[1,1])-C[0,0]*sp.conjugate(C[0,0]))-4*(k-2)*A**2)==0)
# Direct complex monomial block rows. u+v*i*sqrt(3) encoded by [u,v].
# Scale the bracket by 6 so that the matrix has integer entries.
def mul(u,v): return sp.Matrix([[u,-3*v],[v,u]])
mu=mul(-3,-4)
conj=sp.diag(1,-1)
def blocksum(M,i,j,T):
    for a in range(2):
        for b in range(2):
            M[2*i+a,2*j+b]+=T[a,b]
def alpha(a,b): return mul(-3*(a+b-2),-4*(a-2-b))
def rank_mod(M):
    # A nonzero minor modulo the prime is also nonzero over Q.
    return sp.polys.matrices.DomainMatrix.from_Matrix(M).convert_to(sp.GF(1000003)).rank()
table=[]
for n in range(2,65):
    M=sp.zeros(2*(n+3),2*(n+1))
    for a in range(n+1):
        b=n-a
        blocksum(M,a+1,a,alpha(a,b))
        blocksum(M,b+2,a,-mu*conj)
    L=sp.zeros(4+int(n==3),2*(n+3))
    blocksum(L,0,0,sp.eye(2))
    blocksum(L,1,1,conj*mu*conj)
    blocksum(L,1,n+2,alpha(0,n)*conj)
    if n==3:
        L[4,6]=1
        gen=sp.zeros(8,1)
        gen[4],gen[5]=-3,-4
        test('cubic_kernel',M*gen==sp.zeros(12,1))
    rank=rank_mod(M)
    test(str(n)+'_annihilator',L*M==sp.zeros(L.rows,M.cols))
    test(str(n)+'_rank',rank==M.cols-int(n==3) and rank_mod(L)==L.rows and rank+L.rows==M.rows)
    test(str(n)+'_edge',M[2*(n+2):,0:2]==-mu*conj)
    gap2=sp.Rational(1) if n==3 else sp.Rational((n-3)**2,4)+(1-n%2)*sp.Rational(4,3)
    table.append(dict(k=n,rank=rank,nullity=M.cols-rank,codimension=L.rows,gap_squared=str(gap2)))
print(json.dumps(dict(count=len(checks),checks=checks,replays=replays,table=table),indent=2))
