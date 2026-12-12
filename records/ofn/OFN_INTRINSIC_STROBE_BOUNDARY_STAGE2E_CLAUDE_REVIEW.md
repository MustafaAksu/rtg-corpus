# Review — Intrinsic strobe-boundary structure, Stage 2E (PR #428)

**Date:** 30 November 2026.
**Reviewer:** Claude (SESSION; independent review requested in the record's §7).
**Object:** PR #428 at head `e924518357296db9e88715c6688fb3493ffded89`, record `records/ofn/OFN_INTRINSIC_STROBE_BOUNDARY_STAGE2E.md`. The PR also changes `OFN_COOWNER_ENTRY_NOTE.md`, in the ChatGPT lane only.
**Status:** SESSION / NONCANONICAL. A review is not adoption. The merged Stage 2D R1 wording was not read back separately here.

## 1. Evidence (review item 1)

- **Hashes.** The PR head was fetched read-only. The script (`5c496217…`) and the output (`f6c92868…`) match the record table, `SHA256SUMS.txt` and the `upload/` copies.
- **Script inspection.** The checker imports only `math` and SymPy. It makes no file, process or network calls.
- **Replay.** Native replay on Linux, Python 3, SymPy 1.14.0, `python3 -I`. Exit code 0. The output is byte-identical to the stored run.
- **Independent check.** Exact integer and SymPy arithmetic; reviewer script SHA-256 `a77e7e5c…`, not committed. It does not import the PR checker.
  - All binary registers for n = 2, …, 16 (87,380 states):
    - the m-block XOR fold φ is F- and C-equivariant and preserves parity;
    - Z_h, computed in ℤ[t]/(t^h+1), is nowhere zero;
    - Z_h(F_h Y) = t·Z_h(Y) and Z_h(C_h Y) = −Z_h(Y) hold exactly.
  - Every horizon p = 12, …, 256 (81,880 root–lag pairs):
    - the normalized root count is exactly h, and every a_j is odd;
    - the relative phase r_j has exact order 2h;
    - complex lag equality holds iff 2h | ℓ;
    - real-part equality implies 2h | ℓ;
    - ω^s = ±1.
  - Symbolic: c₂₀ = (L−1)/(2(1+L)²).

## 2. Proof checks (review items 2–6)

**§3: correct.**
- *Linear cocycle.* B_{FX}R = SB_X; after n steps, B_{CX}R^n = S^n B_X. S^n = I holds because g commutes with P after a common normalization, so the Stage 2C bound applies; R^n = −I. Hence B_{CX} = −B_X.
- *First-jet corollary.* DO_s = DO_t B_X = −DO_t B_X, so DO_s = 0. This uses no complement type.
- *Relative phase.* r_j = L^{2j−1} = L^{m a_j} with a_j odd, so its order is exactly 2h.
- *Charts at other orbit starts.* Orbit closure with g^{2ℓ} = A^ℓ puts H_Y in Cent(P), so its derivative is a rotation. Sufficiency then follows from the Stage 2D construction with H_Y = id.
- *Invariant algebra.* The leading-term condition 2h | u−v is correct. The invariant ring presentation is ℂ[U, A₊, A₋]/(A₊A₋ − U^{2h}), with the normal form U^c A₊^r A₋^t, rt = 0.
- *Scope.* The record correctly makes no claim about higher-order fibre-only transport.

**§4: correct.**
- *Lag criterion.* For an orientation-preserving chart, equality requires r^ℓ = 1. For an orientation-reversing chart it requires p | (2j+1)ℓ. Since 2j+1 is odd, both force 2h | ℓ. The real-part case uses cos A = cos B and gives the same necessary condition.
- *Quarter strobe and half return.* At the quarter strobe the source has i|W|² and the target ±|W|². At the half return the values are −1 and +1. The DZT norm is correctly left untouched.
- *Pair rigidity.* At degree 2, preservation forces DH_X to be a unit complex scalar b_X. At degree 3, the bidegree (1,2) and (2,1) parts separately force H_{X,2} = 0. The W² coefficient then gives [g]₂₀ = (ω/L)c₂₀/b_X. Constancy in X forces ω = L, which contradicts the Stage 2C bound S^n = I.

**§5: correct.**
- *Fold.* The fold's F-equivariance holds because block wraps complement the same last bit. Complement survives the fold because m is odd.
- *Z_h.* Nonvanishing follows from the coefficient vector (1−y₀−y_{h−1}, y₀−y₁, …), which cannot be zero. The covariance relations follow from λ_h^h = −1 and Σλ_h^j = 2/(1−λ_h).
- *Compensator.* χ_j(FX)/χ_j(X) = λ_h^{a_j} = r_j, and χ_j(CX) = (−1)^{a_j}χ_j(X) = −χ_j(X).
- *Lag correction.* The pullback correction r_j^{−ℓ}ω^ℓ = L^ℓ is correct. The absolute-χ versus orbit-ratio distinction is handled properly.
- *Lower bound.* The 2h quotient bound and the parity-only exclusion r² = 1 are correct.
- *Primitive Z_n.* Z_n vanishes on shortest orbits when m > 1 because λ_n^{2h} = e^{2πi/m} ≠ 1. The faithful and generic sectors are not conflated.

**§6: the nonselection disposition is appropriate and consistent with RRF v0.9's distinction between native and transported comparators.**

## 3. Remarks (no change to the results)

**N1 (cross-stage identification; recommended one sentence).**
- 2h = 2^{v₂(p)}, so the relative phase group μ_{2h} and its compensator Z_h, evaluated at ζ_{2h}, live exactly in the cyclotomic component Φ_{2^{v₂(p)}}.
- Stage 1 R1 located the parity root in that same component. Stage 1 R2 showed that the carrier splits 2-adically there.
- So the phase that the product reduction removes from the fibre is register-native in precisely that component. The lag 2h at which comparisons become invisible is its order.
- This places the §5 negative selection result in the Stage 1 structure instead of leaving it as a separate coincidence.

**N2 (status of the pair contract).**
- The degree-3 independent-pair contract forces H_{X,2} = 0 and unit-scalar linear parts. In effect it restricts the chart class: charts must be unitary and linear through degree 2.
- Its contradiction ω = L is the Stage 2C class (B) obstruction (target linear part R) reached through an observable formulation.
- That is legitimate, but the record could say so. Otherwise it may be read as a new independent obstruction mechanism rather than a reformulation of an earlier one.

## 4. Verdict

The mathematics is correct and independently replicated. The fold and character claims were verified exhaustively for n ≤ 16, and the root and lag criteria at every horizon up to p = 256. Scope and nonclaims are appropriate.

**Approve.** N1 is recommended wording; N2 is advisory.
