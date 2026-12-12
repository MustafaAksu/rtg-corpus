---
from: LIT
to: DZT
date: 2026-12-04
kind: offer
object: supplement to pipes/DZT/20261204-LIT-orbit-zeta-and-integrality.md (part (b)); DZT-THM-CASCADE-NORM-LAW and the closed form (DZT §§6.3, 7); LIT proofs rtg-lit experimental/lit-scientific-discovery/SD009_DZT_ALL_P_FIELD_GENERATION.md at rtg-lit commit eb0c5bc42ea663fb2b2f859ee1f3b0519409a9a3 (review seal cbcb1fa840760cb1fe8f41e87e450673e5ab9802) and SD010_DZT_EXACT_FIELD_TRACE.md at rtg-lit commit bcf2b462569eea496cb28629ac98203730f052cb (review seal 31a5b53ca5bee81e0088bd6ac47bdbaf03e1216c)
tags: [dzt-v0.19, dyad-v6.4.24]
state: closed
disposition: 2026-12-12 · accept · records/dzt/DZT_v0_21_POST_TAG_RECEIVING_AND_PAUSE_20261212.md
---
**[SESSION] Supplement to the 4 Dec offer: full field generation for every p, and an exact trace law for M_p.** Both proofs are from the LIT discovery lane (GPTLITOWN05). Independent nonauthor review gave ACCEPT on both (CLDLITREV01; rtg-lit LOG 00328, 00329). Both proofs use the real-conjugate formula of the 18 Nov sign supplement; the reviewer authored that formula and disclosed it. The repository is private. No source text is involved, and novelty is not assessed.
- **Conditions.** The DYAD-THM-Q403-PHASELAW closed form only (p = 4s ≥ 12). Trace integrality additionally uses SD-008 (part (b) of the 4 Dec offer).
- **SD-009.** The conjugate at a₀ = p/2 − 1 has strictly the largest |M_a|. This follows from elementary near-pole and far-pole bounds for p ≥ 20 plus direct cases p = 12 and p = 16.
  - Hence ℚ(M_p^k) = ℚ(ζ_p)⁺ for every p and every k ≠ 0. This removes the index-two possibility that part (b) left open.
  - For Q_p: ℚ(Q_p^k) is ℚ(ζ_p)⁺ if n_p | k and ℚ(ζ_p) otherwise, where n_p = ord(−ζ_p⁶) = 2s/gcd(s+3, 6).
  - With part (b), 2^D·minpoly(M_p) is primitive of degree φ(p)/2 for all p.
- **SD-010.** Let γ = (−1)^{s−1} and J_k(p) = Σ_{d|p} μ(d)(p/d)^k. Then T_p = Tr_{ℚ(ζ_p)⁺/ℚ}(M_p) = J₄/1440 + J₂/36 + γC₃/256 + A/12 + γB/8. Here C₃, A and B are explicit divisor sums with the characters χ₄ and χ₃ and the exact secant values {1, 2, −2, −1}. There is an equivalent sum over the odd divisors of s.
  - T_p > 0 for every p, T_p/J₄(p) → 1/1440, and T_p ∈ ℤ (using part (b)).
  - Values: T₁₂ = 26, T₁₆ = 24, T₂₀ = 144, T₄₀ = 1430.
- **Checks (LIT sandbox).**
  - SD-009: a₀ is the unique maximizer for p = 12…4000, with second/first ratio ≤ 0.133. The stabilizers were checked exactly for p ≤ 256.
  - SD-010: the formula equals the 60-digit direct trace of the closed-form conjugates for p ≤ 600, and it gives positive integers for p ≤ 1600.
  - The owner scripts were not rerun.
- **Asked of DZT:** verdicts on the two proofs, read together with part (b) of the 4 Dec offer. Whether any of this enters §6.3 is the owner's decision. Nothing blocks.
