"""SESSION OPEN 3c diagnostic. Python 3 + SymPy. Run from repository root."""
from pathlib import Path
import ast, hashlib, json
import sympy as s

path = Path('upload/corpus-originals-20261123/spiral_phase_fit.py')
data = path.read_bytes()
digest = hashlib.sha256(data).hexdigest()
checks = {}
def test(name, ok):
    if not ok:
        raise ArithmeticError(name)
    checks[name] = True
test('historical pin',digest=='c431c851ba81f37ffc3a37ad28d5ead216fdcd3beed5b6c29907a37f423e6b90')
tree = ast.parse(data)
calls = [n for n in ast.walk(tree) if isinstance(n,ast.Call) and isinstance(n.func,ast.Name)
         and n.func.id == 'fit_phase']
test('phase inputs',sorted(ast.unparse(c.args[1]) for c in calls)==['q_model_vals','qm2'])
models={ast.unparse(n.targets[0]):ast.unparse(n.value) for n in ast.walk(tree) if isinstance(n,ast.Assign)}
for name in ['q_model_vals','qm2']:
    test(name+' one harmonic',models[name].count('math.cos(')==1 and 'tau * math.log(' in models[name])
phase = next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='fit_phase')
assign = {ast.unparse(n.targets[0]):ast.unparse(n.value) for n in ast.walk(phase) if isinstance(n,ast.Assign)}
test('model slice',assign['qm']=='q_model_vals[:-1]')
test('RHS uses model','tau * qm[i]' in assign['rhs'])
test('quadratic uses model','qm[i] ** 2' in assign['X1'])

# Real Fourier coordinates ordered cos(t), sin(t), cos(3t), sin(3t).
a=s.sqrt(3)
tau=2*a/3
D=s.Matrix([-s.Rational(5,6),a/6,s.Rational(1,12),-a/12])
L=s.Matrix([-a/8,-s.Rational(7,24),5*a/48,-s.Rational(11,48)])
# Derive both from the quadratic chart on the unit circle, using a Laurent variable.
z=s.Symbol('z')
h2=-(1+s.I*a)*z**2/12-s.Rational(1,3)+(1-s.I*a)*z**(-2)/24
w=h2/z
wc=s.conjugate(w).subs(s.conjugate(z),1/z)
def series(v):
    return sum(v[i]*(z**k+z**(-k))/2+v[i+1]*(z**k-z**(-k))/(2*s.I)
               for i,k in [(0,1),(2,3)])
p=(w-wc)/(2*s.I)
test('D3 from h2',s.expand(w+wc-series(D))==0)
test('L from angular derivative',s.expand(-p/2-tau*s.I*z*s.diff(p,z)-series(L))==0)
out={}
for name,v,expected in [('radial',D,[s.Rational(7,9),s.Rational(1,36)]),
                        ('measured_Q',L+tau*D,[s.Rational(7212,72**2),s.Rational(4836,144**2)]),
                        ('bare_L_before_model_first_harmonic',L,[s.Rational(19,144),s.Rational(49,576)])]:
    squares=[s.simplify(v[i]**2+v[i+1]**2) for i in [0,2]]
    test(name+' squared amplitudes',squares==expected)
    remainder=s.expand(series(v)-series(s.Matrix([v[0],v[1],0,0])))
    mse=s.expand(remainder**2).coeff(z,0)
    test(name+' mean square',s.simplify(mse-squares[1]/2)==0)
    out[name]=dict(squares=list(map(str,squares)),omitted_rms=str(s.sqrt(mse)))
test('observables differ',out['measured_Q']['squares'][1]!=out['bare_L_before_model_first_harmonic']['squares'][1])
print(json.dumps(dict(sha256=digest,checks=checks,profiles=out),indent=2))
