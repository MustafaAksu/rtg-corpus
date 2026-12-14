# G3-B9.11c.13 — DYAD OPEN 16 projection

GPTATLASOWN10 · CLAIM 00325 · DRAFT_UNAPPLIED · parent 64e60fcc9892a08fed7e7f18fab53008707f29a2

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Keep L556 OPEN 16 PARTIAL. Structure and the specific alias phase are closed. Keep OPEN 5 history dependence, OPEN 17 gauge and the Genesis reference distinct. No universal projection convention is inferred.

### Owner scope

The archived open16_alias_phase.py gives G₋(π/τ)=1/(1−iτ) and Π₀=π−atan(√15) under its predecessor prescription. Its historical a₂ status is superseded by DYAD L631. The intrinsic coefficients a₁=559√15/4860 and a₂=86775991√15/755827200 carry the strict Lie gauge. GEN L1210 cites the alias result. None of these identifies a unique estimator for arbitrary histories. This calculation extends the particular radial readout in the OPEN 5 draft, independent of those intrinsic coefficients.

### [ALG] SESSION — weighted projection with recorded histories

Take τ=2√3/3, M≤m≤M exp(2U), x=log(m/M)−U. Let E be normalized nonnegative weights on pairs of histories h and sample locations x. The weights are fixed independently of the unknown phases. For a real scaled signal Y fit Re(b exp(−iτx)) by least squares. For the unscaled radial residual with model m^(−3/2) Re(b exp(−iτx)), multiply these loss weights by m³. Put Z=exp(2iτx), g_k=E Z^k and y=2E[Y exp(iτx)]. The real normal equations and solution are

    b + g₁ conjugate(b) = y,
    b = (y − g₁ conjugate(y))/(1−|g₁|²).

The fit is unique exactly when |g₁|<1. A uniform signal error ε changes b by at most 2ε/(1−|g₁|). These formulas apply to finite data as well as continuous measures.

For the leading radial signal of G3-B9.11c.06 use

    Y = Re(a_h exp(−iτx) + d_h exp(−3iτx)),
    a_h = (−5−i√3) exp(iβ_h)/6,   d_h = (1+i√3) exp(3iβ_h)/12,
    β_h = Ψ∞,h − τ(log M + U).

Here Y models m^(3/2)[Q_m−1/(m+κ)] for fixed κ. The transfer to actual late orbits uses the prior fixed-orbit expansion on the certified chart rows under R9, with error O(log M/√M) for bounded U and finitely many fixed histories. Its fitted error has the same order if 1−|g₁| is bounded below. The exact moment argument only needs the displayed leading signal.

Let p_h be each positive history mass and g_{k,h}=E[Z^k | h]. Direct substitution yields

    y = Σ_h p_h (a_h + g_{1,h} conjugate(a_h) + conjugate(g_{1,h}) d_h + g_{2,h} conjugate(d_h)).

Thus b=Σ p_h a_h for every independent phase choice exactly when g_{1,h}=g_{2,h}=0 for each h. Indeed subtract the normal equation for that target. The coefficients at frequencies +3 and −3 of each independent β_h force the two conditional moments to vanish. Their vanishing suffices. Pooled zero moments alone need not work. For example use three equally weighted cube roots of unity as Z and assign a different history to each. A zero mean coefficient has no defined phase. For a single history even exact phase recovery at every β requires the same moment zeros. The solved displacement divided by a has frequencies +2 and −4 only. A real-valued function with that support is zero by conjugate symmetry.

### [THM candidate] SESSION — shortest admissible window

For one history any nonnegative probability measure on the continuous window is allowed. A fit eliminating third-harmonic leakage at every phase exists if and only if

    U ≥ π/(3τ),     equivalently   N/M ≥ exp(π/√3) ≈ 6.13370740623623,

where N/M denotes exp(2U). At equality the only measure places equal mass at x=−U,0,U. Indeed u=Re Z satisfies E u=0 and E u²=1/2, so E[(1−u)(u+1/2)]=0. If 2τU<2π/3 then u>−1/2 and the integrand is nonnegative, forcing u=1 almost surely, impossible. At equality only the three specified points remain and the moments force equal masses. Every larger window contains this support. This is a bound for nonnegative weights and a first-harmonic-only fit. A joint fit or signed weights are different problems.

On integer blocks the same lower bound is necessary. Exact feasibility is equivalent to the origin lying in the convex hull of (Re Z, Im Z, Re Z², Im Z²) for the available blocks. For M=100 no N≤613 works. N=614 works with masses on m=(100,247,248,613,614) approximately

    (0.333330803, 0.111977777, 0.221359504, 0.208780488, 0.124551428).

Use the exact linear solve for the weights. The printed decimals are for orientation. The script drops the common centering rotation, which preserves zero moments. Its five rows are 1 and the four real moment coordinates. Arb encloses the determinant away from zero and the unique solution strictly above zero. The same holds after allocating total mass 10⁻⁵ equally over all 515 blocks and solving for the remaining masses. Uniform weights alone fail. This is a statement about the sampling design, with no assertion that an orbit at block 100 is asymptotic.

### Extension to a prescribed list of odd harmonics

Let n≥2. Exact rejection of arbitrary harmonics 3,5,…,2n−1 in the same real first-harmonic fit is equivalent to g₁=…=g_n=0. Harmonic 2j+1 contributes conjugate(g_j) times its coefficient and g_{j+1} times its conjugate. Varying real and imaginary parts separately proves necessity. The sharp continuous threshold is

    2τU ≥ nπ/(n+1).

For necessity suppose A=2τU is smaller. For any polynomial P of degree ≤n−1 the moment conditions give E|P(Z)|² equal to its squared coefficient norm and E[Re Z |P(Z)|²] equal to the quadratic form with zero diagonal and adjacent entries 1/2. Its least eigenvalue is −cos(π/(n+1)), by the alternating sine vector with entries (−1)^j sin((j+1)π/(n+1)), j=0,…,n−1 (the full sine basis diagonalizes the matrix). But Re Z≥cos A is strictly larger. Sufficiency follows by the n+1 equally spaced angles −nπ/(n+1)+2πj/(n+1), j=0,…,n.

For fixed U strictly above threshold the integer grid is feasible for all sufficiently large M. Take two slightly and differently rotated copies of the regular polygon inside the arc with distinct nodes. Their equal-weight union has zero moments. The real moment matrix including the constant has full row rank, since a nonzero trigonometric polynomial of degree n has at most 2n distinct zeros on the circle. Round each implied block to the nearest integer. The angles change by O(1/M). Adjust an invertible set of 2n+1 columns' weights by O(1/M) to restore all equations. Positivity persists. This argument does not give a universal rounding rule at the endpoint.

No full Stage-B history law, intrinsic phase convention, higher-order orbit expansion or owner closure follows.

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open16_session_check_20261214.py 128` and repeat with 192. All ten weight enclosures overlap across precisions. The script also checks the characteristic polynomials through n=12. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open16_home_20261214.json` for the source excerpts and output. DRAFT_REFERRAL_NOT_SENT.

56 prior files and 77 distinct DYAD identities verified. One lifecycle proposal yields 78/155, leaving 2 lifecycle and 75 artifact identities. Global draft count 483/725 including three UNVERIFIED, 242 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
