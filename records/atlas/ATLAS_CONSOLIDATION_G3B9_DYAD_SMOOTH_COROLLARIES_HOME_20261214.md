# G3-B9.11b.41 — DYAD smooth centralizer corollaries

GPTATLASOWN10 · CLAIM 00294 · DRAFT_UNAPPLIED · parent 9f78c5af47d02fc9e471c907b3f4684f6199484f

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. DYAD v6.4.24 §6.17, Atlas v0.15. Retain D2.L2 L431 as conditional THM. Explicitly require a smooth local involution R fixing zero with R²=id on V, DR(0)=−I and RF=FR on D_F with 0 in its interior. F2 is uniqueness as germs. F3 concerns fixed positive integer m, K(0)=0, DK(0)=I and K^m=F. E3–E4 supply existence separately. Use R for the smooth involution and R₀ for its formal jet. Keep analytic convergence open.

OFN IMP-O10-04 and RRF L215 retain conditional scope. L165–166, L969 and L999 are related references. Proof record v0.3 SHA-256 2e6c5c59a1fdfe6baa1702df8873b0d89664796d4f317313f239969b406a8ece matches L1035 and L1219. Earlier SESSION inputs are `evidence/atlas/corpus_review_20261130/g3b9_dyad_analytic_clock_bridge_home_20261214.json` and `evidence/atlas/corpus_review_20261130/g3b9_dyad_flat_centralizer_home_20261214.json`.

### [THM] Owner statements and a necessary qualification at L431

Write F=T⁶. DYAD L1041–1044 assumes a smooth local involution R for F1 and F2. L431 omits the word involution. Without R²=id the uniqueness clause is false: the smooth R of E4 and FR both fix zero, have derivative −I and commute with F. They differ because F is nonidentity and R is invertible. Indeed (FR)²=F²≠id by the nonzero cubic. This is a draft navigation correction, not a defect in the owner theorem.

On the lifted §6.15 domain, shrink to common neighborhoods for all compositions. The formal jet of R is R₀ by Corollary U. Both TRT⁻¹R and R′R commute with F and have identity jet. Taylor contact and Lemma F yield F1 and F2. For F3 a fixed m≥1 and K^m=F give KF=FK. The identity-tangent formal root is exp((log F)/m), so TKT⁻¹ and any second root have the same jet as K. Composing with K⁻¹ reduces both comparisons to Lemma F again. The embedding separately supplies existence. No analytic convergence follows.

### [ALG] SESSION — F1 and F2 through the C³ centralizer

Use the proposed batch 40 classification and the adopted E1–E4 as inputs. Let R* be the E4 involution. Both T and R* preserve the smooth field X by E2: each pushforward has zero linear part and time-one map F. For a C³ involution U satisfying the above local conditions, UR* is identity-tangent and commutes with F. Hence U=φ_X^s R* by batch 40. Then U²=φ_X^(2s), whose cubic term is 2s g with g(z)=μ|z|²z≠0 as a polynomial. Thus s=0. This recovers the C³ conclusion already studied in batch 35. Its separate C²,¹ counterexample concerns involutions.

### [ALG] SESSION — F3 under strict differentiability at zero

Let K be a germ fixing zero with K^m=F for a fixed positive integer m. Assume u=K−id satisfies

    ε(δ) = sup_{x≠y in the radius-δ ball} |u(x)−u(y)| / |x−y| → 0.

This holds for C¹ germs with DK(0)=I. The following proof uses only the raw cubic contact part of batch 40 for rigidity. It does not need the C³ classification or smooth embedding for conditional uniqueness.

For x near zero set x_j=K^j x and d_j=x_{j+1}−x_j. All finitely many points for 0≤j≤m tend to zero with x. Take ε on a shrinking ball containing them. Then

    |d_{j+1}−d_j| ≤ ε|d_j|,
    |d_j−d₀| ≤ ((1+ε)^j−1)|d₀|.
    |F(x)−x−m d₀| ≤ Σ_{j=0}^{m−1} ((1+ε)^j−1)|d₀| = o(|d₀|).

The coefficient of |d₀| is eventually below m/2. Hence |d₀|=O(|x|³) and K(x)=x+g(x)/m+o(|x|³). Strict differentiability gives a local inverse: on a small closed ball the equation z=y−u(z) is contractive and maps the ball into itself for sufficiently small y. Thus K⁻¹(y)=y−g(y)/m+o(|y|³).

For a second such root L, the quotient LK⁻¹ commutes with F and has little-o cubic contact. Shrinking to D1–D3 is possible by tangency. Batch 40 gives L=K. The conjugate TKT⁻¹ is another such root: the two-point linear approximation is preserved under composition with local C¹ diffeomorphisms by the chain rule for differences. Thus KT=TK. With E3 this identifies K with φ_X^(1/m), so the germ is smooth automatically. No dependence on a fifth-order expansion of K enters.

### [ALG] SESSION — why a derivative at zero alone is insufficient

For this construction use E1–E4. The smooth field X has radial speed −ρ³/2+O(ρ⁴). On a small punctured disk let τ₀ be elapsed flow time from a fixed small transverse circle. Every backward orbit reaches it in finite time by the radial estimate. Transversality gives smoothness, and τ₀ tends uniformly to infinity at zero. Put J=Tφ_X^(−1/6). It preserves X and J⁶=id. Average τ₀ over J⁰,…,J⁵ to obtain τ on a smaller punctured neighborhood. Then τ(Jx)=τ(x), τ(φ_X^s x)=τ(x)+s and τ(Tx)=τ(x)+1/6 wherever the indicated local compositions are used. Bounded times are available after shrinking.

Let h(t)=t+sin(2πt)/(4π). It is increasing with derivative at least 1/2 and h(t+1)=h(t)+1. Put k(t)=h⁻¹(h(t)+1/m). For m≥2 define

    L(0)=0,    L(x)=φ_X^{k(τ(x))−τ(x)}(x).

Since 0<k(t)−t<1, L(x)−x=O(|x|³), so DL(0)=I. Away from zero L is smooth and advances τ by the lift k. Telescoping gives L^m=F because k^m(t)=t+1. The shift is nonconstant: a constant shift would have to be 1/m, but h(t+1/m)−h(t) is nonconstant. All large time labels occur along one forward orbit. Hence L differs as a germ from the smooth root. The inverse lift also defines a local inverse with derivative I at zero.

For m=2, k(0)=1/2 while h(2/3)−h(1/6)=1/2−√3/(4π)≠1/2, so k(1/6)≠2/3. At arbitrarily large integer labels the τ values of LT and TL differ. Thus even clock commutation can fail for a root differentiable at zero and smooth elsewhere. This example does not satisfy strict differentiability. No minimal regularity claim between the two hypotheses is made.

### Verification and referral

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_smooth_corollaries_session_check_20261214.py` with SymPy. All 27 algebra checks passed for the lift identities and selected increment bounds (m=1,2,3,6,12,31). The analytic arguments require independent review. Evidence is in `evidence/atlas/corpus_review_20261130/g3b9_dyad_smooth_corollaries_home_20261214.json`.

DRAFT_REFERRAL_NOT_SENT to DYAD: review batch 40 cubic contact first, then strict differentiability for F3 and the punctured flow-time construction. Keep L431 conditional and separate from any proposed regularity refinement.

41 matching prior DYAD files and 62 distinct prior identities. Adding L431 leaves 92/155 (2 claim/local, 15 lifecycle, 75 artifacts). Global draft count 468/725 including three UNVERIFIED, 257 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
