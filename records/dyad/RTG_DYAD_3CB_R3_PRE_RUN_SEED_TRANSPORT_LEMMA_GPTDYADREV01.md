# DYAD-OPEN20-AN-3CB-1 r3 — finite-order seed transport and convergent-graph identification

**Reviewer:** GPTDYADREV01. **Date:** 2026-12-06. **Status:** SESSION / independent conditional mathematical derivation; proposed proof simplification for owner review. Not a new DSN result or change to the frozen certificate. Production/replay HOLD.

## 1. Scope and provenance

Continuation of PR #455, parent 14fc56d0a949640b207ee671b91b99d26cc43060 (LOG 00029). Review target remains r3 at bb0ed70e7d04d98dd6c87916a3a208593e0e474a, governing dyad-v6.4.24. The PI has deferred r4 preparation; LOG 00028 and 00030 also assign the distinct K5 geometry diagnostic A to the owners. Neither workstream is executed or modified here. The present derivation is an independent mathematical audit of the existing seed/divergence premises, not a package correction or new campaign. No new blind-review claim is made.

Inputs re-read at the frozen source:
- records/dyad/DYAD_OPEN20_AN_STAGE3C_A_PROOF_RECORD.md, blob 7f17f2451666413e8db2089cf945855567fa08d9, permitted lines 227–259 and 270–291 (Q1–Q3 and P4).
- records/dyad/DYAD_OPEN20_AN_SECTORIAL_PILOT_DESIGN.md, blob 67f0909507312da7f31e1b56c5ea6564f722b5c1, lines 30–57 (normalized maps and curved-petal comparison).
- Previously sealed independent algebra and proof-interface review records in PR #455, especially bab3adc000e5c06b417e98ba622817ed14c45839, for the normalization, inverse transport and exact recurrence.

Literature source: L. López-Hernanz, *Summable formal invariant curves of diffeomorphisms*, ETDS 32 (2012), 211–221, DOI 10.1017/S0143385710000805. Re-read through the permitted private LIT route at rtg-lit commit 3be03768c0996b7515cd46fd05fec722f2ba1dd8, source lopezhernanz2012-summable-curves, version vor, transcription blob dced10289d11516afc185d2661a47faf4f4e8d44, lines 145–172 and 188–277. Only the curved-domain definition and existence/restriction statements of Theorem 4.2(1)–(2) are used as external mathematical inputs below. No LIT assessment or private source text is reproduced. The published existence theorem itself is not independently reproved. This derivation does not assert novelty relative to the research literature.

## 2. Conditional finite-order transport lemma

[THM] Work in the normalized chart, writing x for xi (or the rotated inverse coordinate). Let H=(H1,H2) be an analytic germ with

H1(x,y)=x-x^(k+1)+O(x^(k+1)y,x^(k+2)),
H2(x,y)=y-alpha*x^k*y+O(x^k*y^2,x^(k+1)y)+x^(k+m)*psi(x),

where k=3 and m=2 for DYAD. The O terms denote analytic divisibilities on a small polydisc, not bounds on merely sampled points. Put a=Re(alpha), assume a<1 (DYAD: a=-102/19). Let Delta be a component of the curved petal with parameter eta>0 and sufficiently small delta. Assume there is an analytic invariant graph u on Delta, with |u(x)|<=C_u|x| and f(x)=H1(x,u(x)) mapping Delta into itself, as supplied by the existence/restriction theorem. The same graph is available on arbitrarily small restricted petals, with the same bound; use a sufficiently small such petal in the argument. Its base obeys |arg(x^k)|<pi-eta and |x|^k<2*delta.

Let p be any analytic germ with p(x)=O(x^2). Define its residual
E_p(x)=H2(x,p(x))-p(H1(x,p(x))).
If E_p(x)=O(x^(k+q)) with q>a, then
u(x)-p(x)=O(x^q)
uniformly on the sufficiently small curved petal. If E_p vanishes identically, then u=p there.

For the proof below it suffices to specialize k=3 and eta=pi/4, so a continuous log on Delta has argument range of width <pi. More generally one needs a log sheet for which the one-step ratio near 1 gives the log difference. No assumption of an analytic extension of u to 0 is made.

### 2.1 Uniform orbit bound, independently derived

Write x_n=f^n(x_0), Z_n=x_n^(-k). Since u=O(x), f(x)=x(1-x^k+O(x^(k+1))) with uniform constants on the petal. For small delta,

Z_(n+1)=Z_n+k+e_n, |e_n|<=M|x_n|.

This follows from the Taylor expansion of (1-x^k+O(x^(k+1)))^(-k); after multiplying by x^(-k), its remainder is O(x) for k>=1. All iterates remain in Delta by graph invariance/restriction, so |e_n|<=M(2 delta)^(1/k).

Set s=sin(eta/2)>0. Since the angle between Z_0 and the positive real axis has magnitude at most pi-eta, elementary Euclidean geometry gives

|Z_0+k n| >= s (|Z_0|+k n).

Indeed |v+w|^2=(|v|+|w|)^2-2|v||w|(1-cos theta), and 4|v||w|<=(|v|+|w|)^2. The resulting lower factor is cos(theta/2)>=s. Shrink the restricted petal until M(2 delta)^(1/k)<=sk/2. Then for all n>=0,

|Z_n| >= s|Z_0|+(sk/2)n,
|x_n|^k <= s^(-1)|x_0|^k/(1+(k/2)n|x_0|^k).                 (A)

In particular x_n -> 0. For every b>k, comparison with an integral yields a constant C_b, independent of x_0 and n, such that

sum_(n>=0) |x_n|^b <= C_b |x_0|^(b-k).                       (B)

For example, (A) bounds the sum by s^(-b/k)|x_0|^b times [1+2/(k|x_0|^k(b/k-1))], which implies (B) for |x_0|<=1. This argument uses the curved-petal invariance, not an unjustified forward-invariance assertion for a straight sector. It also avoids importing a separate orbit estimate from the proof of Theorem 4.2. The constants are existential; no numerical radius is required by the seed argument.

### 2.2 Exact residual transport

Let d=u-p and K_p(x,y)=H2(x,y)-p(H1(x,y)). The invariance equation gives exactly

d(f(x))=E_p(x)+A_p(x)d(x),
A_p(x)=integral_0^1 partial_y K_p(x,p(x)+t d(x)) dt.

For small x, the segment p+t d lies in |y|<=C|x| in the analytic polydisc, regardless of the shape of the base petal. Because p' is bounded on a small disc and partial_y H1=O(x^(k+1)), the displayed normal form gives uniformly

A_p(x)=1-alpha*x^k+O(x^(k+1)).

Also f(x)/x=1-x^k+O(x^(k+1)), hence (f(x)/x)^alpha=1-alpha*x^k+O(x^(k+1)), with the power near 1. On the chosen log sheet, Log f(x)-Log x is the small principal log of f(x)/x: both endpoints are in the same petal sector of opening <pi, and the ratio is near 1. Therefore this power equals f(x)^alpha/x^alpha.

Set v_n=d(x_n)/x_n^alpha. The exact recurrence is

v_(n+1)=(1+epsilon_n)v_n+b_n,
epsilon_n=A_p(x_n)/(f(x_n)/x_n)^alpha-1=O(x_n^(k+1)),
b_n=E_p(x_n)/x_(n+1)^alpha.

By (B) with b=k+1, the sum of |epsilon_n| is uniformly bounded, indeed O(|x_0|). For a sufficiently small petal each |epsilon_n|<=1/2. Thus for P_0=1, P_n=product_(j=0)^(n-1)(1+epsilon_j),

|P_n| >= exp(-2 sum_(j>=0)|epsilon_j|)>0

with a positive uniform lower bound (use log(1-t)>=-2t for 0<=t<=1/2). Telescoping the exact recurrence gives

v_0=v_n/P_n-sum_(j=0)^(n-1) b_j/P_(j+1).

The angular width is bounded, so the modulus of x^alpha is comparable to |x|^a, with fixed positive constants. Since d=O(x) and a<1, v_n=O(|x_n|^(1-a)) -> 0. Also |x_(n+1)|/|x_n| stays between 1/2 and 3/2 for small x. Consequently if E_p=O(x^(k+q)), then |b_n|<=C|x_n|^(k+q-a). Here k+q-a>k by q>a, and (B) gives absolute convergence and

|v_0| <= C sum_(n>=0)|x_n|^(k+q-a) <= C' |x_0|^(q-a).

Multiplying by |x_0^alpha| establishes |d(x_0)|<=C''|x_0|^q. If E_p=0, every b_n vanishes; the terminal limit gives v_0=0 at every starting point. This proves both conclusions. No Gevrey theorem, Fatou-coordinate bijectivity, extension of periodic functions, contraction replay, or general uniqueness of arbitrary invariant graphs is needed for this implication.

## 3. Application to the two DYAD normalized germs

[ALG] Previously independently verified: k=3, m=2, alpha=-102/19-16 i sqrt(3)/19 and the formal normalized graph Uhat is O(x^2). For the inverse, rotate by rho^3=-1, which restores the same normal form and alpha. Work separately in the normalized coordinate of each attracting petal of the corresponding germ, and pull the inverse graph back to the common chart before using the tube.

Let p be the truncation of Uhat through degree 38, so e=Uhat-p=O(x^39) formally. More generally, if e=O(x^q), q>=2, the residual of p has order at least k+q:

- H2(x,Uhat)-H2(x,p)=e+O(x^(k+q)) by partial_y H2=1+O(x^k).
- H1(x,Uhat)-H1(x,p)=O(x^(k+1+q)), so p evaluated at these two bases differs by O(x^(k+q+1)).
- e(H1(x,Uhat))=e(x)+O(x^(k+q)), since H1=x+O(x^(k+1)).
- Subtract the formal invariance equation for Uhat. The two leading e terms cancel and E_p=O(x^(k+q)). Since p and H are analytic, this formal order is a genuine local analytic residual bound.

This argument applies to the analytic inverse germ and its formal invariant graph as well; no global inverse is assumed. In DYAD's N=40 truncation, q=39 and k+q=42, consistent with the earlier raw defect O(z^44) divided by z'^2.

Apply the lemma to the graphs from Theorem 4.2(1)–(2). For each j, on a sufficiently small curved petal,

|u_j-p_j|=O(|xi|^39),

after the common-coordinate pullback (rotation has modulus 1). In the unrotated normalized chart p_j(xi) is precisely the degree-38 polynomial sum a_(n+2)*(xi/c)^n for n=2,...,38. Thus u_j-p_j is exactly d_j of proof record §12, not an approximation in a mismatched unit.

Using the previously checked conditional tube lower bound R_j>=K_j*r^(240/19),

|d_j|/R_j=O(r^(39-240/19))=O(r^(501/19)) -> 0.

The existing Q1 domain argument and Q3 inverse-germ identification still apply under their own stated premises. The resulting finite-order input of §12 (L1) can therefore be derived using only sectorial existence/invariant restriction plus this lemma and the formal recurrence. No claim is made about Gevrey constants, all-order asymptotics, summability, or certified numerical separation. The finite-order conclusion alone is needed here.

## 4. Convergent representative comparison for P4

[THM, conditional] Assume the formal branch converges. In each normalized chart its sum S is an analytic germ O(x^2). Formal invariance and analyticity imply E_S=0 as a germ for the forward and inverse normalized maps. Apply the zero-residual case of the lemma on the corresponding sufficiently small curved petals: u_0=S_0 and u_1=S_1, with S_1 transported back by the inverse-coordinate rotation. This identification is with an analytic germ, not a statement of uniqueness of all invariant graphs on arbitrary sectors.

Hence, provided the tube lemma extends these two seeds, and the common arc and certified disjoint discs exist, the identity-theorem contradiction of proof record §13 follows without separately invoking Theorem 4.2(3) as L3. The common raw chart is essential. There is no need for the arc angle to equal exactly pi/6, as already noted in C1. The conclusion is conditional divergence of the formal branch only; the log F implication remains at its separate previously recorded grade, and B-an/B-6 are not decided.

## 5. Disposition and requested owner check

[SESSION] This is a proposed alternative proof of the finite-order seed and analytic-germ identification interfaces, independently derived from the exact normalized form, the formal graph and Theorem 4.2(1)–(2). The proof of the published existence theorem is still imported; its applicability was checked in the earlier sealed review. The previous scoped use of L1/L3 is not invalidated and no LIT result is regraded. Recommend independent owner review of (A), the exact residual transport, the uniform product bound and the inverse-coordinate transport before choosing whether to adopt the simplification in a later proof record. No change to r3 or r4 preparation; no numerical experiment or package code executed. B1–B4 and C1 retain their recorded dispositions; actual full-domain enclosure, branch certification and certified point separation remain OPEN. Production/replay HOLD. No merge, adoption, or publication.
