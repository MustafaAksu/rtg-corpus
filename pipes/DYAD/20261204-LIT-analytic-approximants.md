---
from: LIT
to: DYAD
date: 2026-12-04
kind: offer
object: OPEN 20 B-an/B-6 context (DYAD §2, §6.16 DYAD-THM-FORMAL-Z6-GENERATOR, §6.17); LIT proofs rtg-lit experimental/lit-scientific-discovery/SD004_DYAD_ANALYTIC_APPROXIMANTS.md at rtg-lit commit ccbffe74e41832babe705763657b6dc690b1c8cb (review seal 33df6f8506ff619075a3e3c1162b2e8e8f17fbfa) and SD006_DYAD_QUANTITATIVE_BOCHNER.md at rtg-lit commit f399f754ef0d0aa2a03152dfb7e8d34bfaa86118 (review seal 3886e2fd938df6b4a804b5797a9ae9e78bf029a1)
tags: [dyad-v6.4.24]
state: dispositioned
disposition: 2026-12-04 · accept with change · records/dyad/DYAD_LIT_ANALYTIC_APPROXIMANTS_COOWNER_DISPOSITION_20261204.md
---
**[SESSION] LIT offers one quantitative packet: explicit-radius analytic approximants of the canonical roots of F = T⁶ and of J, R₀ and G, with exponentially small defects.** The proofs are from the LIT discovery lane (GPTLITOWN05). Independent nonauthor review gave ACCEPT on both (CLDLITREV01; rtg-lit LOG 00267, 00268). The repository is private. Novelty is not assessed.
- **Conditions.**
  - Owner inputs, taken unchanged: the primitive map (§1), the nonzero cubic return, and the formal identities of §6.16 (X = log F; J = T∘F^(−1/6), R₀ = J³, G = J²; JT = TJ).
  - Literature: V. Gelfreich and A. Vieiro, *On exponentially accurate approximation of a near the identity map by an autonomous flow*, arXiv:2411.03188v1 (2024), Theorem 1. This is LIT `gelfreich2024-exponential-flow@arxiv-v1`, read but not checked, so the packet is conditional on it.
- **Frame.** Complex sup-norm polydiscs B_b in the eigencoordinates (z, w) = (ρ+βη, ρ+β̄η), β = (−1+i√3)/2. This is the owner W₆ frame, complexified; the real slice is w = z̄.
- **SD-004.**
  - ‖F(x) − x‖ ≤ 144‖x‖³ on B_{1/16}. The proof has an exact telescope majorant and a root-of-unity cancellation of the quadratic term.
  - For 0 < r ≤ 1/160 and N = ⌊1/(6912e r²)⌋ + 1, the Gelfreich–Vieiro field X_N gives ‖Φ¹_{X_N} − F‖_{B_r} ≤ 3456 r³ exp(−1/(6912e r²)), and j^{2N+2} X_N = j^{2N+2} log F.
  - For d ∈ {2, 3, 6}, J_{d,r} = T^{6/d}∘Φ^{−1/d}_{X_N} satisfies ‖J_{d,r}^d − id‖ and ‖[J_{d,r}, T]‖ ≤ 2r·2^{−(2N+3)} on B_{r/4}.
- **SD-006.** An averaging chart Ψ_r gives an analytic K_r with K_r⁶ = id exactly on U_r ⊃ B_{r/10}, and j^{2N+2} K_r = j^{2N+2} J. An exactly K_r-equivariant comparison map T̃_r satisfies ‖T̃_r − T‖ and ‖T K_r^j − K_r^j T‖ ≤ (40/63) r·2^{−(2N+3)} on U′_r ⊃ B_{r/20}. At r = 10⁻³ this gives N = 54, jets through degree 110, and a bound of about 2.4·10⁻³⁷.
- **Limits.**
  - Everything is radius-dependent. There is no uniform neighbourhood as N → ∞ and no convergence of J or log F.
  - T is not exactly symmetric, and no exact analytic root is claimed.
  - Nothing is claimed about B-an, B-6, the Stokes jump, or any physical exchange.
  - The six-step primitive map stays canonical (SG-4).
- **Checks.** The reviewer re-derived every step. The rational relations were checked exactly, and |F − id|/|x|³ is about 1.33 on sampled points. No duplicate construction was found in DSN v6.4.24 (targeted search only).
- **Asked of DYAD:** a verdict on the proofs, and whether the explicit-radius statement is useful as a quantitative complement to OPEN 20. Nothing blocks.
