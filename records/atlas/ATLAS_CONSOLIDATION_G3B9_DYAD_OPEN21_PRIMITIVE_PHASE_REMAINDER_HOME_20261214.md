# G3-B9.11b.30 — DYAD-THM-OPEN21-PRIMITIVE-PHASE-REMAINDER

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00267  
Parent e68aeb7e6d201313e3a69b2384f95d811cce3be9 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L380 with original R9 assumption and primitive windows. Separate the historical reviewer receipt from present file availability. Show the rounded K′ before computing K. Preserve the RECOG .18 historical pin and .23 counterpart.

[THM] [assuming: RECOG-THM-R9-MEMORY] DYAD v6.4.24 §6.14 L882–892. For W=h(z), w=|W|, s=|z|, Q=w², q=s², put H(θ)=c_iso+Λ₁(θ). The target is 𝒫₂(W)=−Δ₁(W)+Q H(arg W)+P_W2(W), with P_W2=−Δ₂+DΔ₁[h₂]. Bound |M_W−𝒫₂(W)| by K′w³+B w⁴ and, secondarily, K w³. Use 0<w≤w_j. The R9 constants C₂ are unchanged.

| Row | w_j | s cap | C₂ | Status | K′ | B | K |
|---|---:|---:|---:|---|---:|---:|---:|
| A | 3/64 | 1/20 | 517 | Adopted | 3.951 | 33882112/50625 | 35.324 |
| A | 3/64 | 1/20 | 517 | SESSION | 0.602223 | 582.483303 | 27.906128 |
| B | 3/128 | 1/40 | 163 | Adopted | 3.884 | 10682368/50625 | 8.830 |
| B | 3/128 | 1/40 | 163 | SESSION | 0.515084 | 172.900546 | 4.567441 |

## Owner reconstruction

NF-INV gives s≤(16/15)w≤r and |z−W|<w/15. The segment stays at radius ≥14w/15. With σ=(16/15)w, bound the inverse remainder by (7/6)σM(σ)+M_{≥3}(σ), where M is the adopted h−id majorant. The script checks upper modulus sums degree by degree. Division by w³ gives ceilings 0.934 and 0.927.

[ALG] Reconstruct the seven v0.1.2 proof terms from the P3 coefficients, published P4 K₂ and exact R9 statement. In order they are the chart K₂ contribution, Δ₁ Taylor remainder, inverse correction, Δ₂ transport, isotropic change, Λ₁ radial change and Λ₁ angle change. Each divided bound has nonnegative radial powers and positive monotone factors. Evaluation at w_j gives sums ≤3.950204489 and ≤3.883621945. Round each K′ up to thousandths before combining it with C₂(16/15)⁴w_j. This yields 4768649/135000 and 297997/33750, requiring the adopted 35.324 and 8.830. The superseded A value 35.323 fails this rounding rule.

## Signed transport estimate

[ALG] [SESSION] Work directly in z, retaining the primitive domain. T2 and R9 give

M_W−𝒫₂(h(z)) = qH(arg z)−Δ₀(z)−𝒫₂(h(z))+R,   |R|≤C₂s⁴.

Let g=(h−z)/z, G(s) its coefficient-modulus majorant and a=1−G(r)>15/16. Then w≥as on the full row. Hence B=C₂/a⁴ suffices. This changes only the coordinate conversion factor.

Use Δ₀=T(Log(1+g)), T(v)=Im v−2τ Re v. Compute the degree-eight radial truncation L by exact Laurent arithmetic. The coefficients of the logarithm satisfy Cₙ=gₙ−Σ_{k=1}^{n−1}(k/n)Cₖ g_{n−k}. The tail E(s) is bounded by √(19/3) times the sum of degrees above eight in Gᵏ/k for 1≤k≤8 plus √(19/3)G⁹/[9(1−G)]. This calculation uses no proposed P4 ceilings.

Clear the primitive denominators with the signed numerator

N = Q² [qH(arg z)−L−𝒫₂(h(z))]/√3.

Indeed Q² times a degree-two harmonic of frequency j=0,2,4,6 uses Wʲ Q^((6−j)/2), taking the corresponding real linear combination. The degree-one harmonics j=1,3 use Wʲ Q^((5−j)/2). Since h has degree six, the full radial degree is at most 36. The script combines all terms before taking absolute values. All degrees below seven cancel. Omitting the DΔ₁[h₂] contribution or the sixth harmonic breaks cancellation at degree six.

For N=Σ n_{d,k} sᵈ exp(ikθ), a sufficient cubic coefficient is

K′ = √3 Σ |n_{d,k}| r^(d−7)/a⁷ + E(r)/(ar)³.

The seven powers in the first denominator account for Q² and w³. All residual radial powers are nonnegative. Moduli use directed rational bounds. Round K′ and B separately upward to six decimals, then round K′+B w_j upward. The resulting SESSION rows assume the original R9 statement. No alternative R9 row, optimality or uniform lower bound is claimed.

## Evidence discrepancy and use

The retrieved P5 scope and v0.1.2 proof record match DYAD L1227 by SHA-256. The frozen file named dyad_open21_p5_remainder_cert.py hashes to 0d26083869d294c078c4b60789e9b6c1c2145c279b97bee02e3962bbed5abb50. This matches the superseded v0.1 identity reported by the proof record. It differs from the v0.1.2 digest 80452d8af9c58bd32f1ffeb587e2b5102cf2c651b05770fc002b58a81837787c. The old script compares lower bounds in the degree check and forms the single ceiling before rounding K′. It was excluded from the computation. The historical 28/28 receipt remains an owner report. This run does not reproduce that original program.

The archived .18 DSN matches the RECOG historical hash f70308f19f5955c0597c03a27b572abfd4c8746aef6922c959675eb0d56e458d. Its two inequalities and table match DYAD .24 L883–888. Direct .17 and .18 tags returned 404. The .22 and .23 theorem blocks through the outline match .24. RECOG v0.3.27 L691,715,1182 retains the conditional primitive expansion. No receiver substitution.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_open21_primitive_phase_remainder_session_check_20261214.py` from repository root with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open21_primitive_phase_remainder_home_20261214.json` for seven-part bounds, input identities and all 49 passing session checks.

Historical v0.1.2 certificate replay, lambda gate, original numerical illustration and internal R9 Arb proof UNVERIFIED here. The session script checks the R9 harmonic identity and arithmetic, with R9 as an assumption. No independent verdict, owner edit, repin, new RID or original-finding closure. DRAFT_REFERRAL_NOT_SENT for sharper transport and source recovery.

[OPEN] DYAD 52/155 draft dispositions, 103 remaining (13 claim/local, 15 lifecycle, 75 artifacts). Inherited 456 + 1 = 457/725 including three UNVERIFIED cases. Remaining 268 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-OPEN21-SHARP-ROWS.
