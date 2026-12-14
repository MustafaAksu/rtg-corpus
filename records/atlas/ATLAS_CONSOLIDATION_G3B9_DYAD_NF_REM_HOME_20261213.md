# G3-B9.11b.22 — DYAD-THM-NF-REM

[SESSION] DRAFT_UNAPPLIED · 2026-12-13 · GPTATLASOWN09 · CLAIM00251  
Parent 4f82bed2af9ecf448ad9db050df73dec7d5979a5 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L365 and both complete profiles in the real Euclidean NF6 chart. State strict lower positivity only for 0<q≤1/400, with zero fixed. Keep corrected outward displays and distinguish SHARP value-only rows. No substitution into existing proofs.

## Verification

[THM] Owner statement at DYAD v6.4.24 §6.14 L797–804. For E = F̂−J, |E|≤C₇|z|⁷ and ‖DE‖₂≤C_D|z|⁶. J is a finite jet. Use SG-19 (iii), fixed additive resonant-zero NF6 chart, selected p=6, K=1. The table keeps each radius with its constants.

| Radius | Adopted C₇, C_D | Owner outward displays | SESSION proposed C₇, C_D |
|---|---|---|---|
| 1/20 | 100, 1000 | 85.0732, 812.894 | 7.133, 54.234 |
| 1/40 | 30, 250 | 27.6023, 216.77 | 6.234, 44.342 |

[ALG] [SESSION] Reconstruct F_W by six primitive steps in Q(i√3) through degree 12. Let Vₙ be the coefficient modulus sum of its degree n vector part. Use the pinned NF6 reconstruction of h and J. With P the degree-six truncation of F_W, compute D = P∘h−h∘J by full polynomial composition through degree 36. D vanishes through degree six, but D₀₇ = 31/9720 − 77i√3/19440. Write A for the scalar series of its homogeneous modulus sums. A(r)/r⁷ is bounded by 3.248206075 and 3.114605208 respectively. This retains cancellations inside D before taking absolute values.

[ALG] Let S = Ψ iterated six times as defined at L774. The linear part is a unit rotation. Each real coordinate has coefficient sum 2/√3 < 7/6 in W and its conjugate, and the two nonlinear output multipliers have unit modulus. Thus S dominates F_W coefficientwise in homogeneous modulus sums. The code checks V₇,V₈,V₉ against 2.079,1.154,1.763 and the degree ≥10 tail against 332000 on b=1/16. For a sharper calculation use

T(t) = Σ₇¹² Vₙ tⁿ + Σ₁₃¹⁸ Sₙ tⁿ + K₁₉ t¹⁹,

where K₁₉ = (upper(S(b)) − Σ₀¹⁸ Sₙ bⁿ)/b¹⁹. Coefficients through 18 are rational. Each Ψ evaluation uses directed upward fixed-point arithmetic and bounds the rest after degree 40 by four times the first omitted exponential term for argument ≤1. Square roots use integer upper enclosures. For t≤H(r) and n≥19, n(t/b)^(n−19)≤19 by successive ratios since 20H(r)<19b. Hence T′ controls the real derivative tail as well. This separate step is necessary when differentiating a tail estimate.

[ALG] Use H(s)=s+M(s), Y(s) the modulus polynomial of J, and B=M″(1/10)=368381/300000. The script checks H(r)<b, S(H(r))<0.0653 and Y(r)<0.1. Both F̂ and J are in the convex source disk by NF-INV. For s=|z|≤r set

L(s) = (8/7)[A(s)+T(H(s))].

The lower Lipschitz bound on h gives |E|≤L. Differentiating h(F̂)−h(J) gives

‖DE‖₂ ≤ (8/7)[A′(s)+T′(H(s))H′(s)+B L(s)Y′(s)].

Here ‖Dh(F̂)−Dh(J)‖₂≤B|E| by real segment integration. Divide the bounds by s⁷ and s⁶ respectively. All remaining powers are nonnegative with nonnegative coefficients, so evaluation at r suffices, with zero by continuity. The script checks the proposed rounded ceilings directly by rational comparisons. Using V only through degree nine gives C₇ bounds 66.725810298 and 12.019566030 by the same method.

[ALG] For contraction, use the adopted C₇. Bound |J|²−q+q² by its signed polynomial's modulus sums after cancellation through degree five. Add 2Y(s)C₇s⁷+C₇²s¹⁴ and divide by s⁴. The row A upper bound 0.004210162 is below 1/2. For 0<q≤1/400 this implies 0<q−3q²/2≤|F̂|²≤q−q²/2. Reciprocation yields qₘ≤q₀/(1+mq₀/2), and qₘ³≤2q₀(qₘ−qₘ₊₁) gives Σqₘ³≤2q₀². The PRIM-CTR tube maps inside row A by (16/15) max₀≤ⱼ≤₅ Sⱼ(1/25)<1/20. Invariance follows by conjugacy on the tube. Primitive Q and normalized q stay distinct.

## Evidence and limits

RECOG v0.3.27 L1147–1148 preserves .10 acceptance (direct .10 tag 404 UNVERIFIED), R9 budget and R8 hand-over. A1B uses raw ingredients only. Verified .23 L795–802 equals .24 L797–804. Keep v1 (1/40,8000,60000), withdrawn unsupported primitive profile and v6.4.23 display correction distinct. SHARP 85.1/27.7 changes no derivative row. No downstream substitution, historical archive authentication or original producer/validator replay. Same-author calculations share NF6 and arithmetic, with no independent review. Proposed improvements require DYAD review. DRAFT_REFERRAL_NOT_SENT.

Run `node evidence/atlas/corpus_review_20261130/g3b9_dyad_nf_rem_session_check_20261213.js` from repository root with its sibling NF6 script. Node 24.24.0 passed 28/28 checks. A second session run substituting the W coordinates before iteration gave byte-identical result JSON. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_nf_rem_home_20261213.json` for inputs and source excerpts.

[OPEN] DYAD 44/155 draft dispositions, 111 remaining (21 claim/local, 15 lifecycle, 75 artifacts). Inherited 448 + 1 = 449/725 including three UNVERIFIED cases. Remaining 276 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-NF-REM-C7-SHARP.
