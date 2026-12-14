# G3-B9.11b.33 — DYAD-THM-LPHASE-ROWA-BRIDGE

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00273  
Parent 32e1842674cd184784ced98867d14d782a85f354 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L386. Use the exact block identity only at nonzero block bases with the branch fixed. Keep the two polynomial bounds on the full row-A disk, including zero by continuity. Distinguish the certified majorants from the optimal chart constants.

[THM] DYAD v6.4.24 §6.14 L924 equals v6.4.23 L910. Let W=h(z), q=|z|², Q=|W|², D_Q=Q−q and D₃ its homogeneous cubic. The static inequalities hold on |z|≤1/20. The lifted return uses block bases 0<Q≤1/625, with (B) on U_T. The row-A disk contains the chart images of the block bases. It also contains other points.

## Part (i) — exact branch identity

[ALG] Under (B) the increasing six-step angle is 2π plus the principal return argument. For a nonzero base write the remainder as r=ΔΘ_W+τQ. By definition ΔΘ_W=ΔΘ_z+S_Θ. The row-A checks |J/z−1|<1/2 and |F̂/J−1|<1/2 place both arguments within π/6 of zero. Their sum lies in the principal window, so ΔΘ_z=Arg(J/z)+Arg(F̂/J) as real numbers. Add and subtract L_Θ and τD₃ to obtain

r=Λ₃+(S_Θ−L_Θ)+τ(D_Q−D₃)+(Arg(J/z)+τq)+Arg(F̂/J),   Λ₃=L_Θ+τD₃.

No R9 input enters. Do not apply a ratio argument at z=0. L-PHASE and L1 remain NUMGEN-owned.

## Part (ii) — adopted bridge and RECOG correction

The row-A certificate gives a cubic bound 0.774. For degrees 4–12 its sum of coefficient moduli weighted by (1/20)^(d−4) gives c′≈0.369152304660669. The combined bound 0.774+c′/20≈0.792457615233033 yields the published 0.79246. Rounding c′ upward yields 0.36916. These are sufficient bounds on |D_Q|/q^(3/2) and |D_Q−D₃|/q².

The hash-checked owner d3_checks function passed all seven O6/O7 predicates. Control B failed exactly the c′ ceiling check at 0.36915. This check compares a displayed number with the original majorant. A different proof can validate a tighter inequality without making the old rounding step correct. RECOG v0.3.27 L1180 and L1341 use 0.36916, with the owner reporting eight A1c replays and a corrected-grid replay. Preserve that import and the existing decoder and schedule results.

## SESSION extrema on the full row-A disk

[ALG] [SESSION] The signed polynomial allows uniform bounds much closer to the true extrema. Each interval below is strict, with width 10⁻¹². The quotients are taken at nonzero z.

| Quantity maximized | Lower | Upper | Witness t at radius 1/20 |
|---|---:|---:|---:|
| abs(D_Q)/q^(3/2) | 0.787929434830 | 0.787929434831 | −4.5668019 |
| abs(D_Q−D₃)/q² | 0.290186433047 | 0.290186433048 | −4.5127756 |
| (q−Q)/q | 0.037963425054 | 0.037963425055 | 0.072832407 |

The one-sided result gives Q≥0.962036574945 q. The optimal factor for q^(3/2)≤B Q^(3/2) lies strictly between 1.059772448674 and 1.059772448677 by exact squaring. This directly controls conversion in the direction required by the proof. No optimality claim is made for the smaller set of primitive block bases.

### Exact enclosure method

Rebuild h and D_Q twice using the pinned P3 kernel and the recovered NUMGEN review package. The coefficient tables agree. Set s=|z|, x=20s, t=tan(θ/2)/√3 and D=(1+3t²)¹². Because exp(iθ)=(1+i√3 t)²/(1+3t²), each homogeneous part of degree d is sᵈ A_d(t)/D with A_d a rational polynomial of degree at most 24.

For k=3 and 4 retain degrees d≥k and divide by sᵏ. For k=2 use d≥3, divide by s² and reverse the sign. Multiplying by D gives a polynomial in x of degree n=12−k. Its radial Bernstein coefficients before sign reversal are

b_j(t)=Σ_{i≤j, i+k≥3} A_{i+k}(t) binom(j,i)/(20ⁱ binom(n,i)).

The code proves cap·D±b_j>0 for both absolute bounds and cap·D+b_j>0 for the one-sided bound. It uses the listed lower value as cap for j<n and the upper value for j=n. Transform t to ±v and ±1/v, multiplying reciprocal polynomials by v²⁴. These four charts on 0≤v≤1 include infinity. Exact midpoint subdivision with integer-scaled Bernstein coefficients proves strict positivity on every terminal interval. There are 288 terminal cells, maximum depth 17.

At x=1 only b_n remains. Each rational witness strictly exceeds its lower threshold in the stated direction. Hence all earlier radial coefficients are bounded strictly below a realized boundary value. For x<1 their total Bernstein weight is 1−xⁿ>0, so no interior radius attains the global maximum. Compactness of the angular circle supplies a boundary maximum. This establishes the location without a grid assumption.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_lphase_rowa_bridge_session_check_20261214.py` from repository root with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_lphase_rowa_bridge_home_20261214.json` for exact witness fractions, input identities, O6/O7 results and 72 session checks.

Shared historical inputs. No independent receiving verdict or new RECOG A1c replay. SESSION proposals DRAFT_REFERRAL_NOT_SENT. No receiver substitution, owner edit, repin, new RID or original-finding closure.

[OPEN] DYAD 55/155 draft dispositions, 100 remaining (10 claim/local, 15 lifecycle, 75 artifacts). Inherited 459 + 1 = 460/725 including three UNVERIFIED cases. Remaining 265 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-LOCAL-INVOLUTION-GERM.
