# G3-B9.11b.27 — DYAD-ALG-OPEN3-PHASE-OFFSET

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00261  
Parent 1a547ef3b4021c00b223fad5dd554763352e5529 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L377. Include initial lift tie, separate the static identity from the R9-dependent memory expansion and qualify nonzero as a function. Leading-order dominance holds along fixed directions with nonzero first coefficient.

[ALG] DYAD v6.4.24 §6.14 L843–848. Use z=X+iY, r=|z|>0, q=r², W=h(z), Q=|W|², τ=2√3/3. Tie the initial lifted angles by Θ_W(0)=Θ_z(0)+D_Θ(z₀). Since the real per-block difference telescopes, Θ_W(m)−Θ_z(m)=D_Θ(z_m). Subtracting the logarithmic terms gives

Ψ_W(m)−Ψ_z(m)=Δ₀(z_m)=Im Log(h(z_m)/z_m)−2τ Re Log(h(z_m)/z_m).

The principal logarithm is valid by NF-INV. The finite identity requires no memory limit. Without the lift tie one must track an additive multiple of 2π.

## Coefficients and dependencies

Write g₁=h₂/z, g₂=h₃/z and T(v)=Im v−2τ Re v. Expanding Log(1+g) gives Δ₁=T(g₁), Δ₂=T(g₂−g₁²/2). The script also expands log(Q/q) directly. These are homogeneous angular functions on the punctured chart. The first has only harmonics ±1,±3 and zero mean. The second has 0,±2,±4,±6 and mean √3 q/108.

With h⁻¹(W)=W−h₂(W)+O(|W|³), substitution into −Δ₁−Δ₂ gives P_W2=−Δ₂+DΔ₁[h₂]. Exact Cartesian comparisons recover all three Fourier rows of L846–848. The P_W2 mean divided by Q is −5√3/27. The primitive memory expansion additionally uses RECOG-THM-R9-MEMORY. Its c_iso=−4√3/27 gives the total isotropic coefficient −√3/3. The second-order expression has ALG scope. The certified primitive remainder belongs to OPEN 21. Preserve the actual RECOG .23 import and historical .18 mention. The .22/.23 blocks match .24 L845–848. Direct .15 and .18 tag reads returned 404.

## Exceptional direction and sharp first coefficient

[ALG] [SESSION] For X≠0 set t=Y/(√3 X), B=1+3t² and P=9+7t+55t²−15t³. Direct substitution yields

Δ₁/r=sign(X)√3 P/(24 B^(3/2)).

At X=0 the magnitude is 5/24. P has negative discriminant and exactly one real root t₀, with 3.82944417181102<t₀<3.82944417181104. Hence Δ₁ vanishes precisely on the punctured line Y=√3 t₀ X. The squared coefficient P²/(192 B³) has nonzero stationary values at roots of B P′−9tP=7+29t−87t²−165t³. Rational isolation of all three roots and interval evaluation show that the positive root gives the maximum, with

0.79182657553534 < max |Δ₁|/r < 0.79182657553536.

On the exceptional line direct evaluation gives

0.03504375882275 < Δ₂/q < 0.03504375882276.

The script bounds the rational function Δ₂/(√3 q) on the isolating interval and brackets √3 by integer square comparisons. The following corollary uses the separate adopted PHASE-OFFSET-BOUNDS row B, K₂=641/500. For 0<r≤1/40 on this line, |Δ₀−Δ₂|/q≤K₂ r≤0.03205, hence

0.00299375882275 < Δ₀/q < 0.06709375882276.

[OPEN] DRAFT_REFERRAL_NOT_SENT. At DYAD L861 read “nonzero” as nonzero as a function. For a fixed direction with Δ₁/r nonzero the leading term dominates an O(q) memory as r tends to zero. On the exceptional line the static offset is of order q. Under T1/T2 the memory difference M_W−M is then negative on row B and of order q. No uniform directional dominance follows. This qualifies the explanatory wording only. The exact T2 identity and inequalities remain intact. This is a direction in normalized z, with W=h(z).

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_phase_offset_session_check_20261214.py` from repository root with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_phase_offset_home_20261214.json` for exact intervals, input identities and all 30 passing session checks.

The frozen NOT_FOUND list and intake CSV identify the missing historical P4 exact script, JSON and proof record. Original six controls and 60-digit comparison UNVERIFIED here. The reconstruction uses the pinned P3 engine and new SymPy calculations. Independent review pending. No new RID, adoption, source repin, artifact disposition or original-finding closure.

[OPEN] DYAD 49/155 draft dispositions, 106 remaining (16 claim/local, 15 lifecycle, 75 artifacts). Inherited 453 + 1 = 454/725 including three UNVERIFIED cases. Remaining 271 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-OPEN3-PHASE-OFFSET-BOUNDS.
