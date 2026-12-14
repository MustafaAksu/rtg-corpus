# G3-B9.11b.32 — DYAD-THM-LPHASE-ROWA-REMAINDER

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00271  
Parent f05f95775535ec84427b87615135878003f86d2d · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L385. State the primitive domain, increasing lift and distinct block-base and intermediate scopes. Preserve NUMGEN .22 and RECOG .23 pins, the .23 display correction and the separate bridge RID. Record new SESSION replay separately from historical combined checks.

[THM] DYAD v6.4.24 §6.14 L910–922. Let W=ρ−η/2+i√3η/2, Q=|W|², F=T⁶, τ=2√3/3. At each block base in U={0<Q≤1/625} the increasing lift advances by 2π−τQ+r with |r|≤(403/250)Q^(3/2). The one-step branch applies on U_T. Block bases stay in U by PRIM-CTR. The result uses primitive Q throughout and is independent of R9.

## Owner replay

The archive NUMGEN_v1_20_8_DRAFT_r3_REVIEW.zip holds the three code files and reference JSON under replay_inputs_dyad. The ZIP hash matches the upload record. All four members match L1230. Running dyad_numgen_lphase_rowA_cert.py in scratch produced a fresh byte-identical JSON (8697c6970bd908327c66ef2ce3b2d38386947899033ef7f720bc096c4c3ad4fa). Ten gates passed and N1–N6 all evaluated false as required. The L902 chain script passed all seven checks. Control D exited 1 on the bridge factor.

Preserve the .23 corrected outward displays c′_Q=0.36916, inner 1.51633, conversion 1.06253, outer 1.61115. The archived FIN calculation is approximately 1.6111209628541905. The theorem ceiling is 1.612. This replay covers the row-A certificate and decimal chain, excluding the separate P2B provenance and combined G14–G15 reviews.

## Direct primitive calculation

[ALG] [SESSION] Define C* as the supremum of |Arg(F_W(W)/W)+τs²|/s³ for 0<s=|W|≤R=1/25. The initial point may be any point of U, so the supremum covers the uniform all-block constant. The following enclosure uses the lifted primitive map directly.

**1.428488566 ≤ C* ≤ 1.428488571.**

### Lift and majorization

For a=7/6>2/√3 let Ψ(s)=s+(exp(as)−1−as)+(sinh(as)−as). The linear term is a unit rotation. The nonlinear multipliers of the exponential and sine remainders in W have modulus one. Both inverse coordinate linear forms have coefficient sum 2/√3. Thus Ψ dominates the homogeneous modulus sums, and S=Ψ iterated six times dominates F_W.

On the tube s<47/1000 the relative one-step deviation is at most (Ψ(0.047)−0.047)/0.047 < 0.033164. For this upper bound ε the script checks 36ε²<9(1−ε²). Hence six principal increments differ from 2π by less than π using arcsin ε≤ε/√(1−ε²). Individual increments are positive. This fixes the lifted sign and gives the principal return formula. The first six scalar orbit radii starting at R also stay below 0.047.

### Exact signed log and tail

Rebuild F_W through degree 16 in Q(i√3) with the hash-pinned tzw and qw helpers. Dividing by W and removing 1 yields the finite series V of radial degrees 2–15. Let G collect its coefficient-modulus sums and u=G(R). An upper bound T for the discarded relative tail at R is the directed upper S(R) minus its exact Taylor terms through 16, divided by R. The scalar exponential series is summed through 30 with tail bounded by four times term 31 for argument below one. Check u+T<1/2.

Compute log(1+V) by the radial recurrence Cₙ=Vₙ−Σ_{k=2}^{n−2}(k/n) Cₖ V_{n−k} with Fourier convolution. The imaginary quadratic term equals −τs². The cubic equals the registered Λ₃ in the primitive frame. For the neglected terms in the log use

[T/(1−u−T) + Σ_{j=1}⁷ (degrees ≥16 of Gʲ at R)/j + u⁸/(8(1−u))]/R³.

The first term follows by integration along the segment between the exact and truncated arguments. The rest bounds the finite-polynomial log beyond degree 15. Add coefficient-modulus bounds for imaginary degrees 11–15, divided by R³. These shifted nonnegative majorants increase with radius, so the endpoint bounds the disk. Total omitted normalized error ≤0.000000001791.

### Joint radius and angle enclosure

Use x=s/R and t=tan(θ/2)/√3. Then exp(iθ)=(1+i√3 t)²/(1+3t²). After removing s³ and √3, degrees 3–10 give a degree-seven polynomial in x with rational-function coefficients in t. Frequencies have magnitude at most 14. Multiplication by D=(1+3t²)¹⁴ gives degree at most 28 in t. For numerator coefficients pᵢ(t) in the power basis of x, form bⱼ=Σ_{i≤j} pᵢ binom(j,i)/binom(7,i). These are the Bernstein coefficients on [0,1].

For each j and both signs certify (1.428488569/upper(√3))D ± bⱼ > 0. The four angular charts t=±v and t=±1/v for 0≤v≤1 cover the full circle. In reciprocal charts use v²⁸ times the polynomial, including the endpoint at infinity. Conversion to degree-28 Bernstein form and exact midpoint subdivision produce strictly positive integer-scaled coefficients on every terminal interval. Convexity in x then certifies the bound. The JSON gives cell counts and depths.

At x=1 and t=167972/1000000, b₇/D gives the signed polynomial value. Its absolute value times a rational lower bound on √3, less the omitted error, supplies the lower witness. The upper endpoint uses the same omitted error added to the global cap. Both reported endpoints are outward rounded.

[NUM] At that witness direct six-step evaluation at 75 decimal digits gives 1.42848856845334. A local boundary stationary point near t=0.16797073372455 gives 1.42848856849349. Neither numerical value is used to prove the enclosure or uniqueness.

## Receiver boundary

The theorem and branch lines in .19, .22 and .23 match .24 L912–915. NUMGEN v1.21 uses the .22 statement on its explicit base disk. RECOG v0.3.27 imports .23. Do not extend the block claim to arbitrary starts in U_T outside U, GAP-LOCK, the distinguished angle, row B or an asymptotic memory claim.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_lphase_rowa_remainder_session_check_20261214.py` from repository root with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_lphase_rowa_remainder_home_20261214.json` for inputs, replay output and exact bounds.

Shared historical jet helpers. New SESSION proof and 49 algebra/domain checks await independent review. DRAFT_REFERRAL_NOT_SENT. No receiver substitution, separate bridge disposition, owner edit, repin, new RID or original-finding closure.

[OPEN] DYAD 54/155 draft dispositions, 101 remaining (11 claim/local, 15 lifecycle, 75 artifacts). Inherited 458 + 1 = 459/725 including three UNVERIFIED cases. Remaining 266 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-LPHASE-ROWA-BRIDGE.
