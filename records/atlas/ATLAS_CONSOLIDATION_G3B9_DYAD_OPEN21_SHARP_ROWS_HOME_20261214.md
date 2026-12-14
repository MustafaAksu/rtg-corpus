# G3-B9.11b.31 — DYAD-THM-OPEN21-SHARP-ROWS

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00269  
Parent d96ac719a5c9af74d361d344c07245c9c81610ca · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L381. Keep RECOG-THM-R9-SHARPENED-ROWS as the explicit premise, the published K′, both primitive windows and the original OPEN21 result. Exclude the separate C7 rows. Distinguish S1 arithmetic from any R9 proof replay.

[THM] [assuming: RECOG-THM-R9-SHARPENED-ROWS] DYAD v6.4.24 §6.14 L894–904. Put s=|z|, W=h(z), w=|W|, Q=w². The same second-order form 𝒫₂ and primitive memory M_W as in the original OPEN21 entry obey

|M_W−𝒫₂(W)| ≤ K′w³+B w⁴ ≤ S w³,  0<w≤w_j.

## Owner result and reproduction

| Row | s cap | w_j | C′₂ | K′ | B=C′₂(256/225)² | Exact K′+B w_j | S |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1/20 | 3/64 | 259.2 | 3.951 | 1048576/3125 | 491991/25000 | 19.680 |
| B | 1/40 | 3/128 | 81.49 | 3.884 | 133513216/1265625 | 5363269/843750 | 6.357 |

Only the chart-memory error C₂q² changes in the owner proof. The adopted K′ values are used as published. NF-INV gives s≤16w/15 and the correct R9 window. Multiplication by (16/15)⁴ and upward rounding at three decimals give the displayed rows. The original R9 constants 517 and 163 still govern the separate baseline. RECOG-THM-R9-SHARPENED-ROWS-C7 is excluded.

[ALG] The S1 script SHA-256 matches DYAD L1193. The tag-file hashes for dyad-v6.4.23 and recog-v0.3.26 passed G0. RECOG v0.3.26 L660 equals v0.3.27 L660 verbatim. The positive run exited 0 with G0–G5 passing. C7, MIX, FLOOR, NOFACTOR and W2 each exited 1. All six JSON files and six stdout files matched the frozen SHA256SUMS.txt. The runner hash also matched. The script was invoked directly on the tag files. S1 verifies the constant substitution. R9 remains a theorem-level premise.

## Conditional SESSION alternatives

[ALG] [SESSION] Hold C′₂ fixed to the two values above. These calculations are proposals for review. The previous session's signed transport calculation is rerun from its pinned script, including 49 checks. It is not the superseded historical P5 script.

| Row | S1 published S | Previous signed transport with C′₂ | Refined cubic K′ | Refined quartic B | Refined single S |
|---|---:|---:|---:|---:|---:|
| A | 19.680 | 14.291144 | 0.420004 | 279.484851 | 13.520857 |
| B | 6.357 | 2.541014 | 0.373528 | 84.556508 | 2.355322 |

The two SESSION columns for single bounds use identical primitive windows and R9 constants. The refined calculation changes the lower estimate of w/s and bounds low-order harmonics together before summing the remaining moduli.

### Domain

Let g=(h−z)/z with degree-n radial coefficients gₙ(θ), and Gₙ their Fourier modulus sums rounded up. Then w/s=|1+g|≥1+Re g. With c=0.386711 bounding |Re g₁|, set

L(R)=1−cR−Σ_{n=2}^5 Gₙ Rⁿ.

For s≤R we have w≥s L(R). Starting at the owner cap r, replace R five times by the minimum of R and w_j/L(R) rounded up to 12 decimals. Each step retains every admissible primitive start. This is finite induction, with no fixed-point convergence assumption. Final caps are 0.047766354728 and 0.023654946243. The corresponding lower bounds on w/s are 0.981339276849 and 0.990807578234. Use the exact internal fractions for the arithmetic.

### Signed numerator

By T2 and the sharpened R9 statement the error equals qH(arg z)−Δ₀(z)−𝒫₂(h(z)) plus a remainder of modulus ≤C′₂s⁴, where H=c_iso+Λ₁. The preceding calculation constructs

N=Q²[qH−L₈−𝒫₂(h(z))]/√3,

where L₈ is the degree-eight radial truncation of Δ₀. It provides E(R) controlling the omitted log tail, with E(s)/s³ nondecreasing. All degrees below seven in N cancel. The coefficient at each radial degree n is a real trigonometric polynomial Nₙ. The new bounds on |N₇|, |N₈| and |N₉| are 0.192452, 0.400640 and 0.398322.

For each of those three polynomials and Re g₁, put t=tan(θ)/√3. Frequencies share parity, so a half-circle covers all magnitudes. With D the largest absolute frequency the real profile is p(t)/(1+3t²)^(D/2). For each stated bound b the script proves b²(1+3t²)^D−p(t)² strictly positive by exact real-root counting, positivity at zero and the positive leading coefficient of degree 2D for the vertical direction. The JSON stores the four rational witnesses.

Let U be the sum of bₙ R^(n−7) for degrees 7–9 plus the modulus sums at higher degrees weighted by R^(n−7). Clearing Q² and dividing by w³ gives the sufficient coefficients

K′ = √3 U/L(R)⁷ + E(R)/(R L(R))³,   B = C′₂/L(R)⁴.

Round each upward to six decimals before rounding K′+Bw_j upward to six decimals. Since the shifted powers are nonnegative the bounds hold across each entire row. The refinements are conditional and no optimality claim is made.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_open21_sharp_rows_session_check_20261214.py` from repository root with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open21_sharp_rows_home_20261214.json` for inputs, S1 replay outputs and the 36 passing SESSION checks.

DRAFT_REFERRAL_NOT_SENT. Same-session calculations, no independent receiving review, R9 Arb replay, historical P5 recovery, owner edit, repin, new RID, adoption or original-finding closure.

[OPEN] DYAD 53/155 draft dispositions, 102 remaining (12 claim/local, 15 lifecycle, 75 artifacts). Inherited 457 + 1 = 458/725 including three UNVERIFIED cases. Remaining 267 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-LPHASE-ROWA-REMAINDER.
