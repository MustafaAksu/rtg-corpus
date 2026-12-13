# G3-B9.11b.23 — DYAD-THM-NF-REM-C7-SHARP

[SESSION] DRAFT_UNAPPLIED · 2026-12-13 · GPTATLASOWN09 · CLAIM00253  
Parent e84906483e98cc2cebeb00d7c8cbca71fb379aa4 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L366 with exact NF6 chart, value-only ceilings and separate radii. Preserve NF-REM and its derivative inputs. Keep the RECOG v0.3.27 R9 import separate from A1c drift and other adopted rows.

[THM] DYAD v6.4.24 §6.14 L806 matches v6.4.23 L804 verbatim. In the additive resonant-zero NF6 chart, F̂=h⁻¹F_W h is the exact map and J the finite jet. On each closed disk the bound is |F̂(z)−J(z)|≤C₇|z|⁷.

| Radius | Exact upper bound v, leading digits | C₇ SHARP | Original C₇ | Original C_D |
|---|---|---|---|---|
| 1/20 | 85.0731933471… | 85.1 | 100 | 1000 |
| 1/40 | 27.6022209836… | 27.7 | 30 | 250 |

[ALG] The exact certificate fractions give 85.07 < v_A ≤ 85.0732 < 85.075 < 85.1 and 27.60 < v_B ≤ 27.6023 < 27.605 < 27.7. Thus the old nearest-rounded displays understate the certificate bounds. Adding 0.005 as in the receiver's NC2 comparison covers both. Failure of a smaller ceiling against this certificate does not prove that the actual remainder exceeds it. No optimality claim follows.

[ALG] The two derivative bounds were computed using C₇=100 and 30. The registered SHARP result changes only the value input where explicitly imported. The stronger degree-12 proposals of G3-B9.11b.22 remain separate SESSION calculations.

## Reproduction

[ALG] The frozen P2-B v2 archive and certificate SHA-256 match L1210. The O5 script hash matches L1192. Fresh outputs from certify_sharpened.py (67 checks) and verify_independently.py (73 checks) matched the archived certificate and validation JSON byte for byte. The session harness passed 21/21 checks including those replay gates. It executed the owner's hash-pinned sha and d2_checks functions in isolation. All three O5 predicates passed. Control C failed only the intended 1/20 predicate. The small-row ceiling also fails against the enlarged certificate. Full fractions and control margins appear in the JSON.

## Receiver boundary

[THM] RECOG v0.3.27 L662–663 and L1148 replace the v0.3.25–26 assumption by the v6.4.23 import. Preserve (C₂,q_max)=(221.4,1/400) and (75.69,1/1600) and the respective strict windows q₀<3.456×10⁻⁵ and q₀<1.010×10⁻⁴. The small-row K_Φ display is 75.6393. Keep the corrected window instead of the unsafe 1.011×10⁻⁴. Atlas L731 still uses 100 in the A1c reciprocal-drift budget. No R9 recomputation or automatic propagation to that budget.

## Evidence and limits

Historical package replay and isolated O5 only. No new independent receiving verdict, full inbox run, R9 certificate replay, artifact disposition, source repin, change to adopted constants or original-finding closure.

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_c7_sharp_session_check_20261213.py` from the repository root with Python 3 and SymPy, using the frozen archive and owner script. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_c7_sharp_home_20261213.json` for inputs and exact results.

[OPEN] DYAD 45/155 draft dispositions, 110 remaining (20 claim/local, 15 lifecycle, 75 artifacts). Inherited 449 + 1 = 450/725 including three UNVERIFIED cases. Remaining 275 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-ALG-NF6-DEG10.
