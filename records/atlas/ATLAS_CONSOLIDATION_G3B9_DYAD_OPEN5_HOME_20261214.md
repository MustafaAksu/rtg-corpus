# G3-B9.11c.06 — DYAD OPEN 5 phase matching

GPTATLASOWN10 · CLAIM 00311 · DRAFT_UNAPPLIED · parent be373b701ce5146d5984a9cd7e7d24aa0f6e67eb

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Keep the OPEN 5 target clause at L556 ACTIVE. Preserve OPEN 2B as alias only. Link L370 for strict Lie-gauge a₁,a₂ and L371 for the specific G₋ value. Do not equate the alias angle with the full fitted phase. Distinguish the projection window U from the invariant disk and ISP coordinate. Keep observable and history dependence open.

### Owner boundary

DYAD L172 reports the leading Π₀ and intrinsic pieces closed. The archived open16_alias_phase.py gives Π₀=π−atan(√15) in its predecessor prescription. Its old a₂ OPEN label is superseded by OPEN 17 at L308 and L631, where a₁=559√15/4860 and a₂=86775991√15/755827200 in the strict Lie gauge. The OPEN 16 decomposition has structural scope. Its G₋(π/τ)=1/(1−iτ) is a specific window factor. GEN L1210 refers to that result only. RECOG L635 is a heuristic cross-reference. Neither supplies the missing Stage-B operator. The two literal OPEN 5 occurrences at Atlas L556 are an alias target and its own clause, counted once.

### [ALG] SESSION — a specified phase readout

Consider a fixed nonzero orbit on one certified NF6 row, conditional on R9. Index by six-step blocks m. Use primitive Q_m, a fixed finite κ and the radial residual Q_m−1/(m+κ). On M≤m≤floor(M exp(2U)), U=π/τ, τ=2√3/3, put x=log(m/M)−U. Fit the unscaled residual by m^(−3/2) Re(b exp(−iτx)) with equal weights per block and unrestricted real sine and cosine coefficients. This defines one observable, distinct from the archived grid search over κ and phase. There is no identification with the full Π.

The normalized jet gives q_next=q−q²+O(q³). Contraction and reciprocal summation give 1/q_m=m+O(log m). R9 on the restarted orbit gives Θ_z(m)=Ψ∞−τ log m+O(log m/m). By DYAD L817, Q_m=q_m+D₃(z_m)+O(q_m²). Thus for β=Ψ∞−τ(log M+U),

    m^(3/2)(Q_m−1/(m+κ)) = Re(a exp(−iτx)+d exp(−3iτx)) + O(log M/√M),
    a = (−5−i√3) exp(iβ)/6,       d = (1+i√3) exp(3iβ)/12.

The initial condition enters through Ψ∞, with the lift convention of DYAD L843. This readout retains no extra record history. The shift κ is held fixed as M grows.

### Projection on a full log-period

The equal-block loss gives weight m^(−3) on the scaled signal. Since dm=m dx, its limiting normalized measure is proportional to exp(−2x) dx. Write G_k for the mean of exp(2ikτx). Direct integration gives

    G_k = 2 sinh(λ_k U)/(λ_k sinh(2U)),   λ_k=−2+2ikτ,
    G_k = 1/(1−ikτ) at U=π/τ.

In particular G₁ reproduces the owner alias factor. Multiplying the real residual by 2 exp(iτx) and averaging gives the normal equation for the leading coefficient displacement δ=b−a,

    δ + G₁ conjugate(δ) = G₋₁ d + G₂ conjugate(d).

The determinant is 1−|G₁|²=4/7. Inverting gives

    δ(β) = A d + B conjugate(d),
    A=(6−8i√3)/19,       B=(51−8i√3)/133.

These equations concern the limiting projection at the moving phase β. More precisely the sampled coefficient is a+δ(β)+O(log M/√M). The normalized Gram and moment sums are Riemann sums in m/M on a fixed compact interval, with O(1/M) error uniform in β for the trigonometric part. The determinant stays bounded away from zero for large M. The orbit remainder therefore contributes at most its stated order.

Since |A|=2√57/19, |B|=√57/19 and |d|=1/6, the sharp envelope is

    √57/114 ≤ |δ(β)| ≤ √57/38.

Both extremes are attained as β varies because the relative phase winds six times. The lower bound concerns the leading complex coefficient displacement, not the angle or every finite M. Since |a|=√7/3 exceeds the upper bound, the relative phase is well-defined. At β=0 it lies in (0.159,0.160) rad and at β=π/6 in (−0.135,−0.134) rad. A single orbit approaches either phase modulo 2π along integer window starts: round exp((Ψ∞−β+2πj)/τ−U) to a nearest integer as j grows. Thus no constant angular correction works for all late windows of this specified fit.

### Removing the leading leakage

Weight each squared unscaled residual by m². This gives m^(−1) weight on the scaled signal and uniform dx in the limit. The nonconstant moments vanish over the specified full period, so the first harmonic alone recovers a up to O(log M/√M). A joint first-plus-third fit under the original weights also recovers a to that order by linear independence. Neither remedy establishes the historic fit or gauge-independent transport.

### [NUM] Finite comparison

For the primitive orbit (ρ₀,η₀)=(0.04,0), κ=625, compare the complex first coefficient in one- and two-harmonic fits under the same loss. Ordinary and m²-weighted gaps respectively are

| Block range | Ordinary | m² weighted |
|---|---:|---:|
| 256–59075 | 0.033899 | 0.00008047 |
| 1024–236302 | 0.157333 | 0.00001497 |
| 4096–945211 | 0.252287 | 0.00000601 |

These are floating-point illustrations. Some ordinary gaps lie outside the limiting envelope because the finite signal need not yet have the asymptotic third-harmonic amplitude. The gaps compare two fitted coefficients, not error against known orbit truth. The script also checks sampling separately on a synthetic leading profile.

### Reproduction

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open5_session_check_20261214.py` with Python 3, SymPy, NumPy and python-flint 0.9.0. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open5_home_20261214.json` for 15 algebra and interval checks, numerical diagnostics and source pins. The checks do not prove the asymptotic argument. DRAFT_REFERRAL_NOT_SENT to DYAD: review the chosen observable, alias orientation and limits separately from the owner projection convention.

49 prior files and 70 distinct DYAD identities verified. One lifecycle proposal yields 71/155, leaving 9 lifecycle and 75 artifact identities. Global draft count 476/725 including three UNVERIFIED, 249 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
