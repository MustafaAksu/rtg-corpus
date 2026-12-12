# DYAD-OPEN20-AN-3CB-1 r3 — proof-interface review delta

**Reviewer:** GPTDYADREV01. **Date:** 2026-12-04. **Status:** SESSION / scoped review delta; CORRECTION REQUIRED; HOLD production/replay.

## 1. Scope, custody and input boundary

Continuation of the sealed partial review at commit 84cdae02e91f75b4a8046006d8cf043c1c3a280a (PR #455, LOG 00016). Review target remains frozen source bb0ed70e7d04d98dd6c87916a3a208593e0e474a, governing dyad-v6.4.24. The 18-file manifest was previously independently hash-verified. No source was modified and no package selftest, production, or replay was run.

Owner supplied the permitted-input manifest at a918db81472939d93cd2bedba9177144ade86f79, blob c1befa84aa1b7123c2779596555415ed3e7036d7, PR #454, LOG 00017. The subsequent owner response to B1/B2 (LOG 00018) was read after the first seal. This is a post-seal reconciliation and additional independent mathematical/source audit, not a new fully blind review. Earlier excluded review threads and LIT inference/assessment files were not opened. The manifest's designated permitted mathematical ranges and the adopted DSN were used; source records sometimes contain incidental review references. No new PI authority is inferred from those sources.

Inspected:
- DYAD_OPEN20_AN_STAGE3C_A_PROOF_RECORD.md, blob 7f17f2451666413e8db2089cf945855567fa08d9, permitted lines 1–114, 116–177, 179–215, 217–225, 227–292.
- DYAD_OPEN20_AN_STAGE3B_DESIGN.md, blob 3d3c7e8c13be8c290330159e4b1dc2557e4328b6, lines 8–158; DYAD_OPEN20_AN_SECTORIAL_PILOT_DESIGN.md, blob 67f0909507312da7f31e1b56c5ea6564f722b5c1, lines 19–150; DYAD_OPEN20_AN_STAGE3C_A_HANDOVER.md, blob 58dea082c8396b4e0cc65297a5f0be3f04d111a3, lines 104–134.
- dyad_open20_an_stage3c_lib.py, blob 0380d44e986b87a6e5f4b65084e23a65b980686d, lines 430–438, 756–799, 1088–1165, 1270–1386, together with the previously inspected inverse, enclosure and zone routines; dyad_open20_an_stage3c_w6_legs.py, blob 0daea735ee2e4dfd1e709554d11e5cf76dcce2f7, lines 65–107; dyad_open20_an_stage3c_w7_branch.py, blob c7b6f061d7a3ba921fe3d6aca7420ba302430cbe, lines 40–124. The proof record's wall check source dyad_open20_an_wall_constants_check.py, blob 9fdcb8a179e7e09620e7b1c28f54101b93192d56, was inspected for its declared identity test, not executed. This last file is outside the 18-file manifest.
- Adopted DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3, OPEN 20, lines 258–270.
- Literature source read directly through the permitted route: L. López-Hernanz, *Summable formal invariant curves of diffeomorphisms*, ETDS 32 (2012), 211–221, DOI 10.1017/S0143385710000805; rtg-lit main 3be03768c0996b7515cd46fd05fec722f2ba1dd8, source lopezhernanz2012-summable-curves, version vor, transcription blob dced10289d11516afc185d2661a47faf4f4e8d44, lines 40–100, 130–280, 337–395, 480–520. Bibliographic metadata/source.yaml read. Source is restricted for copying but citable; no PDF or transcription redistributed. The source's relevant statements and their applicability were checked; the complete external proofs and their cited auxiliary literature were not independently reproduced.

## 2. B1/B2 reconciliation

B1 (production-mode W3/W4 dependency hash) remains CORRECTION REQUIRED. The owner concurs; proposed r4 is not yet a reviewed immutable correction.

B2: **definition-level objection withdrawn, implementation identity obligation retained.** Proof record §1 explicitly fixes exact dyadics
c0 = 1086324957910094173414457875632740785514726345335 * 2^(-158),
c1 = 389963341406742017386679541510573444277057039337 * 2^(-156).
The earlier rational countermodel concerned a different definition, with the exact threshold strictly inside the interval. Under the governing definition second > c_j and cw.upper() = c_j, max(second.lower(),cw.upper()) is a valid lower bound. The out-test second <= cw is conservative when cw.upper() = c_j. Zone I uses the same fixed threshold. The library docstring's former v_j = second(xi*) - 0.15 must not override this definition. The source of the wall-check script tests exact endpoint reproduction under the engine profile, but that check is not a gate of the frozen r3 driver; I have not independently executed it.

Require r4 to bind the actual exact threshold used by all positive production/replay engine jobs to the two recorded dyadics, fail closed on mismatch, and record the identity. Separate intentional mutated-control profiles and the seed's 200-bit profile from the positive engine identity. For the seed it suffices to establish its chosen H above the two exact walls; no claim that its own cw endpoint is identical is needed. A direct use of fixed exact wall objects, keeping the design v_j ball separately for epsilon normalization, is an alternative. No current numerical under-enclosure is alleged. B2 remains pending only as identity/implementation hardening.

## 3. Exact normalization and L1/L3 applicability

[ALG] Independent weighted composition to weight 7 over Q(i sqrt(3)), followed by substitution into Q(i sqrt(3))[a]/(P(a)), establishes
b1 = (1-J)(1/108-a/6),
b2 = 199/19845 + 2603 J/476280 + (-23/216+J/216)a,
J = i sqrt(3).
The defect with phi=a*x^2+b1*x^3+b2*x^4 has all coefficients through degree 7 equal to zero modulo P. Nonzero b2 at both quadratic roots: b2=0 would force a=4859/55860+1847 J/33516, at which P=-145969/11940075+2217533 J/143280900 !=0. This computation uses neither stage-1 nor r3 package code. The exact-algebra checker below was executed with SymPy; result EXACT_NORMALIZATION_PASS.

[ALG] Before horizontal scaling, write w=x^2(a+y). The weighted structure gives x'=x+x^4(ell+mu*y)+O(x^5) and y'=y+x^3 P(a+y)+O(x^4), with ell=C40+mu*a !=0. At a root, P'(a)=alpha*ell, alpha=-102/19-16J/19. Set Y=y-b1*x and xi=c*x, c^3=-ell. Formal invariance and the verified b1 remove the pure order-4 vertical forcing; the resulting analytic germ H is
H1=xi-xi^4+O(xi^4 Y,xi^5);
H2=Y-alpha xi^3 Y+O(xi^3 Y^2,xi^4 Y)+xi^5 psi(xi).
Its formal graph is Y=(b2/c^2)xi^2+O(xi^3), so m=2, k=3 and psi(0)=(alpha-2)b2/c^2 !=0 by the order-5 graph equation. This supplies all required divisibility, not merely a total-degree truncation. For H^(-1), the leading displacement changes sign; setting tilde_xi=rho*xi with rho^3=-1 restores the displayed form, with unchanged alpha and m. Pull the inverse chart back before comparing values.

[THM] Briot–Bouquet generator condition follows formally: for the substitution operator H*, Delta=H*-id raises xi-adic order by at least 3, since Delta(xi) is divisible by xi^4 and Delta(Y) by xi^3. The logarithm has the same leading terms and divisibilities as the displacement. Its horizontal coefficient has lambda=-1 and the vertical linear coefficient mu_v=-alpha; beta=0. Thus mu_v/lambda=alpha is not a positive rational; m=2>1+Re(alpha) as required. The same applies to the rotated inverse. No isolated fixed-point assumption of the global Camacho–Sad theorem is needed for this local Briot–Bouquet application.

[THM, source-conditional] L1: Theorem 4.2(1)–(2) and Theorem 5.1 of the cited article apply to these normalized germs, giving the relevant sectorial graphs and asymptotic expansion of their unique formal Briot–Bouquet graph. Theorem 5.1 supplies the finite-order remainder on closed angular subsectors; for the N=40 truncation in the common chart the remainder in d is order 39. The straight sectors of D7 are contained in the actual curved petals: in the cubic variable, choosing the center angle nearest to the point's angle gives an angular discrepancy at most 3pi/8, so the strict radial bound 2 delta cos(3pi/8) gives membership. With a smaller radial cutoff the whole closed angular interval is interior in the curved petal. No claim is made that the straight sectors themselves are forward invariant. Combined with the independently derived tube lower bound, |d|/R=O(r^(501/19)) tends to zero. This supplies the literature interface of Q1–Q2 at source-statement/application scope, not an external proof replay.

[THM, source-conditional] L3: Theorem 4.2(3) is a uniqueness statement for parabolic curves in the specified class, not for arbitrary invariant graphs. A convergent normalized formal graph S=O(xi^2) has |S|<=|xi| and |S'|<=1 on sufficiently small petals. Germ invariance gives the exact graph equation there. The proof of Theorem 4.2 explicitly supplies forward invariance and convergence of the scalar base dynamics on sufficiently small curved domains for functions of this class (and Theorem 3.1 applies to the analytic scalar germ of S). Hence the restricted graph of S satisfies the parabolic-curve premise, including stability, continuity at 0 and injectivity by graph parameterization. The argument applies independently to the rotated inverse, with common raw-chart transport. No need to impose invariance on a straight sector. The source's existential radii suffice; no numeric radius is inferred.

L1/L3 interface: ACCEPT SCOPED, conditional on the published results, with the theorem hypotheses and normalized map correspondence checked. Source proof fidelity is not a new theorem-grade RTG import; no adjudication of external auxiliary proofs or LIT inference assessments. This updates the former UNVERIFIED source-access limitation only.

## 4. Conditional proof-chain checks and new B3

[THM, conditional] The local inverse lemma and the reference-point gluing argument of §§4.1–4.3 are valid if the stated polydisc inequalities, INJ, SRC and SRC1 hold. For a common target base x', b0 has a unique root in the convex sector S1 because sup|b0'-1|<1 there. Local branches whose source discs are contained in S1 share the reference point (x0,0) and its target fibre value E(x0). The strict E bound locates the latter inside the full fibre; on that connected fibre, the equality set of the two continuous local inverse maps is closed and open by local uniqueness. At any fibre point the inverse lemma yields a holomorphic germ. Finite Zone II pieces and continuous Zone I source discs with strict inequalities allow these germs to patch locally across seams: exclude pieces not meeting the point, shrink to the common local inverse germ for pieces that do, and use continuity of the Zone I source sets. This proves the local analyticity needed for the graph transform, conditional on the cover and branch premises. No validated INJ/SRC/SRC1 production result is asserted.

[THM, conditional] The F-side Rouché step in §5 is correct. The G-side boundary inequality is correctly obtained by contraposition of B_fwd at the inverse image of a fibre-boundary point. The reference point ensures existence of a zero; INJ and local simplicity of the base equation give exactly one simple zero. Rouché transfers the count to the new graph equation. A simple interior zero persists holomorphically as the base varies; on the old seed domain it equals the old graph by uniqueness. A finite descending sequence of levels with spacing <=sigma reaches the full domain. Invariance follows because every image base lies in the preceding, higher-level domain. This is uniqueness of continuation of the selected seed, not uniqueness of every invariant graph in the tube. For Q3 on the inverse side, the two inverse images agree near the origin by injectivity of the raw germ; the seed estimate and R1=O(r^(69/19)) imply convergence of both raw preimages to 0 as the level grows. This argument is sound conditional on the global tube/branch premises.

**B3 — CORRECTION REQUIRED (initial inverse-leg branch identity).** Proof record §4.3 explicitly requires the source disc of each local inverse used on the G leg to lie in the INJ sector S1, or an equivalent verified reference-point identification. The full_fibre option ensures only the target-fibre radius premise. In stage3c_lib.py, leg_G lines 1342ff, the first inv0 returns (c,r,rho), assigns X[k+1]=(c,arb(r)), and immediately tightens D[k+1] using the a-priori tube bound. The following inner sweep may replace X[k+1] with a different smaller disc using _base_back; all later sweeps can also replace it. The LEGG gate in stage3c_w6_legs.py lines 79–94 checks only the returned, final X discs. It does not check the original inv0 source disc before the induction assumes its branch. The W7 SRC/SRC1 gates cover the separate zone-I/II source discs, not the independently searched leg_G discs. Local inverse uniqueness inside its own source polydisc alone does not identify that branch with G.

This is a proof-to-gate gap, not evidence that an actual leg picked a wrong branch. A final small-disc membership check cannot in general establish membership of an earlier, replaced disc. Required: on each first inv0 call, before using the tube a-priori bound or tightening, verify the entire original base disc (or rigorously locate its b0 reference root) in the exact INJ sector S1. Keep the existing full_fibre check. The original source polydisc and reference-point comparison must be recorded with a positive margin or an equivalent rigorous predicate. Then apply the §4.3 argument to identify its local branch with G on the actual target fibre; the enclosure induction is justified. Add a fail-closed regression that an inadmissible original source disc cannot be hidden by later tightening. A conservative square enclosure c+_disc0(r), transported by the fixed K.c, suffices if its sector membership passes; a sharper verified disc check is also acceptable. In r4 this may be an explicit additional gate or a checked subpredicate of LEGG with recorded coverage. No result or actual orbit is prejudged.

## 5. C1 — exact arc-angle wording

[ALG] The proof record §8 step 2 and §13(ii) state an exact limiting direction pi/6. With the fixed decimal A3, however, L=3*A3*c^3 is not exactly 1 and is not real. Since tau(ξ/c)=A3*c^3/ξ^3+O(ξ^-2)+O(log ξ), and tau=s-it along the arc, t*ξ(t)^3 tends to i*A3*c^3. On the chosen branch the limiting angle is pi/6+arg(L)/3, not exactly pi/6. The code's actual core check uses the rounded A3 and c and therefore need not be changed merely for this wording. An exact polynomial gcd test (below) verifies that L cannot be real at either root of P, and a high-precision diagnostic for the pilot gives arg(L)/3 approximately +7.738e-17 radians. The latter is NUM, not an interval certificate. The identity theorem requires only a continuous common arc approaching the origin, the two strict wedge inequalities, and eventual membership in the two seed domains. These follow from the half-line and Q1 when the certified arc premises hold. Replace the exact-angle claim by the corrected limit, or omit it from the P4 hypotheses as unused. Also use |w(t)|^2=s^2+t^2 to justify the implemented square-root threshold t_M; |w|>=t alone is not the appropriate proof for that threshold. These are statement corrections, not a numerical blocker if the actual arc gates pass.

## 6. P4 and remaining limits

[THM, conditional] Given the two analytic graphs identified with the sectorial curves near 0, the common continuous arc to 0, and a certified separation at the common base point, the contradiction with convergence follows from the scoped L3 interface and the identity theorem on a connected open neighbourhood of the arc. Compare both curves in one common coordinate; raw phi_j and normalized u_j are related by D9, not literally equal. The notation phi_j=u_j in §13 must be interpreted after this common-coordinate conversion. The half-line implies both second functionals tend to +infinity, giving eventual membership in the seed domains without any requirement of an exactly pi/6 limit. No certified point separation currently exists. The branch-exchange and log F consequence via P1-c-5 Lemma 5b-1 was not independently re-audited here. B-an and B-6 remain ACTIVE even conditional on divergence of log F.

Whole-domain zone-I reduction, complete zone-II cover/rounding correspondence, full numerical engine audit and corrected-candidate acceptance are not closed by this delta. No campaign, production/replay, certificate, or scientific adoption is authorized.

## 7. Reproducible independent checks

Executed as two Python snippets in the review environment (SymPy exact arithmetic; mpmath used only for the diagnostic angle). They are recorded inline to keep the repository evidence self-contained. No imports from the RTG package.

```python
import sympy as sp
from sympy import QQ
from sympy.polys.rings import ring
K=QQ.algebraic_field(sp.sqrt(-3)); J=K.from_sympy(sp.sqrt(-3)); R,z,w=ring('z,w',K); A,a=ring('a',K)
def Q(p,q=0): return K.convert(sp.Rational(p))+K.convert(sp.Rational(q))*J
def cut(p,n=7): return R.from_dict({m:v for m,v in p.items() if m[0]+2*m[1]<=n})
def ser(p,c):
    out,pw=R.zero,R.one
    for v in c:
        out+=pw*K.convert(v); pw=cut(pw*p)
    return cut(out)
om=Q('-1/2','1/2'); omb=Q('-1/2','-1/2')
e=(z-w)*K.quo(K.one,om-omb); r=z-om*e
for _ in range(6):
    sn=ser(e,[0,1,0,sp.Rational(-1,6),0,sp.Rational(1,120),0,sp.Rational(-1,5040)])
    ex=ser(r,[0]+[1/sp.factorial(k) for k in range(1,8)])
    r,e=r-sn,e+ex-sn
Fz,Fw=cut(r+om*e),cut(r+omb*e)
mu,mub=Q('-1/2','-2/3'),Q('-1/2','2/3')
C,D,H=Q('-1/16','7/144'),Q('1/3','-1/9'),Q('-61/2160','43/6480')
P=(mub-2*mu)*a*a+(D-2*C)*a+H
b1=(1-J)*(Q('1/108')-a*Q('1/6'))
b2=Q('199/19845','2603/476280')+Q('-23/216','1/216')*a
zero=A.zero; one=A.one
red=lambda p:A(p).rem(P)
def mul(u,v): return [red(sum((u[j]*v[k-j] for j in range(k+1)),zero)) for k in range(8)]
def power(u,k):
    o=[one]+[zero]*7
    for _ in range(k): o=mul(o,u)
    return o
x=[zero,one]+[zero]*6; phi=[zero,zero,a,b1,b2]+[zero]*3
def evalp(p):
    out=[zero]*8
    for (i,j),v in p.items():
        t=mul(power(x,i),power(phi,j))
        out=[red(u+v*b) for u,b in zip(out,t)]
    return out
Z,W=evalp(Fz),evalp(Fw); Z2,Z3,Z4=power(Z,2),power(Z,3),power(Z,4)
res=[red(W[k]-a*Z2[k]-b1*Z3[k]-b2*Z4[k]) for k in range(8)]
assert all(v==zero for v in res)
B0=Q('199/19845','2603/476280'); B1=Q('-23/216','1/216')
ar=K.quo(-B0,B1); val=(mub-2*mu)*ar*ar+(D-2*C)*ar+H
assert val!=K.zero
print([v.as_expr() for v in res], K.to_sympy(ar), K.to_sympy(val))
print('EXACT_NORMALIZATION_PASS')
```

```python
import sympy as s
import mpmath as mp
I=s.I; J=I*s.sqrt(3); q=s.Rational
mu=-q(1,2)-2*J/3; mub=s.conjugate(mu)
C=-q(1,16)+7*J/144; D=q(1,3)-J/9; H=-q(61,2160)+43*J/6480
A=mub-2*mu; B=D-2*C
A3=q('-3.32788058725899')+I*q('-0.681896765229739')
t=s.symbols('t',real=True); a=(-t/(3*A3)-C)/mu
p=s.expand_complex(s.expand(A*a*a+B*a+H)); r,i=p.as_real_imag()
g=s.gcd(s.Poly(s.expand(r),t,extension=s.sqrt(3)),s.Poly(s.expand(i),t,extension=s.sqrt(3)))
assert g.degree()==0
print('gcd Re(P), Im(P) =',g.monic().as_expr())
mp.mp.dps=80; j=mp.j*mp.sqrt(3)
mu=-mp.mpf(1)/2-2*j/3; mb=mp.conj(mu)
C=-mp.mpf(1)/16+7*j/144; D=mp.mpf(1)/3-j/9; H=-mp.mpf(61)/2160+43*j/6480
A=mb-2*mu; B=D-2*C
a=(-B-mp.sqrt(B**2-4*A*H))/(2*A); ell=C+mu*a
A3=mp.mpc('-3.32788058725899','-0.681896765229739'); L=-3*A3*ell
print('L-1 =',mp.nstr(L-1,45))
print('angle offset radians =',mp.nstr(mp.arg(L)/3,35))
```

Observed results: residue coefficients [0,0,0,0,0,0,0,0]; b2-zero root and P-value as in §3; EXACT_NORMALIZATION_PASS. Exact gcd 1. L-1 approximately -1.2405906989241435e-15 + 2.3213967671400823e-16 i; angle offset approximately 7.737989223800284e-17 radians. The exact gcd, not the numerical angle, establishes nonreality.

## 8. Disposition

B1: correction required; B2: mathematical definition reconciled, fixed-wall identity gate pending; B3: correction required, initial inverse branch not gated as written; C1: exact-angle/threshold and coordinate wording correction. L1/L3: scoped source/applicability check complete, no external proof replay. P4: implication conditional on the completed tube/branch/arc and certified separation premises. r4 not reviewed or authorized to run. Continue on the owner's immutable corrected candidate and the remaining uniform enclosure obligations. No merge, adoption or DSN status change.
