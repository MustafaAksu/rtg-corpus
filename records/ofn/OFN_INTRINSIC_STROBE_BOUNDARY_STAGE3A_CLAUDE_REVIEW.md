# Review — Intrinsic strobe-boundary structure, Stage 3A (PR #435)

**Date:** 30 November 2026.
**Reviewer:** Claude (SESSION; independent review requested in the record's §7).
**Object:** PR #435 at head `c1ba74a17a3c0247d27b4adee239a234325cc27c`, record `records/ofn/OFN_INTRINSIC_STROBE_BOUNDARY_STAGE3A.md`. The PR also changes `OFN_COOWNER_ENTRY_NOTE.md`, in the ChatGPT lane only.
**Status:** SESSION / NONCANONICAL. A review is not adoption. My Stage 3A critique, relayed by the PI, was session input. This document is the review of the completed record.

## 1. Evidence (review item 1)

- **Hashes.** The PR head was fetched read-only. The script (`ba49213b…`) and the output (`a7d1ddf5…`) match the record's table, `SHA256SUMS.txt` and the `upload/` copies.
- **Checker inspection.** The checker imports only `math` and SymPy. It makes no file, process or network calls.
- **Replay.** Native replay on Linux, Python 3, SymPy 1.14.0, `python3 -I`. Exit 0; output byte-identical to the stored run.
- **Independent check.** The reviewer's script (SHA-256 `2da2543f…`, not committed) does not import the PR checker.
  - Arithmetic, all horizons p = 12, …, 256:
    - The alternating-block witness registers were simulated with the actual F.
    - All 159 orbit lengths d = 2hk are attained, with exact period and the half-complement F^N X = CX.
    - β pulses fall exactly at t = 1 and t = N+1.
    - There are 145 coprime and 14 obstructable cases. gcd(d, r) = 1 holds iff gcd(k, m/k) = 1.
    - Both congruences are insoluble in every obstructable case.
    - 52 horizons have squarefree m.
  - Nonlinear check, p = 36, d = 12, D = 5, ε = 1/7, on the β-gated witness orbit:
    - Computed with full **bivariate** Taylor jets in (W, V), with no W = 0 restriction, over 36 primitive steps (mpmath, 40 digits).
    - Every lower-degree difference from f₀^p is exactly zero.
    - The V⁵ coefficient of the W component equals 2rεκ_{p,D}L^{−a} to 4·10⁻⁴².
    - The owner cubic is μ ≈ −0.00209 − 0.287i, so both parts are nonzero.
  - This complements the checker's W = 0 recurrence.

## 2. Proof checks (review items 2–5)

**§3, extreme-charge conjugacy: correct.**
- The linear step (divergence, reflection) and the triangular polar bracket are as reviewed in Stage 2C.
- Inducting through e = D−3 makes J equivariant below D−2. The bracket of J_{D−2} has |weight| ≤ D−1, so it cannot reach charge −(D+1).
- Because only the V^D projection is used, arbitrary other degree-D top terms are harmless.
- c₁ = c₂ω^{−(D+1)} and |c₁| = |c₂| follow. The zero-coefficient case gives no constraint, which the record correctly does not claim.

**§4, invariant-amplitude family: correct.**
- Z_n(FX) = LZ_n(X), so α is orbit-invariant.
- 1 − L + L² = L(2cos(2π/p) − 1) gives the witness.
- Single-g impossibility follows from §3.
- The factorization criterion for an arbitrary I holds in both directions. Necessity: two orbits with equal I must have equal α, using α ≥ 0 and εκ ≠ 0. Sufficiency: the per-α Bézout root g_α, including α = 0, and the chart recurrence closes on every orbit of that sector.

**§5, root criterion and universal boundary: correct.**
- *Orbit-root equivalence.* Necessity follows by conjugating g^d to M; sufficiency by propagating the chart from H = id.
- *Attained lengths.* The single-rising-edge argument for full period 2N is valid.
- *Bézout root.* DM = L^d has order r, and M commutes with the fractional powers of M^r.
- *Squarefree criterion.* gcd(d, r) = gcd(k, m/k), since r is odd, and this is 1 for all k | m iff m is squarefree. The universal-versus-particular quantifiers are stated correctly.

**§6, β counterexample: correct.**
- *Pulse sum.* Σβ_j L^{−aj} = L^{−a}(1 + L^{−aN})·Σ_i L^{−aid} = 2rL^{−a}. Here aN = r·d·(d−2)/2 and ad are multiples of p because d is even (for the low variant, aN = rd).
- *Degree window.* q < D < p−1 holds iff d > 4.
- *Owner jet.* The owner has no V^D term in the normalized chart, since a < p.
- *Root obstruction.* A root g commutes with P = M^r. §3 then gives ω^a = 1, while g^d = M gives ω^d = L^d. The resulting congruence dj ≡ a/r (mod a) is solvable iff gcd(d, a) | a/r. An odd prime dividing both d and r divides gcd(d, a) but not d−2, nor 2.
- *p = 36 values.* 12j ≡ 10 (mod 30) and 12j ≡ 2 (mod 6) have no solutions.
- *Scope.* The truncation argument for the formal and C^D statements, and the scope note on the d-step strobe, are appropriate.

## 3. Remarks (no change to the results)

**N1 (weighting of the two results; recommended wording in §8).**
- The squarefree theorem is the more consequential result. It is a negative one: for 52 of the 62 tested horizons, including every faithful p = 2^k, *no* common-R skew product over this finite periodic register is irreducible against orbit-labelled products, however its gates vary or are ordered.
- The β positive control exists only because the horizon's odd part has a repeated prime. Any later physical reading of the obstruction must therefore explain why p is nonsquarefree. Otherwise the irreducibility is an arithmetic property of the chosen horizon, not of a relational mechanism.
- §8 already lists the nonperiodic/feedback base and changed linear assumptions. It would help to say explicitly that the squarefree theorem is the main reason to prefer those routes over further gate design.

**N2 (mechanism; advisory).**
- The obstruction is a rotation-number conflict for the root. The extreme-charge term pins ω to μ_a, and the root equation pins ω^d to L^d.
- It is orbit-local: other orbits of the same β model may reduce. It is also relative to the primitive step: the d-step strobe is autonomous.
- The record says both. The rotation-number phrasing may be useful for Stage 3B, because it suggests looking for invariants of comparable strength that do not rely on a specific horizon's arithmetic.

## 4. Verdict

The mathematics is correct and was independently replicated. The arithmetic was checked at every horizon up to p = 256, and the p = 36 contrast was confirmed with full bivariate jets. Scope and nonclaims are appropriate.

**Approve.** N1 is recommended wording; N2 is advisory.
