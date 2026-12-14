# G3-B9.11b.29 — DYAD-THM-OPEN3-ASYMPTOTIC-PHASE

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00265  
Parent 6341b87bbf1f9acc7c436e415d818002cb84aca6 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L379. Preserve tied lifts, matching R9 windows and C_z scope. Distinguish the static identity, R9 limit, T2 sign and normalized-start memory from OPEN 21. Leading dominance is directional.

[THM] [assuming: RECOG-THM-R9-MEMORY] DYAD v6.4.24 §6.14 L859–864. Let m count six-step blocks on a single nonzero orbit with the adopted NF6 chart W=h(z), q=|z|², Q=|W|², τ=2√3/3. Use principal block increments and the initial tie Θ_W(0)=Θ_z(0)+D_Θ(z₀). Write Ψ_z=Θ_z−τ log q and Ψ_W=Θ_W−τ log Q.

## Owner transfer

[ALG] P4-0 gives Ψ_W(m)−Ψ_z(m)=Δ₀(z_m) as a real identity. NF-REM gives 0<q_{m+1}≤q_m−q_m²/2 and hence q_m≤q₀/(1+mq₀/2). The chart difference is bounded by K₀√q_m and tends to zero. R9 supplies convergence on C_z, so T1 transfers that limit Ψ∞ to W. No independent existence argument or comparator C_W^(h) is inferred.

Subtracting the starting values gives T2, M_W−M=−Δ₀(z₀). In particular |M_W−M+Δ₁(z₀)|≤K₁q₀ and |M_W−M|≤K₀√q₀. Write H(θ)=c_iso+Λ₁(θ), where c_iso=−4√3/27 and Λ₁=(43 sin 6θ−5611√3 cos 6θ)/1270080. Then

M_W=−Δ₁(z₀)−Δ₂(z₀)+q₀ H(Θ_z(0))+E,   |E|≤C₂ q₀²+K₂ q₀^(3/2).

This is evaluated at z₀=h⁻¹(W₀). OPEN 21 handles the distinct expansion in W₀. Use the original R9 rows. No SESSION improvements enter.

| Radius | q max | C₂ | K₀ | K₁ | K₂ | Bound on abs(E)/q₀^(3/2) | Tail coefficient |
|---|---|---:|---:|---:|---:|---:|---:|
| 1/20 | 1/400 | 517 | 1.101 | 1.382 | 1.323 | 27.173 | 2.938752104 |
| 1/40 | 1/1600 | 163 | 1.066 | 1.341 | 1.282 | 5.357 | 1.707127104 |

The last column bounds the absolute difference between Ψ_W(m)−Ψ∞ and Δ₁(z_m), divided by q_m. Restart R9 at z_m on the same lifted orbit. Its remaining memory is Ψ∞−Ψ_z(m). The coefficient is bounded by K₁+|c_iso|+amplitude(Λ₁)+C₂r². This checks both the sign and the domain at each restart.

## Conditional SESSION corollaries

[THM] [SESSION] [assuming: same owner hypotheses] Put e_m=Ψ_W(m)−Ψ∞, F(θ)=Δ₁(exp(iθ)) and B(θ)=Δ₂(exp(iθ))−H(θ), evaluating the homogeneous formulas at unit radius. The restarted memory identity gives

e_m=√q_m F(Θ_z(m))+q_m B(Θ_z(m))+O(q_m^(3/2)).

By the NF6 jet, F̂(z)=z+μqz+O(|z|⁵), with 2 Re μ=−1. Thus q_{m+1}=q_m−q_m²+O(q_m³). Reciprocation gives increments 1+O(q_m). Summing using the contraction bound gives 1/q_m=m+O(log m), so q_m=1/m+O(log m/m²) for each fixed start. R9 gives Ψ_z(m)=Ψ∞+O(q_m). Consequently Θ_z(m)=φ_m+O(log m/m), where φ_m=Ψ∞−τ log m. Smoothness of the angular profiles yields

**e_m=m^(−1/2) F(φ_m)+m^(−1) B(φ_m)+O(log m / m^(3/2)).**

This is an asymptotic estimate for each orbit. No uniform starting time is asserted.

### Accumulation and cancellation

For any target angle α, choose m_j as the nearest integer to exp((Ψ∞−α+2πj)/τ). Then φ_{m_j}=α−2πj+O(1/m_j). Every F(α) is a subsequential limit of √m e_m. Continuity and compactness exclude any other values. Since F(θ+π)=−F(θ), the accumulation set is exactly [−A,A].

For t=tan θ/√3 the squared profile equals (9+7t+55t²−15t³)²/[192(1+3t²)³]. The vertical value has magnitude 5/24. Exact root counting and a rational witness give

0.79182657553534 < A < 0.79182657553536.

The cubic has a single real zero. At either corresponding direction the chosen subsequence satisfies m_j e_{m_j}→B(α). In fact 0.15<B(θ)<0.37 everywhere by the coefficient sum of Δ₂ and the amplitude of Λ₁. Thus this particular subsequence has positive error of order 1/m_j. The full sequence has both signs and no positive uniform lower bound of order m^(−1/2). This also distinguishes fixed-direction dominance at the start from the winding phase along an orbit.

### Cumulative squared error

Squaring gives e_m²=F(φ_m)²/m+O(m^(−3/2)). The constant Fourier coefficient of F² is

[(17√3/36)²+(1/12)²+(7√3/72)²+(1/8)²]/2=311/864.

The other modes are ±2, ±4, ±6. For k≠0 the partial sums of m^(−1−ikτ) are bounded: the integral from 1 to N has bounded primitive x^(−ikτ)/(−ikτ), and the sum–integral error is bounded by the integrable derivative modulus. Hence

**Σ_{m=1}^N e_m²=(311/864) log N+O(1).**

The coefficient is independent of the starting phase. This formula concerns cumulative squared errors in the tied lifted phase. It does not assert a pointwise mean-square limit or uniform unweighted angular distribution.

## Pins and scope

RECOG v0.3.22 L705 and v0.3.27 L643 give identical R9 statements. DYAD §7 retains .22. RECOG v0.3.27 L689 imports the .23 transfer for A1a. R9 is upstream of the transfer, and A1a is downstream. OFN IMP-O10-05 remains edgewise on lock surfaces only. DYAD .22/.23 L859–862 counterparts match .24. The .15 tag returned 404.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_asymptotic_phase_session_check_20261214.py` from repository root with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_asymptotic_phase_home_20261214.json` for exact Fourier modes, input identities and all 33 passing session checks.

Historical P4 proof record and numerical illustration missing from frozen intake. Their replay is UNVERIFIED. The script checks exact algebra, profile bounds and row arithmetic. The limiting arguments are analytic. No independent receiving verdict or R9 certificate replay. SESSION corollaries DRAFT_REFERRAL_NOT_SENT. No new RID, adoption, source repin or original-finding closure.

[OPEN] DYAD 51/155 draft dispositions, 104 remaining (14 claim/local, 15 lifecycle, 75 artifacts). Inherited 455 + 1 = 456/725 including three UNVERIFIED cases. Remaining 269 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-OPEN21-PRIMITIVE-PHASE-REMAINDER.
