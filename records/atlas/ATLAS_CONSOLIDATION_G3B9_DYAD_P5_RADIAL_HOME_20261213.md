# G3-B9.11b.19 — DYAD P5-RADIAL typed-home reconciliation

**SESSION / NONCANONICAL — DRAFT_UNAPPLIED — 2026-12-13 — GPTATLASOWN09 — CLAIM00245.** No independent receiving verdict or owner status change.

Parent: `954e677d066309b0c297134dfab7bc089d849ff9`; scientific freeze `41f14723bd7dab301a1e2f541476e76eadadfa99`. Scope: one prior identity; no recount of the separate PRIM-CTR, ray/mean, NF or artifact identities.

## 1. Identity and home

| Item | Disposition |
|---|---|
| DYAD-ALG-P5-RADIAL | Retain sole D2.L2 L340 ALG |
| Owner | DYAD v6.4.24 §6.14 L787, blob `1ab27d7fe0e95b2777fa0698e87d3e34782144f3` |
| Atlas | v0.15 blob `76755bc1f9f29d38277dd8bcc8d0ceb48b7b96cb`; L341 and L583 are references, not extra homes |
| Prior inventory | g3a_continuous.json, 155/40/115 exact partition across 19 matching-blob prior shards |
| Original scoped findings | A-DYAD-01, A-DYAD-08, A-DYAD-24; no closure |

Owner .20 (L815) and NUMGEN's actual .22 pin (L783) declarations exactly match .24 L787. The result is a degree-five radial term of the selected p=6, K=1 six-step return, **not** p=5 resonance.

Proposed disposition: Retain sole D2.L2 L340 ALG. For the selected p=6,K=1 primitive map T, at the local fixed-point germ with a lifted phase representative away from the seam, Q=ρ²−ρη+η². The finite Taylor identity is ΔQ=−Q²+P₅+O(‖x‖⁶), P₅=(Q/24)(5η³−43η²ρ+4ηρ²−5ρ³); degrees 1–3 vanish. P₅ is a homogeneous degree-five radial term of the six-step return, not the p=5 resonance, an autonomous scalar recurrence, a uniform angle average, or a normalized-chart coefficient. NUMGEN ΔQ₅ is exactly this polynomial in its matching local representative (actual dyad-v6.4.22 pin); NUMGEN v1.21 and v1.22 alias block identical. Preserve NUMGEN's own L1 constants and theorem scope. The historical M6 owner-run and same-script reviewer replay are recorded, not independently re-executed; the new exact session calculation is a bounded finite-jet rederivation. Keep PRIM-CTR tail, phase-uniform bounds, tube, seed, GAP-LOCK, ray/mean and normalized-chart statements as separate RIDs or typed obligations; selected-generator SG-14 and SG-19/SG-NG-18 non-transfer guard unchanged. No source repin, new use-edge acceptance, artifact disposition or physical transfer.

## 2. Bounded exact calculation

Let r=rho, e=eta, Q=r²−re+e². Compose T=(r−sin e,e+exp r−1−sin e) six times in the rational truncated polynomial ring, total degree ≤5. At the origin F=T^6=id+F3+F4+O(||x||^5) with no quadratic part. Since Q is quadratic, its radial degree-four and degree-five contributions are grad Q·F3 and grad Q·F4 respectively. Exact direct composition and a separate grad-Q contraction of the quartic vector term agree:

```text
ΔQ4 = −r^4 + 2r^3 e − 3r² e² + 2r e³ − e^4 = −Q²
ΔQ5 = −5r^5/24 + 3r^4 e/8 − 13r³ e²/6
       + 13r² e³/6 − 2r e^4 + 5e^5/24
     = Q(5e³−43e²r+4er²−5r³)/24
```

All **12/12** exact BigInt rational gates PASS, including origin/linear/quadratic guards, radial degrees 0–3, full degree≤5 identity, NUMGEN's two quartic vector expressions, grad-Q contraction, positive/opposite ray checks and deliberate changed-coefficient rejection. Executed code: `evidence/atlas/corpus_review_20261130/g3b9_dyad_p5_radial_session_check_20261213.js`, Git blob `abfecf6ca0a55eb0f8b8d82d3eebc63ac75c7843`; command `node evidence/atlas/corpus_review_20261130/g3b9_dyad_p5_radial_session_check_20261213.js`; exact result coefficients and gate states in `evidence/atlas/corpus_review_20261130/g3b9_dyad_p5_radial_home_20261213.json`. This is a new bounded session rederivation, not independent receiving review or historical producer replay. No finite-radius tail constant or tube proof follows merely from the jet.

P5 is odd; at e=0 it is −5r^5/24. Keep the positive-ray 37/40 sixth-degree coefficient, raw angular mean 47/54, chart observable 245/216 and cubic-vector truncation 19/12 separate. Neither an exact scalar recurrence nor physical universality follows. SG-14, SG-19 and SG-NG-18 retained.

## 3. Consumer and evidence boundary

NUMGEN v1.21 and v1.22 L958–978 are byte-identical as text. L967 explicitly names DYAD-ALG-P5-RADIAL at dyad-v6.4.22; L978 restricts the local neighborhood away from the wrapped seam. Preserve its own L1 theorem and constants, not a replacement by the Dyadic ceiling. No inferred extra acceptance or source repin. PRIM-CTR, L1, GAP-LOCK and normalized inverse/remainder proofs remain separate.

DYAD §8/Appendix evidence: owner M6 and same-script external replay, 21 Oct 2026, explicitly not a second method. Original `dyad_p2_math_checks.py` not located in the inspected frozen scripts directory; upload branch root query returned 404. Absence from the whole corpus or archive is not established; original bytes and historical execution remain UNVERIFIED here. The receiver A1 script `evidence/numgen/scripts/numgen_v1_21_stage1_checks.py` (blob 083645266a736bcb495a383871b5b948923ec97f) was read, not rerun. NUMGEN v1.21 release record (blob 886a36d0417fe2ee876996e39dfe9ad3abce3dff) records A1 EV-RUN PASS and negative exit1, historical script SHA-256 d4aa89dfd4e718a69215a5fccf895fdac6c1287e4529d9a5de7db12fc2d70567; not freshly authenticated. No new historical evidence identity or independent acceptance.

## 4. Accounting and next

Exact prior DYAD inventory 155 = 40 dispositions + 115 ordered residual. Add this one draft: **41/155**, residual114 (24 claim/local,15 lifecycle,0 export,75 artifact). Inherited global 445+1=446/725,279 remaining (DYAD114, RECOG165), zero independently reviewed/applied. No global recount. G3-B OPEN_PARTIAL; G8 NOT_READY. Next bounded `DYAD-THM-PRIM-CTR` after exact inventory/claim checks, retaining separate analytic majorant and historical-certificate obligations. No source, Atlas, Method, BASELINE, pipe, owner grade, adoption, publication or merge changes.
