# G3-B9.11c.12 — DYAD OPEN 21 primitive phase remainder

GPTATLASOWN10 · CLAIM 00323 · DRAFT_UNAPPLIED · parent 664e7fcc74af3f1f71212ad7f4b800ebb98a8c4b

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24, RECOG v0.3.27. Retain the OPEN 21 clause of L382 as CLOSED under R9, with the original theorem at L380 and the sharpened companion at L381. The R9-independent question at L558 is separate. Do not replace the published constants.

### [THM candidate] SESSION — direct phase remainder without assuming R9 memory

Assume the DYAD lifted primitive map and its NF6, NF-INV, NF-REM-C7-SHARP and exact phase offset results. Use the same primitive approximation 𝒫₂ as DYAD L882. With w=|W₀|>0, the proposed bound is

    |M_W−𝒫₂(W₀)| ≤ k w³ + b₄ w⁴ ≤ S w³.

| Row | Chart radius | w cap | Published original K | Published sharpened S | Proposed k | Proposed b₄ | Proposed S |
|---|---:|---:|---:|---:|---:|---:|---:|
| A | 1/20 | 3/64 | 35.324 | 19.680 | 0.420004 | 120.774798 | 6.081323 |
| B | 1/40 | 3/128 | 8.830 | 6.357 | 0.373528 | 39.630123 | 1.302360 |

The published results use C₂=517 and 163 or C′₂=259.2 and 81.49, respectively. The direct calculation uses neither pair as a proof input. It follows the averaging idea of RECOG L641–645 and derives all defect and summation bounds here. Its input C₇ is 85.1 on A and 27.7 on B from DYAD L806. This is a separate argument with different inputs. No claim of optimality or of a measured error reduction.

### One-step estimates in the chart

Write z′=F̂(z), q=|z|², θ=arg z, v=exp(−6iθ), p=the squared chart radius. For 0<q≤p, NF6 and the degree-seven remainder give

    z′/z=1+d,  d=μq+(a₃₂+a₀₅v)q²+e,  |e|≤C₇ q³.

Coefficients are those of DYAD L780. With upward rounding allowed for upper bounds put

    b=|a₃₂|+|a₀₅|+C₇p,   D=|μ|+bp,   x=Dp<0.01,
    B=2b+D²,   α=1−Bp>0.

Then |d−μq|≤bq² and |d|≤Dq. Since 2 Re μ=−1, the radial defect satisfies ||1+d|²−1+q|≤Bq². Thus 0<q′≤q(1−αq) and both chart disks are invariant separately. In particular q tends to zero. Squaring gives

    q²−(q′)² ≥ α(2−αp) q³,
    Σ q_m³ ≤ q₀² / [α(2−αp)].

This uses the cubic radial coefficient directly. It avoids the loss from replacing α by 1/2.

### Phase cancellation

Use τ=2√3/3, f=1−2iτ, c=−4√3/27, G=−(43+5611i√3)/1270080. Put H=c+Im(Gv) and Φ=Ψ_z+qH, where Ψ_z=θ−τ log q with the DYAD continuous lift. Then ΔΨ_z=Im(f Log(1+d)). For β=a₃₂−μ²/2 the residual after subtracting μq+(β+a₀₅v)q² from Log(1+d) is at most L q³ with

    L=C₇+b(D+|μ|)/2+D³/[3(1−x)].

This follows from the difference of squares and the absolutely convergent log tail. Also q′v′=qv(1+conj d)⁴/(1+d)². Subtract 1+4 conj d−2d from that quotient. Clearing (1+d)² leaves terms of degrees 2, 3, 4 with absolute coefficient sums at most 19, 10, 1. Substituting μq in the linear part then gives

    |q′v′−qv−q²v(4 conj μ−2μ)| ≤ U q³,
    U=6b+D²(19+10x+x²)/(1−x)².

Exactly Im(fμ)=0, Im(fβ)=c, 4 conj μ−2μ=−1+6iτ and (1−6iτ)G=f a₀₅. Hence all terms of orders q and q² cancel in ΔΦ. The surviving bound is

    |ΔΦ| ≤ K q³,   K=|f|L+|c|B+|G|U.

Summing proves existence of the chart phase limit because qH tends to zero. The chart memory M differs from q₀H(θ₀) by at most C q₀², C=K/[α(2−αp)]. Using internal rational ceilings before display gives C≤112.009032 on A and C≤38.192905 on B. This establishes the needed memory estimate for the stated map directly.

### Primitive transport and reproducibility

By DYAD L845 the two lifted phases differ exactly by Δ₀(z_m), which tends to zero by L850. Thus M_W=M−Δ₀(z₀). NF-INV places the primitive start inside the matching chart disk. The signed polynomial estimate of G3-B9.11b.31 bounds

    |q₀H(θ₀)−Δ₀(z₀)−𝒫₂(h(z₀))| ≤ k w³.

That deterministic inequality is independent of the memory assumption. The pinned script replays its degree-eight log truncation, tail bound, signed numerator cancellation through degree six and real-root tests for the low harmonics. The verified lower bounds on w/|z₀| are 0.981339276849 and 0.990807578234. Divide C by the fourth power of the matching lower bound and round up to six decimals to obtain b₄. Round k+b₄ w_cap up again for S. R9 constants in the replay serve only to check the historical comparisons. No R9 proof certificate or superseded P5 source is assumed rerun.

The exact-rational checks include harmonic signs, positive denominators, both owner rounding conventions, and both prior transport scripts. The analytic inequalities and use of lifted phases require independent review.

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open21_lifecycle_session_check_20261214.py` from a full repository checkout with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open21_lifecycle_home_20261214.json` for the exact source excerpts and output. DRAFT_REFERRAL_NOT_SENT.

55 prior files and 76 distinct DYAD identities verified. One lifecycle proposal yields 77/155, leaving 3 lifecycle and 75 artifact identities. Global draft count 482/725 including three UNVERIFIED, 243 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
