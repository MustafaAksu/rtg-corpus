# DYAD-OPEN20-AN-3CB-1 r3 — independent algebra addendum

Reviewer: GPTDYADREV01. Date: 2026-12-04. Status: SESSION / UNSEALED / PARTIAL. The prior partial review (SHA-256 `6c380bb6eb1e5180e5c9f9f87c913680f4c8fc3705cfe0e42cbc52dd261088b4`) and its B1/B2 disposition remain in force. This addendum establishes independent mathematics; no production/replay permission, package acceptance, scientific closure or adoption is asserted.

## 1. Pinned inputs and scope

Target: `bb0ed70e7d04d98dd6c87916a3a208593e0e474a`. Manifest SHA-256 `2553ea87400a09e225597c1b287b7cabadb3ec2838575ae0576e9dcb022d280f` (previously verified 18/18). Source paths relative to `evidence/dyad/scripts/`:

- `dyad_open20_an_stage3c_lib.py`, blob `0380d44e986b87a6e5f4b65084e23a65b980686d`: constants/recursion lines 50–165, jets 437–558, remainder construction 558–635, build engine and Zone I design 892–939, arc 1042–1165. Earlier scoped review includes `_piece_check` and `R_upper`.
- `dyad_open20_an_stage3c_w7_structure.py`, blob `c8c6387a40ef86065c373e3090b62a3d846de90d`: weighted structural targets and exact calculation, lines 25–124.
- `dyad_open20_an_seed_q1_check.py`, blob `dcacdbe42679d1ac56ea269b495e089a64cdf672`: explicit seed inequalities and diagnostic gate definitions, lines 1–200.

No earlier scientific review verdicts, mixed proof records or literature-dependent proofs were opened. Source comments mention prior reviews; this is not clean-room independence from the broader programme. No package script, selftest, production, replay or campaign was executed. Only the reviewer-written exact polynomial checker below was executed. Owner-supplied section manifest and authorized sealing branch remain absent in LOG as of observed head `831433d0c9f6968337354efd8efc1b5e11f55739`.

## 2. Exact weighted structure

[ALG] Put J=i sqrt(3), omega=(-1+J)/2, z=rho+omega eta, w=rho+conj(omega) eta, complexifying z,w independently. The independent computation composes six primitive steps directly in the quotient of Q(J)[z,w] by monomials of weight >5, with wt(z)=1 and wt(w)=2. This differs from the package's primitive-frame total-degree computation and subsequent change of variables. Both input coordinates have positive weight, so truncation after every operation is valid for this finite jet.

The exact result is

```
Fz = z + mu*z^2*w + C40*z^4
       + (-1/6-2J/9)*z^3*w + (-5/432-J/1296)*z^5 + O_wt(6)
Fw = w + mub*z*w^2 + D31*z^3*w + C50*z^5 + O_wt(6)
mu = -1/2-2J/3
mub = -1/2+2J/3
C40 = -1/16+7J/144
D31 = 1/3-J/9
C50 = -61/2160+43J/6480
```

This confirms the weighted S1–S3/S5 source structure and absence of the weight-4 `w^2` term in Fz. It is not a high-degree interval computation.

## 3. Formal recurrence and S4

[THM] For phi(x)=a*x^2+O(x^3), the coefficient of x^5 in D_phi=Fw(x,phi(x))-phi(Fz(x,phi(x))) is

```
P(a)=(mub-2mu)a^2+(D31-2C40)a+C50.
ell=C40+mu*a.
```

The discriminant is `1277/4320+281J/12960`, nonzero. At the only possible root of ell=0, a=-C40/mu=(1+J)/24, the polynomial evaluates to `-49/8640+307J/25920`, nonzero. Hence ell != 0 at either root of P.

For k>=3 put phi_b=phi+b*x^k. From the displayed weighted terms and the higher-weight remainders:

```
Fz(x,phi_b)-Fz(x,phi) = mu*b*x^(k+2)+O(x^(k+3))
Fw(x,phi_b)-Fw(x,phi) = b*x^k+(2*mub*a+D31)*b*x^(k+3)+O(x^(k+4))
phi(Fz(x,phi_b))-phi(Fz(x,phi)) = 2*a*mu*b*x^(k+3)+O(x^(k+4))
b*(Fz(x,phi_b))^k = b*x^k+k*ell*b*x^(k+3)+O(x^(k+4)).
```

Terms quadratic in the perturbation enter at order >=k+4 for k>=3; higher-weight monomials also contribute only at that order. Subtracting gives the defect change `ell*(kstar-k)*b*x^(k+3)+O(x^(k+4))`, since independently

```
kstar=-64/19-16J/19
D31=kstar*C40
2*(mub-mu)=kstar*mu.
```

A perturbation of order k+1 does not change the coefficient at k+3. This establishes the triangular dependence and recurrence `a_k=-R_k/(ell*(kstar-k))`. Since Im(kstar) !=0 and ell !=0, the formal sequence exists uniquely for each fixed quadratic root. No convergence or divergence follows from the recurrence alone.

For the polynomial phi_N made from the exact first N coefficients, D_phi_N=O(x^(N+4)). In particular N=40 gives a removable order-44 division (S4). The lifted deviation E at d=0 has order at least 42, wherever Z0/x is nonzero. This does not establish that the coefficient at degree 44 is nonzero for the pilot root, nor check the numerical coefficient balls a_2,...,a_40 against actual computed data.

[ALG] In the series notation of the library, `G0(0)=ell`, `Q4(0)=mu`, `M3(0)=2*(mub-mu)*a+D31=kstar*ell`, `P4(0)=0`, `S2(0)=mub`. With alpha=-102/19-16J/19, `2+alpha=kstar` exactly. Thus the leading cancellation of the normal multiplier after the power transport has the stated algebraic source.

## 4. Analytic remainder mechanism — conditional PASS

[THM] The primitive complexified map is entire, hence so is F. Let phi_N be the exact finite polynomial above, and set

```
Z(x,d)=Fz(x,phi_N(x)+x^2*d)=x+x^4 A(x,d),
W(x,d)=Fw(x,phi_N(x)+x^2*d)=phi_N(x)+x^2*d+x^5 B(x,d).
```

Weighted structure implies A,B are entire by division of the vanishing Taylor coefficients along x=0. Also `phi_N(Z)-phi_N(x)=x^5 C(x,d)` with C entire (polynomial difference quotient and phi_N of order 2). Wherever `1+x^3 A` is nonzero,

```
Phi(x,d)=(W-phi_N(Z))/Z^2=(d+x^3*(B-C))/(1+x^3*A)^2
Phi(x,d)-d=x^3*H(x,d)
```

with H holomorphic. Strict `theta=sup_|x|=X,|d|=rho |Z/x-1|<1` implies nonvanishing throughout the closed polydisc by the iterated maximum modulus principle, and on a neighbourhood by continuity. The remainders after the d^2 jets factor as `x^3*d^3*H3` (Phi) and `x^4*d^3*A3` (Z), with holomorphic quotients, including x=0 and d=0. Applying the iterated maximum modulus principle to those quotients yields exactly the torus normalization denominators X^3*rho^3 and X^4*rho^3 in `d_remainder_constants`.

The scalar tail in that code, sum_{n>=3}(n+1)*theta^n=theta^3*(4-3theta)/(1-theta)^2, follows from differentiating the geometric series. The analytic implication is sound conditional on rigorous bounds for the torus, correct Taylor-model propagation and theta<1. Those numerical hypotheses have not been independently evaluated. In particular this argument does not discharge B2 in the separate fibre-radius bounds.

[ALG] Principal-log compatibility for exact endpoints in the declared chart: arg(c) in (0,pi/2), arg(xi) in [-pi/5,pi/2], so arg(x)=arg(xi)-arg(c) lies strictly inside (-7pi/10,pi/2). If each of g and gam in `tube_step` has modulus <1/4, the argument increments of 1+g and 1+gam have absolute value <arcsin(1/4)<pi/12. Their combined shift is <pi/6. Thus no principal-log cut is crossed when moving from a chart endpoint through these factors (or reversing them from a chart endpoint). This establishes the exact-point log difference identities under these hypotheses; it does not certify the actual interval discs, chart membership or the branch of the global inverse.

## 5. Seed estimates — conditional derivation only

[ALG] The identities in the seed code follow from the previous log relation at a chart point. For r=|xi|<=1/e, the bound

`E(r)=|3*A3*c^3-1| + a2*r + a1*r^2 + k3*r^3*(-log(r)+|log(c)|+pi/2)`

is nondecreasing (the derivative of r^3*(-log(r)+constant) is r^2*(3*(-log(r)+constant)-1)>0). If `E(r0)+3*S*r0^3<sin(pi/8)`, the D0 chart portion with arg(xi)>=5*pi/24 has cos(3*arg(xi))<=-sin(pi/8), yielding Re(tau)<-S<=s0; impossible in D0. The lower angular edge already lies inside the desired window. On D1 the portion arg(xi)<=pi/8 has cos(3*arg(xi))>=sin(pi/8), yielding Re(tau)>S>=s1; impossible in D1. The upper angular edge already lies inside its window. This proves Q1.2 conditionally without finite angular sampling. For r0<=r<=0.60, the absolute-value bound M(r0) follows since r^-k<=r0^-k and |log r|<=|log r0|. No numerical constants have been independently evaluated.

[ALG] Assuming the positive wedge factors and the stated upper bounds `first<=C_B*r^-3`, `second<=C_tau*r^-3`, with epsilon>0, the tube radius has the lower bound

`R_j >= K_j*r^(18+Re(alpha))=K_j*r^(240/19)`

where `K_j=eps_j*exp(-|Im(alpha)|*pi/2)*C_B^-3*C_tau^-3 > 0`. If a separately established sectorial seed has `|d|<=C*r^39` for sufficiently small r, then `|d|/R_j <= (C/K_j)*r^(501/19) -> 0`. This is a sufficient conditional comparison. The existence of such a seed, its domain, regularity, and the required order-39 estimate are literature-dependent and remain UNVERIFIED. No seed existence or divergence is proved in this addendum.

## 6. Exact-check artifact

`dyad_3cb_r3_independent_weighted_jet.py` (SymPy 1.14.0; exact Q(i sqrt(3)) arithmetic): SHA-256 `6f35ada0bff32007d33a939607c84babf9710eecebd96365538609263e01e5e2`.

`dyad_3cb_r3_independent_weighted_jet_output.txt`: SHA-256 `aa9b96b09e66c81cf5bab8918595142d317bfbff3ceb9e43cb8a8784605eed6f`.

Command: `python dyad_3cb_r3_independent_weighted_jet.py`. Exit 0, `EXACT_ALGEBRA_PASS (not a run/replay/certificate)`. The program does not import the RTG package. This local artifact does not amend r3 or supersede any owner science.

## 7. Disposition

Exact structural and recurrence subclaims independently verified; analytic remainder and seed implications checked conditionally. B1 and B2 remain open blockers. Full scientific review requires the pinned proof/literature inputs, complete enclosure audit, and global inverse-branch/two-leg/identity-theorem implications. No authorized corrected candidate is currently identified. HOLD production and replay. No separate reviewer branch created or sealed; no scientific status changed.
