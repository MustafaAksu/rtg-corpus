# G3-B9.11c.03 — DYAD OPEN 3 scoped closure

GPTATLASOWN10 · CLAIM 00305 · DRAFT_UNAPPLIED · parent a35a5bb2f954e6bf248accad301dd783714a719a

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24, RECOG v0.3.27. Keep the OPEN 3 clause of L382 CLOSED WITHIN SCOPE. Make T1 ← R9 and T2 ← T1 explicit. Keep OPEN 21 separate. Qualify L390 amplitudes as measured-Q leading profiles versus model-Q regression. The recovered tool optionally repeats the fit on half windows. No fit validation.

### Owner lifecycle and placement

DYAD L145–151 closes three distinct obligations. Atlas L382 is a shared closed-module summary. The earlier index classified the literal as BODY_MENTION_NOT_HOME because it does not head the line. The scoped clause itself states the lifecycle verdict and points to its three components. Retain it as one shared lifecycle subrecord. Do not duplicate the theorem nodes or count OPEN 19 or OPEN 21 here.

| Component | Owner evidence | Boundary |
|---|---|---|
| 3a | Fit-free block residuals S_Q and S_Θ, exact leading terms and certified remainders, L814–831 | Use NF6 coordinates. Pair radii 1/20 and 1/40 with their own constants. S_Q differs from the primitive quintic increment. |
| 3b | L843–864, T1 gives equal asymptotic phases conditional on RECOG R9. T2 then gives M_W−M=−Δ₀(z₀). | Equal limits do not imply equal finite-start memories. R9 concerns C_z. Its (C₂,q_max) pairs are (517,1/400) and (163,1/1600). OFN IMP-O10-05 uses the isolated dyad edgewise on lock surfaces only. |
| 3c | L868–874, historical comparison documents a discrepancy. | No fit output is promoted. The recovered code is engineering evidence. |

OPEN 21 separately certifies the primitive-start W₀ remainder (v6.4.17, conditional on R9). The sharpened companion in v6.4.24 has its own premise. Neither is required to close OPEN 3. This batch leaves OPEN 21 in the residual inventory.

### [ENG] Recovered program and the amplitude distinction

The L1204 SHA-256 matches spiral_phase_fit.py. Lines 205–212 pass fitted Q values into the phase stage. Lines 115–126 use them in both the right-hand side and the quadratic regressor. Lines 232–241 allow an optional split-window repeat with another fitted Q. Each regression is single-window. The optional split does not establish stability. The script defaults to step normalization C=6 for p=6. Below C=1 is required for the six-step block counter. The separate comparison script and its numerical JSON at L1225 were not located by filename. The historical numerical replay remains UNVERIFIED.

### [ALG] SESSION — irreducible third harmonic for two different readouts

Fix one nonzero normalized orbit in a certified row. Let D and L denote the unit-radius angular profiles of D₃ and L_Θ at DYAD L817 and L820. Write θ_m=Ψ∞−τ log m, τ=2√3/3. From the normalized jet and remainder, q_next=q−q²+O(q³). Contraction gives q_m=O(1/m), so reciprocal summation yields 1/q_m=m+O(log m). R9 on the restarted orbit gives Θ_z(m)=θ_m+O(log m/m). The static chart offset gives Q_m=q_m+D₃(z_m)+O(q_m²). The angular increment in z is −τq_m+O(q_m²), and 3a adds L_Θ(z_m)+O(q_m²) for the primitive block angle. Consequently

    m^(3/2)(Q_m−1/m) = D(θ_m)+o(1),
    m^(3/2)(ΔΘ_W + τ Q_m) = L(θ_m)+τD(θ_m)+o(1).

In contrast, let Qfit=1/(m+κ)+m^(−3/2)U(θ_m) with U a first harmonic and bounded coefficients and κ. Then

    m^(3/2)(ΔΘ_W + τ Qfit) = L(θ_m)+τU(θ_m)+o(1).

Subtracting a bounded c_θ times either squared amplitude changes its scaled expression by o(1). The third harmonic is insensitive to U. The first harmonic of the fitted expression depends on U. The code reports the bare L coefficients before that addition.

| Scaled observable | Third harmonic amplitude | Limiting best first-harmonic RMS |
|---|---:|---:|
| Radial residual | 1/6 | √2/12 |
| Phase using measured Q | √4836/144 | √2418/144 |
| Phase using one-harmonic Qfit | 7/24 | 7√2/48 |

For these RMS values use integer blocks M≤m<M exp(2π/τ), weights (1/m) divided by their sum and refit arbitrary first-harmonic sine and cosine coefficients. In log(m/M) this sum converges to the uniform integral over one full log-period: the mesh tends to zero and the total difference between 1/m and log(1+1/m) is O(1/M). Convergence is uniform in starting phase by the bounded derivatives of the finite trigonometric basis. The two-column Gram matrix tends to I/2 and the third harmonic becomes orthogonal to the first. Its squared amplitude divided by two is the limiting minimum squared error. The o(1) terms vanish uniformly on these windows for a fixed orbit and bounded nuisance parameters.

This is a new diagnostic norm, not the recovered script's finite-window objective. It does not bound the historical fit with drifting parameters, explain a specific fitted c_θ, or establish which data the missing comparison script passed to its two-harmonic test. L874's measured-Q amplitudes agree exactly with L+τD.

### Verification

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_lifecycle_check_20261214.py` with Python 3 and SymPy. All 16 source and exact algebra checks passed. They do not verify the limit argument. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_lifecycle_home_20261214.json` for pins and evidence. The historical closure dates follow the current DYAD ledger. Earlier v6.4.14–17 tag pins were not independently verified.

DRAFT_REFERRAL_NOT_SENT to DYAD: preserve the historical comparison, qualify the distinction between the two observables and consider the weighted benchmark separately. No scientific adoption or claim closure by Atlas.

46 prior files and 67 distinct DYAD identities verified. One lifecycle proposal yields 68/155, leaving 12 lifecycle and 75 artifact identities. Global draft count 473/725 including three UNVERIFIED, 252 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
