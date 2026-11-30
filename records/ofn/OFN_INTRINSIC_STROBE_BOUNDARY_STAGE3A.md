# Intrinsic strobe-boundary structure — Stage 3A: invariant labels, orbitwise root criterion and local history obstruction

**Date:** 30 November 2026.
**Status:** SESSION / NONCANONICAL. ChatGPT prepares; Claude independent review requested; PI decides. No owner RID, canonical adoption, physical interaction, generator or gauge selection.
**Decision:** Reject failure of a single common autonomous target as a sufficient test of dynamic coupling. The invariant-amplitude comparator fails the common-target test but is formally reducible to an invariant-parametrized family. For arbitrary history-dependent fibre maps sharing the declared primitive rotation, classify when every such model reduces even to orbit-labelled autonomous products: precisely when the odd part m of the register length is squarefree. In a nonsquarefree sector an explicit local two-bit XOR gate supplies a finite-jet no-root obstruction on an intermediate orbit, independent of complement or native-observable restrictions. This is a positive control for nonreduction in the specified primitive-step, base-preserving mathematical class, not an intrinsic or physical interaction derivation.

## 1. Source and scope

Repository checkpoint 62737bef942fcc0860fa212bc4555c75e0470bb9; CONVENTIONS.md read, OFN entry note, baseline, inbox and open PR inventory checked. The UVM and Programme notices remain a separate receiving task. Stage 2C, merged #420 at 28df49fe29695b62152b5e3014eb8d03d9f1cb2b, record blob 0ccae599949696682893153582ac2e6db2d12ecb: §§2–5 read, orbit periods, parity-family root construction, cubic premises and centralizer projection. The original-head independent proof review #422 was read for the projection argument. Stage 2D #424 record blob eefd404e5133d26fefc4abb924202b36e622a017: §§3–4 read. Stage 2E #428, final reviewed head e559659b05bd021de79935a61ef5d21db6d37765, record blob df855611a98b9cabb8f5aff49e01c9dd2dc33fef: §6 read; review #432 head ce75af86a8822c952085d76d74b8e60d078d6a2a. Claude's exact-head focused readback comment 7280023601 on #428 verified (APPROVE stands); #428 and #432 remain open at entry, with PI archival authorization pending. This is contextual motivation, not an adopted dependency; the proofs below depend on the merged Stage 2B/C results and fixed Binary Recognition model, not on acceptance or merge of #428. Stage 2B record blob 2b7277dcc9b0b223e7a02a7e058b0635787ce891 §2; Binary Recognition wrap-up blob c34b0921fcbccc186ea4e4149562ab98a8337bc0 §2, including the two-bit readout current XOR retained and cyclotomic character. Claude's PI-relayed Stage 3A critique motivates the strengthened target class and the invariant-amplitude negative control; it is session input, not a review of this completed record.

Governing sources (tag targets, recorded published SHA-256 values, release/adoption passages checked; not fresh full-file byte hashing):
- OFN v0.13, ofn-v0.13, target 3f266eb4337c10d6e88a0ea90527dbe732922319, SHA-256 4a2d266bf89cd2130e901b7543bacbaf7fa3e844c60e355a2e3c23ef4f075a49, release records/ofn/OFN_v0_13_RELEASE_RECORD.md. SG-OFN-STATE/PRESENTATION/SELECTION/INFORMATION/TIME, §1.1–1.4. No physical interaction is inferred from formal nonreduction.
- RECOG v0.3.27, recog-v0.3.27, target 7bad433b1cea32c34c4c24f24c26b895998e735d, SHA-256 19556f913f51b98599faa6ad88c363dda0a278345677f3bd69f3b892d810e1f1, release records/recog/RECOG_v0_3_27_RELEASE_RECORD.md; §6.10 RECOG-ALG-NU3-CLOSED-FORM, RECOG-ALG-LEADING-RETURN-EQUIVARIANCE, and scoped bridge to DYAD.
- DYAD v6.4.24, dyad-v6.4.24, target f0af6392ed560b55aedc640bc166f0b87f612f7c, SHA-256 10fbdacc19544596480acae03faeba076f21103a01b903a8d3305cfa8ed7bc16, release records/dyad/RTG_DYADIC_v6_4_24_RELEASE_RECORD.md; §6.9 DYAD-ALG-KP-FRAME-SCALE. The nonzero real and imaginary parts of the full p-return cubic in the raw W frame follow from the inspected owner formula as derived in Stage 2C §3. Neither new comparator is the adopted generator.
- Methodology v1.4, methodology-v1.4, target 72d8a838db04f249bbb93a0930804e9ec8b9d289, release records/methodology/DSN_METHODOLOGY_v1.4_RELEASE_RECORD.md, §12.2 and CONVENTIONS §§5,6,9.

EV-SRC-READ: targeted source reading, not full owner-proof audits. EV-NOT-RERUN: previous owner and stage campaigns. No novelty claim; LIT dependencies: none. New bounded exact checks in §7. No physical event, observation, memory-write, continuous-carrier or clock selection; no claim that the two-bit readout derives the fibre law.

## 2. State and stronger reduction contract

[DEF] [SESSION] Set p=4s>=12, n=p/2=hm, h=2^{v_2(n)}, m odd, L=zeta_p, K_p=2-L-L^{-1}, q=n-1. The full fixed register X_n has F(x_0,...,x_{n-1})=(1-x_{n-1},x_0,...,x_{n-2}), C=F^n, F^p=id, sigma(X)=(-1)^pi_n(X), where pi_n is native full-register parity. The fibre is an independent real plane, with raw coordinate W=rho+(L-1)eta/K_p, V=bar W, rho=(W+LV)/(1+L). R is multiplication by L, of exact order p. The owner-null family member f_0 is given by the raw shear
$$f_0(\rho,\eta)=(\rho-\sin\eta,\ \eta+K_p(e^\rho-1-\sin\eta)).$$
We compare origin-preserving invertible formal germs or finite jets f_X on this plane, all with derivative R, in the skew-product update (X,z)->(FX,f_X z). The base remains fixed and one simultaneous primitive step remains one step. The chart H(X,z)=(X,H_X(z)) has H_X(0)=0, with arbitrary invertible real fibre germ at each X. No fixed complement action, native observable formula, target linear rotation, or physical clock is imposed.

An invariant-parametrized autonomous product is (FX,g_{I(X)}(w)), where I(FX)=I(X) is any invariant label. Reduction requires H_{FX} f_X=g_{I(X)} H_X at the stated jet order or formally. The most permissive choice is the entire F-orbit identity as I; no information-minimality condition on I is imposed. Failure even for that choice implies failure for every coarser invariant label. A single common target corresponds to constant I. These distinguish orbit-parametrized dynamics from genuine failure of autonomous reduction at the primitive step. Failure is not a definition of ontological interaction, bidirectional feedback, or a no-go for time resampling, base-mixing charts or different carriers.

## 3. Extreme-charge conjugacy invariant

[THM] [SESSION] Generalize the Stage 2C centralizer projection to conjugacy between different returns. Let D>=5 be an integer. Let P_1,P_2 be real planar identity-tangent D-jets with identical rotation-equivariant terms below D, no quadratic term, and common cubic X_3(W)=mu W|W|^2, mu=a_0+i b_0 with a_0 b_0!=0. At degree D allow arbitrary real homogeneous map terms. Let c_i be the coefficient of V^D in the W component of P_i, the extreme angular charge -(D+1). If an invertible origin-preserving real D-jet H satisfies H P_1=P_2 H, then
$$DH(0)(W)=\omega W,\quad |\omega|=1,\qquad
c_1=c_2\omega^{-(D+1)}.$$
In particular |c_1|=|c_2|. In the commuting case P_1=P_2 with c_1!=0 the linear multiplier obeys omega^{D+1}=1. No sufficiency for full conjugacy is claimed from the coefficient alone.

Proof. Comparing cubics gives S X_3=X_3 S for S=DH(0). The divergence 4a_0 |W|^2 gives orthogonality by the linear similarity identity for derivatives of the vector field; b_0!=0 excludes reflection. Thus S is a unit complex rotation. Write H=S J, J=id+J_2+...+J_D. The equation J P_1=(S^{-1}P_2 S) J has identical radial lower terms on both sides. For a degree-e homogeneous vector field written in polar form r^e U(phi) partial_r+r^{e-1}V(phi) partial_phi, the bracket with X_3 has the Fourier-mode triangular matrix with diagonal entries (e-3)a_0+ik b_0 and (e-1)a_0+ik b_0, off-diagonal -2b_0 in the lower row (Stage 2C §4, or direct differentiation). For k!=0 these entries are nonzero. Induct for e=2,...,D-3 at degree e+2: higher J terms cancel because both returns have identity derivative and zero quadratic part, and lower J terms, already equivariant, contribute only charge zero. The only possible nonzero-charge contribution involving J_e is its bracket with X_3, so J_e is equivariant. At degree D, direct J_{D-1}, J_D cancel. The bracket involving J_{D-2} preserves charge, and its possible weights have absolute value <=D-1. Hence it cannot reach charge -(D+1); all lower cross terms have weight zero. Project the W-component equation to V^D. The extreme coefficient of S^{-1}P_2 S is c_2 omega^{-(D+1)}, giving the displayed equation. This extends the reviewed Stage 2C argument without assuming the entire top jet contains only one nonradial term. QED.

The owner f_0 can be normalized by a common tangent-identity chart through any D<p-1 to a rotation-equivariant jet: homological multipliers L^{u-v}-L are nonzero for every nonzero charge u-v-1 in the allowed range. Every common lower return jet is therefore radial in that frame. A common tangent-identity chart does not change a first homogeneous difference. Stage 2C's full p-return coefficient mu of f_0 has real and imaginary parts both strictly negative at p>=12, from RECOG §6.10 and DYAD §6.9 in the raw W frame. All new gates below first differ from f_0 at degrees >=5, so these cubic premises apply, including on orbits where a gate vanishes. No assertion about a conservative variant.

## 4. Invariant-amplitude family: two theorems together

[DEF] [SESSION] The original Stage 3A preliminary candidate is
$$Z_n(X)=1-(1-L)\sum_{j=0}^{n-1} x_j L^j,\quad
\alpha(X)=|Z_n(X)|^2,\quad
G_X(\rho)=e^\rho-1+\epsilon\sigma(X)\alpha(X)\rho^q,\quad \epsilon\in\mathbb R\setminus\{0\}.$$
Use f_X=(rho-sin eta, eta+K_p(G_X(rho)-sin eta)). Z_n(FX)=L Z_n(X), so alpha(FX)=alpha(X). At a positive-parity start the full p-return has lower jets equal to f_0^p, with first difference in its W component
$$c_\alpha V^q,\qquad c_\alpha=p\epsilon\kappa_{p,q}\alpha,\qquad
\kappa_{p,D}=\frac{(L-1)L^{D-1}}{(1+L)^D}.$$
This is the Stage 2B/C path sum for a constant alpha along the orbit, including alpha=0. The coefficient is preserved by the common owner normalizing chart. The negative parity starts on any orbit are conjugate to the corresponding positive start by one fibre step; only positive starts are needed in the proof.

[THM] [SESSION] No single autonomous target can reduce this family even through q-jets on the full register. Two explicit invariant witnesses are
$$\alpha(0,\ldots,0)=1,\qquad
\alpha(0,1,0,\ldots,0)=(2\cos(2\pi/p)-1)^2\in(0,1).$$
The second follows from 1-L+L^2=L(2 cos(2pi/p)-1). Use a positive-parity state in each corresponding orbit; alpha is unchanged. If a common g existed, both full p-step returns would be conjugate to g^p and hence each other. Section 3 with D=q forces equality of |c_alpha|, impossible. In the generic m>1 sector, the shortest orbit additionally gives alpha=0 because Z_n(F^{2h}X)=L^{2h} Z_n(X) with L^{2h}!=1; the faithful sector m=1 does not need such a witness.

[THM] [SESSION] For an arbitrary invariant I, formal reduction to g_I is possible if and only if alpha factors through I. Necessity follows by applying the same conjugacy argument to any two orbits with equal I value, since alpha>=0 and epsilon kappa_{p,q}!=0. For sufficiency, fix an alpha value and write A_alpha=f_{-,alpha} f_{+,alpha}, B_alpha=A_alpha^h. Their common primitive derivative is R; B_alpha^m is tangent to identity. Choose integers u,v with 2h u+m v=1. The formal germ
$$g_\alpha=B_\alpha^u (B_\alpha^m)^{v/(2h)}$$
satisfies g_alpha^{2h}=B_alpha, even at alpha=0. Fractional powers of a tangent-identity germ use its unique iterative logarithm/exponential, not analytic convergence. Every orbit of length 2hk, k|m, in the alpha sector has positive-start monodromy B_alpha^k, so the orbit chart recurrence H_{FX}=g_alpha H_X f_X^{-1}, with identity at each positive start, closes on that orbit. This does not require the alpha sector itself to contain a shortest orbit. Assign this g_alpha to each I value through the factorization. The same construction yields compatible finite-jet reductions of all orders, but no exact analytic/smooth existence is established.

**Disposition.** This comparator fails a single-common-g test yet is formally only a family parametrized by conserved register data; the model has not passed the stronger orbitwise-root test. The term superselection here is descriptive of the mathematical invariant-label decomposition only, not a physical superselection rule.

## 5. General orbit-root criterion and the squarefree universal boundary

[THM] [SESSION] For arbitrary invertible origin-preserving fibre germs f_X over this fixed finite register, let d be the period of one orbit and M=f_{F^{d-1}X}...f_X its monodromy at a chosen start. In any stated group of germs or invertible jets, reduction on that orbit to a constant autonomous g is possible iff M has a d-th root in that group. Necessity: the full orbit equation conjugates M to g^d; conjugate g by the initial chart to obtain a root of M. Sufficiency: choose a root and H_X=id, and propagate H_{FX}=g H_X f_X^{-1}; the orbit closes exactly because g^d=M. The full system admits a reduction for SOME invariant I iff every orbit has such a root, since the orbit label itself is allowed. For a specified coarser I, the corresponding common root up to orbit-start conjugacy is an additional condition. No assertion that arbitrary prescribed conjugacies or fixed linear chart classes are allowed.

[ALG] [SESSION] All periods d=2hk with k|m are attained. Necessity was proved in Stage 2C from F^n=C fixed-point-free and F^p=id. For sufficiency set N=hk, r=m/k odd, and choose the register word X^{(k)} with r alternating blocks 0^N,1^N,...,0^N. F^N sends it to its complement, hence F^{2N} fixes it. Its current bit x_0 along that orbit has the cyclic sequence 0, then N ones, then N-1 zeros (with the closing zero at t=2N). Exactly one rising edge per 2N-step cyclic word forces that word, hence the state, to have full period 2N. Thus d=2N, with the half-turn complement at t=N. Since N>=2, the readout beta(X)=x_0 XOR x_1 equals one precisely at t=1 and t=N+1 on that orbit: x_1 at each step is the preceding x_0, including the cyclic closing transition.

[THM] [SESSION] Assume the common derivative R, so DM(0)=R^d has order r=p/d=m/k. If gcd(d,r)=1 then every such monodromy has a formal d-th root. Indeed M^r is tangent to the identity. Choose integers u,v with du+rv=1 and define
$$g=M^u (M^r)^{v/d}.$$
M commutes with M^r and its unique formal fractional powers, hence g^d=M. The construction also works in every finite-jet group, compatibly under truncation. It need not give an exact analytic root or preserve the primitive R in the target.

Here gcd(d,r)=gcd(k,m/k), since r is odd and 2h a power of two. It is one for every k|m iff m is squarefree (including m=1). Consequently, for squarefree odd part m, EVERY history-dependent family with the common derivative R has an orbit-labelled formal product reduction, irrespective of how its coefficients vary or are ordered along an orbit. The same holds for any given coprime orbit length even when m is not squarefree. The next section shows sharpness for the universal statement: for every nonsquarefree m there is an allowed family without even a finite-jet reduction to any invariant-parametrized product. This is a classification of universal reducibility in the specified category, not a claim that every nonsquarefree model fails to reduce.

## 6. Sharp counterexample with a local, nonconstant history readout

[THM] [SESSION] Suppose m has a repeated odd prime. Choose k|m so that gcd(k,m/k)>1 (for example one odd prime dividing m twice), and write d=2hk, N=d/2, r=m/k. Then d>=12, r>=3. Choose
$$a=p-2r=r(d-2),\qquad D=a-1.$$
This is a nonselected diagnostic degree: q<D<p-1, because d>4. A lower-degree variant takes a=2r and D=2r-1>=5. In both cases a is even and a/r is either d-2 or 2. Define ONE local law on the whole register, not a pulse assigned by orbit name:
$$\beta(X)=x_0\oplus x_1,\qquad
G_X(\rho)=e^\rho-1+\epsilon\beta(X)\rho^D,\qquad
f_X(\rho,\eta)=(\rho-\sin\eta,\ \eta+K_p(G_X(\rho)-\sin\eta)),\quad \epsilon\ne0.$$
Beta compares current and immediately retained bits, the readout shape already present in the two-bit model. For n>2 it is not native full-register parity. Beta is complement-even, but not F-invariant on the witness orbit. No physical reference frame or coupling law is derived from it; this is a uniform diagnostic shear on the independently assumed fibre. It is analytic locally, fixes the origin and shares the primitive derivative R. The raw shear is identical to f_0 through degree D-1. In the high-degree choice this preserves the owner-null jet through the entire original Stage 2B degree q, not just the cubic. It is a new comparator, not an added perturbation to the nonzero Stage 2B parity comparator.

Let X=X^{(k)} of §5, M its d-step monodromy and P=M^r its p-step return. At degree D the first source difference is transported only by linear steps. The W component at one step is changed by epsilon beta(X)(L-1)rho^D. Taking the pure V^D coefficient, a source at step j contributes
$$\epsilon\kappa_{p,D}\beta(F^jX)L^{-(D+1)j}$$
to the p-step return (L^p=1). Indeed the incoming V acquires L^{-j} and the outgoing W acquires L^{p-1-j}. All other nonlinear insertions raise the degree beyond D. Lower jets coincide with those of f_0^p. The beta sequence has pulses at 1,N+1 in each of r periods, so
$$c=\epsilon\kappa_{p,D}\sum_{j=0}^{p-1}\beta(F^jX)L^{-a j}
=2r\epsilon\kappa_{p,D}L^{-a}\ne0.$$
For the last equality a/r is even, giving L^{-aN}=1 and L^{-ad}=1. This computes the extreme charge only; other degree-D monomials need not vanish. The common owner normalizing chart through D makes the lower jets radial and leaves this first difference unchanged. The owner degree-D jet has no V^D coefficient because a<p. Thus P has the required nonzero extreme coefficient and common nonzero-real-and-imaginary cubic.

Suppose M admitted a real invertible D-jet d-th root g (a conjugate root may be brought back to a root of M). Then g commutes with M and with P=M^r. Section 3 applied to P forces Dg(0)(W)=omega W, |\omega|=1, omega^a=1. But g^d=M also implies omega^d=L^d, of exact order r. Writing omega=exp(2pi i j/a) gives
$$d j\equiv a/r\pmod a.$$
The congruence is solvable iff gcd(d,a) divides a/r. An odd prime l divides both d and r, hence also a and gcd(d,a), but l does not divide a/r=d-2 (or 2 for the low-degree choice). Contradiction. Thus M has no such root; no invariant-parametrized product reduction exists even at degree D. It is also impossible formally or by exact origin-preserving C^D charts, since truncating such a conjugacy would give the forbidden jet. No claim for weaker regularity, different primitive stride, base reassignments or a physical notion of admissibility.

In particular the first nonsquarefree p in the p=4s>=12 family is p=36, with n=18, h=2, m=9, k=3, d=12, r=3. High-degree choice a=30, D=29, original q=17; impossible congruence 12j=10 mod 30. Low-degree choice a=6, D=5; impossible 12j=2 mod 6. This is a single-orbit root obstruction, stronger than incompatibility of monodromies across different orbits. It uses no native observable retention or complement-gauge selection. The obstruction is relative to the original primitive update; the d-step strobe itself is autonomous on each orbit and is not claimed irreducible.

Combining §§5–6 yields the precise universal boundary: for a given p in the declared family, every origin-preserving real formal full-register skew product with common derivative R admits an invariant-parametrized autonomous formal reduction iff the odd part of n (equivalently of p) is squarefree. For a nonsquarefree m, some such analytic skew products fail even a finite-jet version, while many others still reduce (e.g. the parity-only and invariant-amplitude families). This theorem is a session result for the named model class.

## 7. Exact finite controls and review request

EV-CODE / EV-RUN / EV-COVER: native Python/SymPy 1.14.0, isolated python3 -I invocation from /tmp, exit 0. New checker, no earlier script imports; exact integer arithmetic, gcd/congruences, exact cyclotomic-field arithmetic and Taylor polynomial recurrence. No floating-point predicates.
- p=12,16,...,256: 62 horizons, all 159 allowed orbit lengths witnessed by actual alternating-block registers, exact period and half-complement; beta pulse sequence verified. 145 coprime length cases, 14 noncoprime cases with insoluble root congruences for both degrees; 52 horizons have squarefree odd part. The checker verifies arithmetic and phase exponents, not a search over all nonlinear charts.
- At p=12,16,20,24,36,48 exact alpha norm witnesses, orbit invariance on three selected orbits and shortest-orbit zero when m>1.
- p=36, d=12, low-degree D=5, epsilon=1/7: direct real-coordinate Taylor recurrence on W=0, V formal, over p primitive steps, exact lower pure-V jet equality and degree-five contrast. The high-degree D=29 coefficient is tested by the exact linear-source path sum only, NOT full nonlinear high-degree composition. General all-degree contrast and nonlinear root obstruction follow from §§3,6, not finite extrapolation. This is not a new independent co-owner review or an owner certificate rerun.

Intake branch upload/ofn-strobe-boundary-stage3a-20261130 at 1c93f8c28ddcf321ad2216c77f7b6e296ed1bfdd; native SHA-256 and Git blob identities computed on the executed bytes before upload; connector readback matches native blob identities and content; placement reuses those blobs.

| File under evidence/ofn/intrinsic_strobe_boundary/ | SHA-256 |
|---|---|
| scripts/strobe_boundary_stage3a_check.py | ba49213b76e2b05f11eeb2fb5b48543c4cf52341acc9c92988379dc3dda6bd36 |
| runs/strobe_boundary_stage3a_output.txt | a7d1ddf58fa058fd15ecf8010e8bea5a7e96c28c7ea8e5a13ced3b20be6f3ef7 |

Reproduce from repository checkout, or by absolute path in a separate directory: python3 -I evidence/ofn/intrinsic_strobe_boundary/scripts/strobe_boundary_stage3a_check.py

Requested independent review:
1. Verify evidence intake/placement hashes and byte-identical native replay.
2. Check the generalized extreme-charge projection (§3), especially arbitrary degree-D top terms and the zero-coefficient case. Verify both invariant-amplitude theorems (§4), including the exact factorization criterion for any fixed I.
3. Check orbit-root equivalence, all attained lengths, the coprime Bezout root construction and squarefree quantifiers (§5); distinguish universal reducibility from reducibility of particular families.
4. Check the local beta gate and phase sum, high-degree window, owner lower-jet scope and insoluble congruence (§6). Independently verify the p=36 witness or the generalized algebra if feasible. No reliance on the chosen orbit being invariantly named by the gate.
5. Check full source/category/clock scope. A no-root obstruction is not an ontological interaction criterion; no physical action, event, memory-write, generator or carrier selected.

## 8. Next research gate

[SESSION] The invariant-amplitude construction is retained as a negative control for the strengthened criterion. The squarefree theorem rules out a broad finite periodic carrier-only search under unrestricted base-preserving formal charts with common R; merely ordering gates cannot defeat it there. The nonsquarefree beta example supplies a new mathematical obstruction on an intermediate orbit without a native-observation restriction. Its mechanism is the incompatibility of root order with the return's extreme-charge angular symmetry, not a derivation of the shear exponent, epsilon, feedback or the continuous fibre. The choice of p, degree, physical time and interaction law remains unselected.

[OPEN] Seek an independently justified relational composition law whose induced monodromy has the demonstrated obstruction or another invariant of comparable strength. Determine whether the recurrent register sector and common primitive clock arise independently. If a squarefree horizon or universal carrier-independent mechanism is required, consider a nonperiodic or feedback-dependent base, a change of linear assumptions, or an independently justified presentation restriction, each with a fresh contract. Exact analytic/smooth root existence in the formally reducible cases stays separate. No canonical adoption, pipe changes or physical OPEN closure.

*END OF STAGE 3A SESSION RECORD.*
