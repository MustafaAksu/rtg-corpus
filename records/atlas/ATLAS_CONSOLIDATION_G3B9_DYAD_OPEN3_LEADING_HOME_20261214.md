# G3-B9.11b.25 — DYAD-ALG-OPEN3-LEADING

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00257  
Parent 63b69f7b37888b150f084685b0a41806eae41f35 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L375. State one six-step block, fixed NF6 chart, principal increments, absolute radial differences and the signed cross term. Keep the owner triangle bound and separate the SESSION optimum for the leading angular term.

[ALG] DYAD v6.4.24 §6.14 L814–823. For a single F=T⁶ block use z=X+iY, q=|z|² and W=h(z). The angle increments are principal block increments, excluding intermediate winding. S_Q subtracts absolute radial increments. No fit or asymptotic memory input is needed.

## Reconstruction

With μ=−1/2−2i√3/3 and the adopted quadratic h₂, write D₃=2 Re(conj(z) h₂) and A=Im(h₂/z) on z≠0. The return is z+μqz+O(|z|⁵). The real directional derivative in direction μqz raises homogeneous degree by two. Thus [S_Q]₅=DD₃[μqz] and L_Θ=[S_Θ]₃=DA[μqz]. For each row divide out r to the indicated power.

| Term | Power | cos Θ | sin Θ | cos 3Θ | sin 3Θ |
|---|---:|---:|---:|---:|---:|
| D₃ | 3 | −5/6 | √3/6 | 1/12 | −√3/12 |
| A | 1 | −√3/12 | 1/4 | −√3/24 | −1/24 |
| [S_Q]₅ | 5 | 11/12 | −29√3/36 | 3/8 | 7√3/24 |
| L_Θ | 3 | −√3/8 | −7/24 | 5√3/48 | −11/48 |

The script verifies the four identities in Cartesian coordinates. In particular Q=q+D₃+O(r⁴) gives −Q²+q²=−2qD₃+O(r⁶). Therefore [S_Q]₅=P₅(𝓛⁻¹z)−2qD₃. Both omission and sign reversal fail. The two angular harmonic amplitudes give the valid bound (7+2√19)/24.

## Sharp leading angular constant

[ALG] [SESSION] The P1/P2 record reports a sampled value near 0.6494. Here the exact Cartesian form is

48 L_Θ = −√3 X³ − 47 X²Y − 21√3 XY² − 3Y³.

For X≠0 put t=Y/(√3 X), P=1+47t+63t²+9t³. Then |L_Θ|²/q³=P²/[768(1+3t²)³]. The vertical direction gives |L_Θ|/q^(3/2)=1/16. Finite zeros of P have value zero. All other stationary directions satisfy

G(t)=(1+3t²)P′−9tP=47+117t−255t²−189t³=0.

The three sign changes on (−2,−1), (−1,0) and (0,1) exhaust the cubic. Bisect each interval 90 times using fractions. On [a,b] the inequality |P(t)−P(a)|≤407(b−a) follows from |P′|≤47+126·2+27·4 on [−2,2]. Bound the denominator separately by the squared endpoints since the final intervals avoid zero. The first two directions have ratio below 1/5. For the unique positive root t₊ the maximum is

C* = P(t₊)/(16√3 (1+3t₊²)^(3/2)),  
0.64938064537722 < C* < 0.64938064537723.

The maximum occurs on the line Y=√3 t₊ X. The script compares exact squared fractions. This sharpens the triangle estimate for the homogeneous term only. It supplies no bound on the full residual without the separate remainder theorem.

## Receiver boundary

OFN IMP-O10-05 uses the single-dyad result edgewise on lock surfaces only. Its historical .14/.15 and lifecycle .16 tags returned 404 here (UNVERIFIED). The .22 and .23 leading blocks match .24 L816–823 verbatim. RECOG v0.3.27 L1181 cites the separate SPIRAL-REM row. No downstream constant is replaced.

## Reproduction and limits

All five frozen source files match the SHA-256 values at DYAD L1220 and L1222. The predecessor sanity check passed. The owner P2 script passed all 15 positive checks and rejected all five controls. Its regenerated p2_coefficients.json matches the archived bytes (SHA-256 c24389c94f5d77a674374aabc8cef75f7f5781e821a81d65700e1c2f8151f3dc).

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_leading_session_check_20261214.py` with SymPy 1.14.0. All 29 checks passed. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_leading_home_20261214.json` for exact intervals, source excerpts and P2 output.

Same-session calculation. Independent acceptance pending. DRAFT_REFERRAL_NOT_SENT for C*. No remainder or phase-law disposition, source repin, new RID, adoption or original-finding closure.

[OPEN] DYAD 47/155 draft dispositions, 108 remaining (18 claim/local, 15 lifecycle, 75 artifacts). Inherited 451 + 1 = 452/725 including three UNVERIFIED cases. Remaining 273 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-OPEN3-SPIRAL-REM.
