# DYAD-OPEN20-AN-3CB-1 r3 — uniform bounds and cover review delta

**Reviewer:** GPTDYADREV01. **Date:** 2026-12-04. **Status:** SESSION / scoped post-seal review delta. CORRECTION REQUIRED; HOLD production/replay.

## 1. Scope and source identity

Continuation of partial seal 84cdae02e91f75b4a8046006d8cf043c1c3a280a and proof-interface delta bab3adc000e5c06b417e98ba622817ed14c45839, PR #455. Review target remains r3 at bb0ed70e7d04d98dd6c87916a3a208593e0e474a, governing dyad-v6.4.24. Permitted-input manifest #454 / a918db81472939d93cd2bedba9177144ade86f79. The r4 candidate has not been supplied; LOG 00020 says owner preparation is separate and pending. No new blind-review claim is made. Earlier scoped findings B1–B3 and C1 retain their recorded dispositions.

Read at the frozen source:
- records/dyad/DYAD_OPEN20_AN_STAGE3C_A_PROOF_RECORD.md, blob 7f17f2451666413e8db2089cf945855567fa08d9, lines 148–172, 202–215 (Zone II, Zone I, rounding).
- evidence/dyad/scripts/dyad_open20_an_stage3c_lib.py, blob 0380d44e986b87a6e5f4b65084e23a65b980686d, lines 558–679, 812–891, 916–1041, 1371–1386.
- evidence/dyad/scripts/dyad_open20_an_stage3c_w3_zone2.py, blob 9469182255295ffad2047e1749476ece97c5b91e, lines 27–100.
- evidence/dyad/scripts/dyad_open20_an_stage3c_w4_zone1.py, blob 77e96af29e91570236ccb3dcd4535ce0eac7d0ae, lines 41–88.
- evidence/dyad/scripts/dyad_open20_an_stage3c_w7_branch.py, blob c7b6f061d7a3ba921fe3d6aca7420ba302430cbe, lines 19–92.
- Permitted raw observations only: evidence/dyad/open20-an/stage3c-a/w3_zone2_F.json (blob c7a686a2d332b26d3fef934f463b47e48ce34ec6) and w3_zone2_G.json (blob 92b054a04c6fe2971425a3f318938d10a81e45fa), geometry parameters and subdivision counts only.

Executed independent rational geometry arithmetic (Python 3.13.5, standard library), no RTG package imports. No numerical dynamics, selftest, production, replay or whole-domain evaluation executed. No r3 source altered. Source-level algebra below is conditional on valid enclosures, not evidence that the actual margins are positive.

## 2. B4 — CORRECTION REQUIRED: maximum-depth rectangle coverage is not implied by the stated margin

The proof record §§6,10 and piece_disc docstring use a relative enlargement 1e-12 of both log-polar half-sides to justify overlap of rounded rectangles and their subdivisions. piece_disc checks that its actual radius covers this enlarged float rectangle; that local check does not itself verify the tiling of the intended exact domain. W3 and W7 SRC permit depth 5. Their initial radial grid has ns=125 and hs=(log(0.60)-log(0.05))/(2*125); subdivision replaces (s,h) by (fl(s-h/2),h/2) and (fl(s+h/2),h/2).

[ALG/EV-INDEP] For a host reproducing those binary64 operations, the following two adjacent depth-5 radial cells have centres and common half-width:
- left s = -0x1.7f2ce86be53eap+1;
- right s = -0x1.7f188d31cbd26p+1;
- h = 0x1.45b3a196c2768p-12.

Interpreting these binary floats as exact rationals, with q=1+1/10^12, the difference between the right cell's left endpoint and the left cell's right endpoint is exactly

    (s_right - q*h) - (s_left + q*h)
    = 14154884325943 / 230584300921369395200000000000 > 0.

Its size is about 6.138702535e-17. This is a counterexample to the stated rectangle-overlap justification at an allowed depth. In the full one-dimensional depth-5 radial partition on this host there are 352 positive gaps. The angular grids on this host have no adjacent gaps, but that alone would not prove inclusion of ideal cells. The actual complex discs may cover more than the enlarged rectangles; no point of the actual disc union has been shown uncovered. No claim that an actual developmental certificate failed is made.

A stronger check bounds exact log(0.05), log(0.60), log(0.47) and pi by rational intervals (atanh series and Machin identity). For each ideal one-dimensional cell, at every allowed depth, verify its two exact endpoints lie inside the enlarged actual float interval. This also handles adaptive mixed-depth leaves: each ideal leaf in the binary split tree is covered individually and the ideal leaves partition the target domain. For 2D use both independent coordinate checks.

Local results (minimum certified lower estimate of ideal-cell endpoint slack, in log-polar units; decimal values below are displays only; all decisions used exact fractions):
| Geometry | Depth | 1e-12 margin | 1e-10 margin |
|---|---:|---:|---:|
| W3 radial | 0 | +9.310e-15 | +9.933e-13 |
| W3 radial | 1 | +4.322e-15 | +4.963e-13 |
| W3 radial | 2 | +1.792e-15 | +2.478e-13 |
| W3 radial | 3 | +5.168e-16 | +1.235e-13 |
| W3 radial | 4 | -1.635e-16 | +6.134e-14 |
| W3 radial | 5 | -5.769e-16 | +3.017e-14 |
| W3 F angular | 5 | +5.100e-17 | +3.081e-14 |
| W3 G angular | 5 | -2.430e-16 | +3.062e-14 |
| W7 INJ radial | 0 | +9.432e-15 | +9.910e-13 |
| W7 INJ angular | 0 | +9.725e-15 | +9.974e-13 |

The 1e-10 margin passes the exact ideal-cell test at every depth 0..5 on this host. This is NOT a statement that the current r3 disc radii already cover that larger rectangle; the radius bound must be checked against the actual ideal cell or new margin. Raw W3 records show maximum actual depth 3 (F) and 2 (G), within the positive-margin range on this host. The local calculation therefore provides a possible retrospective geometry argument for these shallow trees IF the original engine's float parameters are verified, but does not independently replay or certify their actual numerical geometry.

**Required r4 correction or equivalent discharge:** machine-check the ideal exact global cell at each accepted leaf, not just a nominal relative margin. Carry exact indices or exact rational fractions of the original radial and angular endpoints through the tree. Enclose the maximum log-polar distance to the chosen centre from the exact endpoints, and assert actual disc inclusion in ball arithmetic, or verify each ideal rectangle is inside the enlarged float rectangle checked by piece_disc. A failed inclusion must subdivide with correct ideal indices or reject; no missing leaf or skipped region may be accepted. Apply to W3 F/G, W7 SRC and W7 INJ, with exact domain constants shared. Prefer a leaf/geometry identity digest for W3 G versus W7 SRC rather than relying solely on equality of aggregate counts. A larger margin (e.g. 1e-10) is acceptable only with a checked covering implication in the actual execution environment. Alternatively bound the permitted depth with a validated covering lemma; do not silently remove unresolved cells. Include the exact witness above as a negative control of the geometry predicate. This is a general proof-to-gate gap for the declared depth cap, not an actual wrong numerical orbit or disjoint-disc refutation.

## 3. Zone I reduction — CONDITIONAL PASS at algebraic interface

Notation: let v=|x|^3, t=X^3, a=Re(alpha), q3=3, let f,h denote the positive wedge factors first,second, and let P=|(1+g)^alpha|. All constants are those of zone1_check. Require valid uniform series/remainder bounds, fixed wall identity (B2), positive denominators, and gm<1, gam<1, ghat<1 whenever used. The small-log conditions and chart transport must be satisfied. No numerical claim about these prerequisites is issued. Making these scalar domains explicit checked preconditions is useful fail-closed hardening.

[ALG] From |tau|>=tlo/v, f,h<=Tc/v and f+h>=pre/v+1 with f>=1,h>=cj>=1 and pre>=cj*t, use (f-1)(h-1)>=0 to get f*h>=f+h-1>=pre/v. Thus R<=epsilon |c|^a exp(-Im(alpha)arg(xi)) |x|^(a+9)/pre^3 and a+9=69/19>0. The lower bound R>=epsilon |c|^a exp(-Im(alpha)arg(xi)) |x|^(a+18)/Tc^6 follows by f,h<=Tc/v. This confirms the uniform Rmax mechanism and the exponent of e_over: 42-(a+18)-3=21-a. Source and target must satisfy the wedge conditions whenever these R bounds are used.

[ALG] The one-step jet formulas follow by expanding Z^(-2) through d^2. In particular with beta=2+alpha and E=x^42 ET44/(1+g)^2,
mu0*(1+g)^(-alpha)=(1+x^3 M3)(1+g)^(-beta)-2*x^45*ET44*Q4*(1+g)^(-3-alpha).
Writing H=M3-beta*G0=h0+x H1(x) and using the binomial majorant and convex scaling from the proof record gives
|mu0/P| in [1-lam*v,1+lam*v] (equivalently ||mu0|/P-1|<=lam*v),
where the last term of lam contains X^42 after division by v. P>=P_lo=(1-gm)^|alpha| follows from |log(1+g)|<=-log(1-|g|).
The c2 coefficient formula yields |c2|<=C2b*v. The normalized defect/nonlinear sum is bounded by
|E|/R+|c2|R+M3c*v*R^2 <= e1*v.
With gt-g=x^3 B, |B|<=bm, write 1+gt=(1+g)(1+gamma); the uniform bound on |gamma| yields
|| (1+gamma)^alpha |-1|<=nu1*v
by the logarithm estimate |log(1+gamma)|<=|gamma|/(1-|gamma|) and convex scaling. These are inequalities in the exact variables, not finite point tests.

[THM, conditional] F-side: A1 implies f'/f>=1+dre*v/Tc, h'/h>=1. Let w=3dre/Tc>0. The ratio R'/R is bounded above by
P(1+nu1*v)/(1+dre*v/Tc)^3
<=P[1-(w-w^2*t-nu1)*v],
using (1+u)^-3<=1/(1+3u)<=1-3u+9u^2 and the fact that multiplying the exact decreasing factor by nu1*v adds at most nu1*v. Thus the checked margin w(1-wt)-lam-e1/P_lo-nu1>0 implies B uniformly for every v>0.

[THM, conditional] G-side: for the actual source/target pair satisfying the inverse lemma and A1/A2, the forward source-to-target increment yields f/f'>=1+dre*|x'|^3/Tc, h/h'>=1. Since |x'|>= (1-ghat)|x|, w=3dre*(1-ghat)^3/Tc is a valid gain coefficient and
R'/R >= P(1-nu1*v)(1+w*v)
>=P[1+(w-nu1*(1+t*w))*v].
The margin w-lam-e1/P_lo-nu1*(1+t*w)>0 implies the required forward contraction B_fwd at the inverse-image pairs with |d|<=R(x). The bound suffices for the boundary contraposition; no claim is needed about arbitrary source points whose images are outside the target wedge.

[THM, conditional] Zone-I inverse lemma: target x' with R'=R(x'); source disc centred at x' of radius r=2|x'|^4 Gb, fibre radius rho=2R'. The inv_disc gate bounds the source modulus by X using |x|<=kk|x'|, kk=1+2t Gb. On that disc |E|/R'<=kk^42*t*e_over, because the E upper bound is at source |x| and the R lower bound at target |x'|. Also |c2|<=C2b*t and |r|<=M3c*t*rho^3. Dividing the fibre Rouché inequality by R' yields the displayed inv_i margin with terms 4C2b*t*Rmax and 8M3c*t*Rmax^2. For the base inequality divide by |x'|^4, bound b0(x')-x' by Gb*|x'|^4 and the perturbation by kk^4*bm*|x'|^4; then 2Gb(1-Lc)-Gb-kk^4*bm>0 gives inv_ii. Lc bounds sup|b0'-1| on the source disc. These implications are correct for the declared positive scalar bounds; the actual inequalities remain unverified in a certificate run.

## 4. Zone II status/ratio and remainder interface

[ALG] With exact fixed walls and a proved cover, out and pass statuses justify the guard and one-step hypotheses on their covered points. The ratio bounds for F follow by monotonicity of the two decreasing wedge-factor powers. For G, target R bounds and forward increment give ratio_lo<=R(target)/R(source)<=ratio_hi at actual inverse-image pairs. This justifies RS_lo and RS_hi and the boundary test used in §5 of the proof record. Interpret the proof's broader wording about the source disc only within this target/source correspondence; no global source-to-target assertion is needed outside the target wedge. The A2 and guard bounds place the image base in its chart before applying principal-log difference identities. B2, B3 and B4 remain distinct prerequisites.

[ALG] The scalar Taylor remainder propagation in d_remainder_constants is consistent: the composition remainder of phi_N uses the third derivative and the quadratic cross-term bound; Z^(-2) uses the geometric derivative tail theta^3(4-3theta)/(1-theta)^2; multiplying numerator and inverse-series jets leaves the degree-3/4 cross terms plus both remainders and their product, matching BPhi. The prior structural proof and maximum modulus argument remove both x and d divisors. This checks the algebraic structure of those uniform bounds, not the actual circle/torus enclosures, library implementation behavior on the run host, or computed constants.

## 5. Reproducible exact geometry check (executed independently)

The following standalone code records the actual test. It uses no source-package code or data outputs. Geometry formulae reproduced from W3/W7, fixed decimal mathematical endpoints; Python 3.13.5 on the review host. Floats are evaluated by the host but all comparisons after conversion are rational. Decimal outputs are for orientation only.

```python
import math
from fractions import Fraction as Q
def log_bounds(x, N=400):
    z=(x-1)/(x+1); a=abs(z)
    s=2*sum((z**(2*k+1)/Q(2*k+1) for k in range(N)),Q(0))
    e=2*a**(2*N+1)/(Q(2*N+1)*(1-a*a))
    return s-e,s+e
def atan_bounds(z,N=80):
    s=sum(((-1)**k*z**(2*k+1)/Q(2*k+1) for k in range(N)),Q(0))
    e=z**(2*N+1)/Q(2*N+1)
    return s-e,s+e
p,q=atan_bounds(Q(1,5)),atan_bounds(Q(1,239))
pi=(16*p[0]-4*q[1],16*p[1]-4*q[0])
S=10**30
def compact(b):
    l,u=b
    return Q(l*S//1,S),Q(-((-u*S)//1),S)
pi=compact(pi)
def scale(b,x):return compact(tuple(sorted((b[0]*x,b[1]*x))))
L={x:compact(log_bounds(Q(x))) for x in ('0.05','0.60','0.47')}
rows=[
 ('W3 radial',math.log(.05),math.log(.60),L['0.05'],L['0.60'],5),
 ('W3 F angular',-.20*math.pi,.30*math.pi,scale(pi,Q('-.20')),scale(pi,Q('.30')),5),
 ('W3 G angular',.03*math.pi,.50*math.pi,scale(pi,Q('.03')),scale(pi,Q('.50')),5),
 ('W7 INJ radial',math.log(.05),math.log(.47),L['0.05'],L['0.47'],0),
 ('W7 INJ angular',.03*math.pi,.50*math.pi,scale(pi,Q('.03')),scale(pi,Q('.50')),0)]
for name,lo,hi,lo_b,hi_b,depth in rows:
    n=math.ceil((hi-lo)/.02); h=(hi-lo)/n/2
    a=[(lo+(2*i+1)*h,h) for i in range(n)]
    print(name,n,'cells, h=',h.hex())
    for lev in range(depth+1):
        n2=n*2**lev
        def at(i):
            v=Q(i,n2)
            return ((1-v)*lo_b[0]+v*hi_b[0],(1-v)*lo_b[1]+v*hi_b[1])
        margins=[]
        for extra in (Q(1,10**12),Q(1,10**10)):
            intervals=[(Q(c)-(1+extra)*Q(r),Q(c)+(1+extra)*Q(r)) for c,r in a]
            m=min(min(at(i)[0]-l,u-at(i+1)[1]) for i,(l,u) in enumerate(intervals))
            margin=min(intervals[i][1]-intervals[i+1][0] for i in range(n2-1))
            gaps=sum(intervals[i][1]<intervals[i+1][0] for i in range(n2-1))
            margins.append((float(m),gaps,float(margin)))
            if extra==Q(1,10**12) and gaps:
                i=next(i for i in range(n2-1) if intervals[i][1]<intervals[i+1][0])
                gap=intervals[i+1][0]-intervals[i][1]
                print('first gap witness',i,a[i][0].hex(),a[i+1][0].hex(),a[i][1].hex(),gap)
            if extra==Q(1,10**10): assert m>0
        print('depth=',lev,'ideal slack, gaps, adjacent overlap:',margins)
        a=[(c+s*r/2,r/2) for c,r in a for s in (-1,1)]
```

## 6. Disposition

B4 correction or equivalent checked covering discharge is added to B1/B2/B3 and C1. Zone I scalar reduction, Zone II ratio interface and remainder algebra are conditionally accepted at the stated scope; no numerical discharge of the actual enclosure predicates is claimed. Await immutable r4 candidate with corrections and coverage evidence. HOLD production/replay. No canonical scientific claim, DSN status, merge or adoption.
