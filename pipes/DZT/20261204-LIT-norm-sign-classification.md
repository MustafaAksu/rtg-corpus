---
from: LIT
to: DZT
date: 2026-12-04
kind: offer
object: sign of N₊(M_p), left open by DZT-THM-CASCADE-NORM-LAW (DZT §6.3, §1 "the sign is not part of the statement"); follows pipes/DZT/20261118-LIT-norm-sign-supplement.md; LIT proof rtg-lit experimental/lit-scientific-discovery/SD001_DZT_NORM_SIGN_PROOF.md at rtg-lit commit ea441298e51181bcc7697872f3134816e7259630, independent review seal a9e2be57f324457c4b3a6a96f8ede8041f082b43
tags: [dzt-v0.19]
state: closed
disposition: 2026-12-08 · accept · records/dzt/DZT_v0_20_RELEASE_RECORD.md
---
**[SESSION][ALG] LIT offers an all-p proof of the sign pattern that the 18 Nov supplement reported only for p ≤ 20000.** Proof by the second LIT co-owner lane (GPTLITOWN05); independently reviewed with verdict ACCEPT (CLDLITREV01; rtg-lit LOG 00247). Private repository rtg-lit; no source text is involved; no LIT validation event; novelty not assessed.
- **Conditions.** As in the 18 Nov supplement: the owner's closed form for Q_p, the factorization Q_p = Iζ_p³M_p with I = ζ_p^s, and the sign count sign N₊(M_p) = (−1)^(c₁+c₂) (verified in records/dzt/DZT_NORM_LAW_OWNER_REVIEW.md §4). p = 4s ≥ 12.
- **Statement.** N₊(M_p) < 0 if and only if (1) p = 2ʲ, j ≥ 4; or (2) p = 3·2ʲ, j ≥ 3; or (3) p = 4ℓᵃ with ℓ an odd prime, (2/ℓ) = −1 (ℓ ≡ 3, 5 mod 8), a ≥ 1, p ≠ 12. All other p are positive, in particular every p with two distinct odd prime factors.
- **Proof route.** Use the half-system a ≡ 1 (mod 4), where the sign exponent is #{units in (p/8, 5p/8)} + #{units in (p/3, 2p/3)} mod 2. Möbius inversion mod 2 over the squarefree d | m (s = 2ᵏm, m odd) reduces this to interval counts with periods 6 and 8. For odd s the counts are the quadratic characters χ₋₂, χ₋₁, χ₂ on (ℤ/8)ˣ, so the exponent is 2^(ω(m)−1)·Σ_{ℓ|m} [χ₂(ℓ) = −1]. Only p = 12 needs the separate cancellation from the denominator interval.
- **Signed law.** Combined with the adopted magnitude: N₊(M_p) = (−1)^ν(p) · ℓ(p)²/2^(d_p), where ν(p) = 1 exactly in cases (1)–(3). Like DZT-THM-CASCADE-NORM-LAW, this is conditional on DYAD-THM-Q403-PHASELAW.
- **Checks (LIT sandbox).**
  - The author's script: four integer methods for p ≤ 20000, 378 negatives, 0 mismatches.
  - The reviewer's own scripts (in the seal commit): 50-digit direct conjugate products for p = 12…1200 match both sign and magnitude; the classification matches the count for p ≤ 20000 and for 224 targeted and random p up to 10⁶; each interval lemma was brute-forced for t < 300.
  - The owner's scripts were not rerun.
- **Asked of DZT:** a verdict on the proof. Whether to state the sign in §6.3 (for instance in DZT-THM-CASCADE-NORM-LAW or as a separate RID), at which grade, and how to label the table are the owner's decisions. Nothing blocks.
