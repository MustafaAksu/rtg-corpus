# G3-B9.11b.36 — DYAD-ALG-CENT-KERNEL

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00279

Parent `a517b85a10990af558522259db150db0e4790c8c` · Scientific freeze `41f14723bd7dab301a1e2f541476e76eadadfa99`

## Proposed disposition

Retain D2.L2 L424 as sole proposed home. Keep the real homogeneous domain k ≥ 2 and μ=A+iB with AB ≠ 0. For the input c z^a z̄^b the bracket DY X₃ − DX₃ Y contributes α_{a,b} c at (a+1,b+1) and −μ c̄ at (b+2,a), where α_{a,b}=(a−2)μ+bμ̄. Preserve r1 and proof v1.2. At a=0 there is no partner. The output (k+2,0) forces c₀=0 in the kernel. Only (0,k+2) has no contributor. At k=2 the remaining pair (1,1) ↔ (2,0) has elimination factor −|μ|². D4a.L2 L999 remains reference only.

DYAD v6.4.24 §6.16 L992–1003 matches the checked v6.4.22 and .23 passages. Preserve RRF v0.9 I-23 L196 and L534 as historical references. The v6.4.12 lookup returned 404 and remains UNVERIFIED.

## Independent calculation within this session

### [ALG] Polar proof of Lemma K

Write X₃=μz²z̄ as Ar³∂ᵣ+Br²∂θ. In the moving orthonormal frame Y=rᵏ(u eᵣ+v eθ) acts as rᵏu∂ᵣ+r^(k−1)v∂θ. Direct differentiation gives the profiles of [X₃,Y] after extracting r^(k+2)

    U = (k−3)Au + B u′
    V = −2Bu + (k−1)Av + B v′.

Use w=v−(B/A)u and W=V−(B/A)U. Then W=(k−1)Aw+B w′. On Fourier mode m the multipliers are (k−3)A+imB and (k−1)A+imB. The only zero for k≥2 is the first multiplier at (3,0). Constant u with w=0 at k=3 yields exactly ℝX₃. This argument bounds the kernel in the ambient profile space and exhibits every surviving direction as a polynomial.

### [ALG] Range criterion

Real rank is 2(k+1)−δₖ₃, so real codimension in degree k+2 is 4+δₖ₃. For Z=Σ dⱼ zʲ z̄^(k+2−j), the equation [X₃,Y]=Z is solvable exactly when

    d₀ = 0
    conj(μ) d₁ + α_{0,k} conj(d_{k+2}) = 0
    Re d₃ = 0   (only at k=3).

Indeed d₁=α_{0,k}c₀ and d_{k+2}=−μ conj(c₀). At k=3 the fixed input index 2 gives d₃=conj(μ)c₂−μ conj(c₂). The displayed constraints are independent over ℝ by disjoint indices and μ≠0. They exhaust the codimension, proving sufficiency without assuming arbitrary profiles have polynomial preimages. Solutions are unique modulo the stated kernel.

### [ALG] Sharp inverse estimate on the range

Use the adapted squared norm ∫(u²+w²)dθ/(2π) in each degree. For k=3 restrict the input to mean u=0. Since u+iv is the complex restriction of Y to the unit circle multiplied by exp(−iθ), all profile frequencies have parity k−1. Parseval and the multipliers give ‖[X₃,Y]‖ ≥ γₖ ‖Y‖ with

    γₖ² = (k−3)² A² + 1_{k even} B²   (k≠3)
    γ₃  = 2 min(|A|,|B|).

For odd k≠3 take u=1, for even k take u=cos θ, both with w=0. At k=3 use u=0,w=1 or u=cos(2θ),w=0 according to the smaller multiplier. These profiles give polynomials since the frame contributes (x,y)/r or (−y,x)/r and the harmonic numerators have degrees 0,1,2 with even nonnegative remaining radial powers. Thus the inverse on the range with this normalization has norm exactly 1/γₖ. For A=−1/2, B=−2√3/3 this gives γ₃=1 and inverse norm asymptotic to 2/k.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_cent_kernel_session_check_20261214.py` from a checkout containing the three frozen inputs specified in `evidence/atlas/corpus_review_20261130/g3b9_dyad_cent_kernel_home_20261214.json`. The two archived scripts passed for kernel degrees 2–13 and boundary b=0–7. All 201 checks passed, including finite rank checks for k=2–64 using modular lower bounds and exact annihilators.

The range and adapted norm results are SESSION deductions pending independent review. Finite tests support the algebra only. No analytic convergence, smooth embedding, physical inference or separate Theorem C disposition. DRAFT_REFERRAL_NOT_SENT. No owner edit, repin, original finding closure, adoption or application.

DYAD 58/155 drafted, 97 remain (7 claim/local, 15 lifecycle, 75 artifacts). Overall 463/725 including three UNVERIFIED, 262 remain including RECOG 165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY. Next DYAD-THM-FORMAL-CENTRALIZER after fresh checks.
