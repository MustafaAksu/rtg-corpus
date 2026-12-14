# G3-B9.11b.28 — DYAD-THM-OPEN3-PHASE-OFFSET-BOUNDS

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00263  
Parent 4792949f9b0fe9b2799b14ae8502fdf710212b20 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L378. Explicitly pair radii 1/20 and 1/40 with each row, use the principal branch, and show A₁+K₁r as the pre-rounding bound. The displayed K₀ is its outward ceiling at three decimals.

[THM] DYAD v6.4.24 §6.14 L850–856. Let s=|z|, q=s², 0<s≤r. The bounded quantities in order are |Δ₀|/s, |Δ₀−Δ₁|/s², |Δ₀−Δ₁−Δ₂|/s³. These are static NF6 chart bounds. No R9 memory hypothesis enters them.

| Radius | Status | K₀ | K₁ | K₂ |
|---|---|---:|---:|---:|
| 1/20 | Adopted | 1.101 | 1.382 | 1.323 |
| 1/20 | SESSION | 0.795738775 | 0.078243966 | 0.141378367 |
| 1/40 | Adopted | 1.066 | 1.341 | 1.282 |
| 1/40 | SESSION | 0.793691245 | 0.074586755 | 0.136468315 |

## Reconstruction of owner ceilings

[ALG] Rebuild the 23-term h using the hash-pinned P3 reconstruction. Put g=(h−z)/z and u=(|h|²−q)/q. Use coefficient-modulus sums by degree to majorize g and u by G(s) and U(s). The latter uses the complete degree-12 product before division by q. Both rows give G<1/16 and U<1/2.

For either majorant x=x₁s+x₂s²+… the residual majorants after first and second order for the logarithm are

- R₁(x)=x−x₁s+x²/[2(1−x)]
- R₂(x)=x−x₁s−x₂s²+(x²−x₁²s²)/2+x³/[3(1−x)].

Divide Rⱼ(G)+τRⱼ(U) by s^(j+1), with τ=2√3/3. Nonnegative coefficients give endpoint bounds. Rounding up to thousandths recovers the stated K₁ and K₂. With A₁=(√57+2√219)/36 and the stated K₁, the two pre-rounding K₀ values are approximately 1.10096476692134 and 1.06538976692134. The adopted decimals are upward ceilings. This is a display clarification, with no change to the inequalities.

## Signed logarithm estimate

[ALG] [SESSION] For z=s exp(iθ), use Δ₀=T(Log(1+g)), where T(v)=Im v−2τ Re v. This follows from 1+u=|1+g|². The operator norm is √(19/3). Write g=Σgₙ(θ)sⁿ using the exact NF6 coefficients. Differentiating the logarithm in s gives the signed Laurent polynomials

Cₙ=gₙ−Σ_{k=1}^{n−1}(k/n) Cₖ g_{n−k}.

Compute through n=8 in Q(i√3). The real harmonics of T(Cₙ)/√3 have parity n and frequency at most 3n. The first two match the adopted Δ₁ and Δ₂ after restoring powers of s. For n=1,2,3 substitute exp(iθ)=(1+i√3 t)/√(1+3t²) on a half-circle. Opposite directions have equal magnitude by parity. With D=3n the result for T(Cₙ) is √3 pₙ(t)/(1+3t²)^(D/2). The evidence JSON stores all three rational polynomials.

For each proposed upper limit bₙ the script proves bₙ²(1+3t²)^D−3pₙ² positive by exact real-root counting, positivity at zero and a positive degree-2D leading coefficient. The latter covers the vertical direction. The limits are 0.791826576, 0.071175047 and 0.131727567. For n=4,…,8 use Fourier coefficient modulus sums after the signed combination.

For the remaining tail use √(19/3) times the sum of the degrees above eight in Gᵏ/k for k=1,…,8 plus √(19/3)G⁹/[9(1−G)]. Call this E(s). Then for j=0,1,2 a sufficient Kⱼ is

(Σ_{n=j+1}⁸ bₙ rⁿ + E(r))/r^(j+1).

All retained powers are nonnegative after division, so each row covers its entire punctured disk. Rational upper square roots and upward rounding at nine decimals give the SESSION table. No optimality claim follows.

## Checks and boundaries

[NUM] Direct floating-point evaluation of the chart on 4096 angles at each of r, r/2 and r/4 per row yielded maxima (0.791922, 0.074894, 0.138728) and (0.791892, 0.073036, 0.135192). These are diagnostics only.

[OPEN] RECOG v0.3.27 L687 and L1177 retain the .23 K₀ import, separate from T1 and T2. The .22 and .23 bound blocks match .24 L850–856. The .15 tag returned 404. Preserve the historical reviewer receipt as reported. The frozen intake lists the original P4 offset script, certificate and numerical illustration as missing. New calculations do not authenticate the historical replay or its controls.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_phase_offset_bounds_session_check_20261214.py` from repository root with SymPy 1.14.0. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_phase_offset_bounds_home_20261214.json` for exact witnesses, input identities and all 36 passing session checks.

Same-session verification, independent acceptance pending. DRAFT_REFERRAL_NOT_SENT for sharper rows and K0 display. No receiver substitution, offset-memory or artifact disposition, owner edit, source repin, new RID or original-finding closure.

[OPEN] DYAD 50/155 draft dispositions, 105 remaining (15 claim/local, 15 lifecycle, 75 artifacts). Inherited 454 + 1 = 455/725 including three UNVERIFIED cases. Remaining 270 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-OPEN3-ASYMPTOTIC-PHASE.
