# G3-B9.11b.21 — DYAD-THM-NF-INV

[SESSION] DRAFT_UNAPPLIED · 2026-12-13 · GPTATLASOWN09 · CLAIM00249  
Parent c251a577627cbbeab75c9f87ec81948575fd3179 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

[THM] DYAD v6.4.24 §6.14 L793–795 → Atlas v0.15 D2.L2 L364. Retain sole D2.L2 L364. Bind h to SG-19 (iii), NF6 additive zero-resonant gauge. Specify real Euclidean operator norm, M″(R)=368381/300000, closed source and guaranteed target disks. Q_prim∘L⁻¹∘h=|h|² is comparable to q, with no identity of observables or orbit sequences. Preserve transported primitive comparator.

## Verification

[ALG] Reconstruct the 23 terms of h via the pinned NF6 script. For (a+b i√3)/d enclose √(a²+3b²)/d from above on a 10⁻¹⁸ grid by integer square comparisons. Degree two sums exactly to 7/12. The degree 3–6 sums are bounded respectively by 0.077397212440191423, 0.111189715712777238, 0.043543582518867523 and 0.049387174973501203. Thus the five coefficients of M at L793 suffice.

[THM] For g=h−id, a monomial of degree n has real directional derivative bounded by n|z|^(n−1) times its coefficient modulus on unit vectors, including conjugate factors. Hence ‖Dg‖₂≤κ=358439/3000000<1/8 on the convex closed disk R=1/10. Segment integration gives |h(u)−h(v)|≥(1−κ)|u−v|. For |W|≤9/100, W−g maps that disk strictly inside itself since M(R)=17769070/3000000000. Its unique fixed point gives the inverse. The real inverse function theorem applies also at target boundary points because their preimages are interior. The Neumann bounds are 1/(1−κ)<8/7 and κ/(1−κ)<1/7 for the inverse derivative and its deviation from I.

[ALG] M(s)/s increases for s>0 and M(R)/R<1/16. Triangle inequalities give factors 15/16 and 17/16, including zero by continuity. Squaring yields 225/256 and 289/256. On U the lower bound implies q₀≤256/140625<1/400. No normalized contraction follows from this comparison alone. Pull back the primitive comparator as conjugate(h(z_a)) h(z_b).

[ALG] [SESSION] R−M(R)=282230930/3000000000 lies strictly between 0.094 and 0.095. The initial negative test at 0.094 failed because this disk is covered. Corrected controls confirm inclusion at 0.094 and failure of this sufficient test at 0.095. Neither optimality nor failure of invertibility at 0.095 follows. Retain the adopted 0.09 target.

## Evidence and limits

RECOG v0.3.27 L786/1146 retains v6.4.10 acceptance (direct tag read 404, UNVERIFIED) and names .23 as current counterpart. Verified .23 L791–793 equals .24 L793–795. Preserve historical pins. Atlas L112/115 RRF transport does not establish network closure. No separate NF-REM, row-A, RRF or artifact disposition. No historical archive authentication, producer, validator or referee replay. Same-author calculation, no independent acceptance.

Run `node evidence/atlas/corpus_review_20261130/g3b9_dyad_nf_inv_session_check_20261213.js` from repository root with its sibling NF6 script. Node 24.24.0 passed 18/18 checks. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_nf_inv_home_20261213.json` for source excerpts, exact inputs and partition.

[OPEN] DYAD 43/155 draft dispositions, 112 remaining (22 claim/local, 15 lifecycle, 75 artifacts). Inherited 447 + 1 = 448/725, including three UNVERIFIED cases. Remaining 277 including RECOG 165. Zero independently reviewed or applied. No finding closure, owner edit, repin or adoption. Next candidate DYAD-THM-NF-REM.
