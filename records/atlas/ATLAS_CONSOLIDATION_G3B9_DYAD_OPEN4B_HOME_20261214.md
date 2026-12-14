# G3-B9.11c.05 — DYAD OPEN 4b low-amplitude transition

GPTATLASOWN10 · CLAIM 00309 · DRAFT_UNAPPLIED · parent 28b5ef50a35899b68fe71989a4b3f58def17027f

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Retain OPEN 4b ACTIVE at L556. Specify the estimator, start family, window and alignment criterion before quoting a transition. At L543 retain FAIL with the owner qualifier not confirmed, not a general impossibility. Keep SG-7 at L563. The earlier label OPEN 13 is unrelated to the archived Lie-gauge entry.

### Owner boundary

DYAD L165 records a structural alignment question. SG-7 requires a specified window, and L839 excludes an automatic conclusion about C_est or κ_est from the spiral results. L1375 qualifies the itinerary-shift mechanism as unconfirmed. The lifecycle entry does not fix a complete historical estimator and threshold rule. Their identification is UNVERIFIED. The following calculation defines an explicit test and leaves OPEN 4b active.

### [ALG via IA] SESSION — a specified inverse-amplitude statistic

Take (ρ₀,η₀)=(0,√Q₀) on the positive η ray. In W coordinates the angle is θ₀=2π/3. Use primitive Q_m=|W(T^{6m}x₀)|² with block index m. For the half-open integer window [M,2M) define

    B_M(Q₀) = (1/M) Σ_{m=M}^{2M−1} (1/Q_m − m − 1/Q₀).

This is the intercept in a fixed unit-slope least-squares fit to reciprocal amplitude, minus its initial reciprocal value. Zero measures alignment with that initial intercept. All parameters and the window rule are fixed. No identification with a historical estimator is assumed.

At the same Q₀=1/2500 the exact primitive iterate gives

    −0.314755 < B₂₅₆ < −0.314754,
     1.855647 < B₅₁₂ < 1.855648.

Only the observation window changed. Both windows belong to the same forward orbit in the primitive contraction regime.

### [ALG] SESSION — scaling and the limiting profile

Set s=M Q₀ in I=[0.11,0.15], ε=√(s/M) and τ=2√3/3. Write D(θ)=D₃(exp(iθ)) for the unit-radius cubic profile from DYAD L817. Then, uniformly in C¹ with respect to s on I,

    ε B_M(s/M) = H(s) + O(M^(−1/2)),
    H(s) = D(θ₀) − ∫₁² √(1+su) D(θ₀−τ log(1+su)) du.

Proof from the discrete return. Use the fixed analytic NF6 chart W=h(z) for sufficiently large M, with q_m=|z_m|². Define y_m=z_m/ε. The analytic jet at L774–781 has no quartic term, so on compact y sets

    y₀ = exp(iθ₀)+O(ε),
    y_{m+1} = y_m + (s/M) μ |y_m|² y_m + O(M^(−2)),
    μ=−1/2−iτ.

The remainders and their first derivatives in s and y have these orders by analyticity and s bounded away from zero. The initial derivative estimate is in s. Row invariance and radial decrease keep y bounded. Direct substitution of

    Y(u,s) = exp(iθ₀)(1+su)^(−1/2−iτ)

into the difference equation at u=m/M leaves a C¹ residual O(M^(−2)). To see uniform derivative control, the differentiated recurrence bounds |∂_s y| at each step by (1+C/M) times its previous value plus C/M. On this bounded set the recurrence for the pair (y,∂_s y) is Lipschitz with factor 1+C/M by the analytic remainder bounds. Summing at most 2M steps gives y_m=Y(m/M,s)+O(M^(−1/2)) in C¹. In particular |y_m| remains bounded away from zero.

The scaled chart recurrence yields 1/q_{m+1}−1/q_m=1+O(ε²) in C¹, since 2 Re μ=−1 and q_m=ε²|y_m|². Thus the cumulative reciprocal correction up to 2M is O(1). The static chart identity gives

    1/Q_m = 1/q_m − ε^(−1) D₃(y_m)/|y_m|⁴ + O(1).

Subtract the m=0 identity and m, multiply by ε, and average. The initial contribution has positive sign. Replacing y_m by Y costs O(M^(−1/2)) in C¹. The last Riemann sum costs O(1/M) since the integrand and its s derivative are smooth on the compact rectangle. This proves the claimed profile without treating the comparison curve as the primitive orbit.

### [ALG via IA] SESSION — location and uniqueness

With c₁=(−5−i√3)/6 and c₃=(1+i√3)/12, D(θ)=Re Σ c_k exp(ikθ), k=1,3. Each averaged mode uses

    b_k=3/2−ikτ,    A_k(s)=((1+2s)^b_k−(1+s)^b_k)/(s b_k),
    H(s)=Re Σ c_k exp(ikθ₀)(1−A_k(s)).

Arb evaluation of the explicit derivative on 4096 and 8192 covering cells gives 1/5 < H′ < 1/2 on I. Strict opposite signs enclose its unique root

    0.125763496287 < s* < 0.125763496289.

The C¹ estimate gives a unique zero of B_M on Q₀∈I/M for all sufficiently large M. Its location obeys Q₀*(M)=s*/M+O(M^(−3/2)) for this statistic only. No effective onset M is asserted.

### Finite windows from the exact primitive map

| M | Lower s | Upper s |
|---:|---:|---:|
| 128 | 0.12901634 | 0.12901635 |
| 256 | 0.12800019 | 0.12800020 |
| 512 | 0.12731392 | 0.12731393 |
| 1024 | 0.12684442 | 0.12684443 |
| 2048 | 0.12652019 | 0.12652020 |
| 4096 | 0.12629476 | 0.12629477 |

Divide both columns by M for Q₀. For each row, direct endpoint evaluations have opposite signs and the derivative of B_M(s/M) is strictly positive on the displayed bracket. Thus each bracket contains exactly one zero. This finite check does not exclude other roots outside that bracket. Continuity and absence of zeros of Q follow throughout I/M for these windows from PRIM-CTR since 0.15/128<1/400.

The code encloses six successive Jacobians over each input rectangle, propagates its center separately, and uses the interval mean-value bound for the next block. It propagates the s derivative from (0,η₀/(2s)), differentiating the reciprocal and initial subtraction explicitly. All angle boxes are checked against the wrapping seam. Two precisions share the same implementation. The sign brackets and profile derivative are computer-assisted. The uniform C¹ argument needs separate mathematical review.

### Reproduction

Run from the repository root with Python 3 and python-flint 0.9.0.

```bash
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open4b_session_check_20261214.py
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open4b_session_check_20261214.py --alternate
```

See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open4b_home_20261214.json` for exact enclosures and source locators. DRAFT_REFERRAL_NOT_SENT to DYAD: compare this definition with any recovered historical protocol and review the uniform estimates before considering a scoped result.

48 prior files and 69 distinct DYAD identities verified. One lifecycle proposal yields 70/155, leaving 10 lifecycle and 75 artifact identities. Global draft count 475/725 including three UNVERIFIED, 250 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
