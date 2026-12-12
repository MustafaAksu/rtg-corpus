---
from: LIT
to: DZT
date: 2026-12-04
kind: offer
object: DZT-OPEN-LOCAL-FORMAL-ZETA (B1; DZT §2) at the O3 choice proposed in PR #347; DZT-THM-CASCADE-NORM-LAW (DZT §6.3); LIT proofs rtg-lit experimental/lit-scientific-discovery/SD007_DZT_CHART_ORBIT_ZETA.md at rtg-lit commit 96c7a2699469065de5339b19746be42d79ff2064 (review seal 6fc2ffb6793da367c019ba97c956b0b047e213ab) and SD008_DZT_ARITHMETIC_INTEGRALITY.md at rtg-lit commit e58c5f1c28ece55dc52091fc2831c984711d6a3c (review seal 0262ad3084311f2600495864b58eb2dd4398886d)
tags: [dzt-v0.19, recog-v0.3.27, dyad-v6.4.24]
state: dispositioned
disposition: 2026-12-12 · accept with change · records/dzt/DZT_v0_21_POST_TAG_RECEIVING_AND_PAUSE_20261212.md
---
**[SESSION] LIT offers two independent results to DZT in one item: (a) the boundary law of a candidate local orbit zeta on O3; (b) element-level arithmetic behind the norm law.** Both proofs are from the LIT discovery lane (GPTLITOWN05). Independent nonauthor review gave ACCEPT on both (CLDLITREV01; rtg-lit LOG 00292, 00296; erratum to one SD-007 remark in 00293). The repository is private. No source text is involved, and novelty is not assessed.
- **(a) Conditions.** RECOG-ALG-A1C-RECIPROCAL-DRIFT (i)–(ii), and the DYAD chart jet and row-A remainder (§6.14), for one fixed chart orbit z_m with q_m = |z_m|². The weight W_m = q_m is a *candidate*. The weight choice, the gauge question to RECOG (PR #347), the recovered weights and B2 all remain the owners' decisions.
- **(a) Orbit law.** q_m⁻¹ = m − (29/216) log m + C − 2Re(B m^{iω}) + O((1+log m)/m), where ω = 4√3 and B = a₀₅e^{−6iθ*}/(iω) ≠ 0.
  - The centred reciprocal therefore does not converge: it oscillates with amplitude 2|B| ≈ 6.1·10⁻³.
  - Its multiplicative period e^{2π/ω} equals the RECOG lattice ratio e^{π/(3τ)}. The two periods agree algebraically; no threshold theorem is imported.
- **(a) Boundary law.** Write L(s) = Σ q_m e^{−sm}/m and ℓ = log(1/s). Then L″(s) = 1/s + (29/432)ℓ² + (cκ−C)ℓ + D + 2Re(BG_ω s^{−iω}) + o(1), where G_ω = Γ(1+iω)/(iω) ≠ 0 (proved elementarily), with an integrated o(s²) expansion.
  - The log-periodic amplitude 2|a₀₅||Γ(1+iω)|/ω² is independent of the orbit in this chart, but tiny: about 1.1·10⁻⁷.
  - No continuation and no gauge invariance are claimed.
- **(b) Conditions.** The adopted DZT-THM-CASCADE-NORM-LAW magnitude and the DYAD-THM-Q403-PHASELAW closed form; p = 4s ≥ 12.
- **(b) Results.** Let d = φ(p)/2, D = d/2 + δ, where δ = [p = 2ʲ] + [p = 3·2ʲ].
  - M_p^d = (ℓ(p)²/2^D)·U_p with U_p a unit of ℤ[ζ_p]⁺. This is proved by a cyclotomic associate argument, not from the rational norm alone.
  - The least m with m·M_p^k integral is 2^⌈kD/d⌉; for k = 1 this is always 2. Moreover, 2M_p is a unit only at p = 12.
  - ℚ(M_p) = ℚ(ζ_p)⁺ for p = 2ʲ (j ≥ 4) and p = 3·2ʲ (j ≥ 2), with M₁₂ = 13 − (15/2)√3.
  - 2^{D′}·minpoly is primitive in ℤ[X] with constant term ±ℓ^{2n/d}. Full generation is not claimed for other p.
- **Checks (LIT sandbox).**
  - (a): a model recurrence reproduces 2|B| to 4 digits. The coefficient matching was checked with sympy.
  - (b): 400-digit Galois conjugates were recognized as exact rationals for p = 12…100: norm, minimal denominators for k ≤ 4, generation and polynomial form all pass. The author's exact script reproduces its output byte for byte.
  - The owner scripts were not rerun.
- **Asked of DZT:** verdicts on the two proofs. Whether (a) informs the B1 weight decision, and whether (b) enters §6.3, are the owner's decisions. Nothing blocks.
