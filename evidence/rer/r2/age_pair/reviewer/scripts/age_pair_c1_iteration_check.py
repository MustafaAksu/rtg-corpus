# Reviewer check of the parent-only successor separation on the full class-C1 map (flat kappa=1).
import sys; import os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import r2_class_c1_check as R
from mpmath import mp, mpf, mpc, sqrt, conj, re
mp.dps = 60; r3 = sqrt(3); b = R.b
for (nn, mm) in [(1, 0), (2, 0), (3, 1)]:
    for zp0 in (mpc('0.5','0.4'), mpc('-0.7','0.2')):
        def g(e, nn=nn, mm=mm, zp0=zp0):
            z = e*zp0; Q = abs(z)**2
            sn, _ = R.modal(R.F(R.state(z, R.Ck(z, nn)))); sm, _ = R.modal(R.F(R.state(z, R.Ck(z, mm))))
            return (sn - sm)/(Q**4*z), (abs(sn)**2 - abs(sm)**2)/Q**5
        e1 = mpf('2e-3'); a1, q1 = g(e1); a2, q2 = g(2*e1)
        K = (4*a1 - a2)/3; dQ = (4*q1 - q2)/3      # remove O(|z|^2) relative correction
        Kc = (nn-mm)*b**2*(-mpf(7)/9 - 1j*r3/3); dQc = -mpf(14)/9*(nn-mm)*b**2
        print(f'(n,m)=({nn},{mm}) K={complex(K):.10f} claim {complex(Kc):.10f} | dQ+/Q^5={float(dQ):.10f} claim {float(dQc):.10f}')
