# DYAD-OPEN20-AN-3CB-1 r4 — preliminary source delta review (B1, B2, C1)

Reviewer: GPTDYADREV01. Date: 2026-12-06. Status: SESSION / scoped post-seal static preflight; not full r4 acceptance.

## Scope and custody

Target PR #463, exact head ba756fc67be7408909539a0e0c342781f217ddbd, tree 0e6947bde404507724eabfc876527b1ff15d173c, candidate base 43c07ebe6ffb9ee2b7706189d7465e0aaef847cf. Prior review target r3 bb0ed70e7d04d98dd6c87916a3a208593e0e474a. The r4 preparation is PI-authorized (LOG 00038); owner reports prepared candidate and development references (00041). The next owner step is the server development selftest. This source preflight does not replace that receipt or the subsequent full exact-head review. Owner response and prepared changes have been read; this is not a new blind review. B3, B4, revised seed proof integration, the complete 35-job acceptance rule and execution evidence remain outside this bounded pass. Production and replay remain unauthorized. No package code, regression suite, selftest, production or replay was executed by the reviewer.

## 1. Independent integrity check

Read the exact base64 byte payload of the manifest and all its 19 distinct paths at the target commit. Independently computed SHA-256 using a separate implementation (known-answer checks for the empty string and abc). All 19/19 entries match. Manifest blob dfc3550378be398a62a9ada356c09ff7230f1004, SHA-256 b996e56312b29db386911af4da2076d2dcb6ec9d4c46672eff8f76ab900347a7 matches LOG 00041. The first batch exceeded a connector call limit after 15 verified files; the remaining four were independently checked in a second batch at the same immutable commit. This is a byte-identity check, not a certificate. In particular the 19-file manifest is the declared script/input/schema closure, not a separate manifest of every development-reference file or proof record.

## 2. B1 — ACCEPT SCOPED (source fix and independent digest/control check)

Inspected stage3c_lib.py blob e0785d6640e669c906dfc001818e90e98d4102ab, canonical_digest at line 50; stage3c_w4_zone1.py blob 17f999155cbc771d52bf59664c8b8ebc8a66d01e, lines 42–96; stage3c_b_run.py blob 1ec269853b2e63ea1b2682a31fab18af3c3123d3 (job dependency changes and run_jobs, read_output, validate_dir, mode_problems); stage3c_r4_regressions.py blob 22373dff7452ce450af7272c5e938729ced4c89c, B1 test.

W4 now pins the canonical JSON content of each W3 reference, excluding only the top-level status field. It still checks all_pass is True, control is None, Z2 gate is True, rho0 <= xi0 and rmax == 0.60. The driver schedules the actual W3 jobs before W4 and refuses a dependency whose recorded result is not the expected one. The two pins are different and bind the side-specific content.

Independent check: fetched the two exact r4 reference JSONs, parsed them with a separate JSON tokenizer that rejects duplicate object keys and preserves the exact numeric lexemes emitted in the reference serialization; recursively sorted keys and serialized with ASCII strings and compact separators. Computed SHA-256 after excluding the top-level status. This reproduces the pins for these actual Python-serialized reference objects; it is not asserted to be a universal reimplementation of Python's float serialization.

| Side | Reference blob | Independently recomputed canonical SHA-256 |
|---|---|---|
| F | 381055534deeca6acda558ee3e7d0882213185c7 | c93ef1ecfad1f20ee88eeb61b5f3788de39dc0dffdfb59795388a4b25f650da9 |
| G | d635071ff05a8b31280080c6825cceaf7f3cca24 | a7001c5a098e24ad4cc5250f7551a9d4ee75ccf99a83d7fd170f4e76c23f17ab |

For both: reference digest matches the pin; substituting the exact production status preserves it; changing rho0 to 0.1 changes it; changing control from None to WRONG changes it. Side fields are 0 and 1 respectively. This addresses the exact r3 metadata incompatibility. The unchanged status-excluded content is still tightly pinned; this is not simply dropping the dependency check.

Boundary: this is not an executed W3/W4 production-mode integration test. The status field is intentionally excluded from the canonical digest and therefore still requires separate mode consistency checks. The existing validate_dir calls mode_problems, which checks status, package versions, authorization and clean git record. As noted in the earlier r3 partial review, run's immediate verdict does not itself call mode_problems. Require validation of the full eventual run directory before treating an ACCEPTED driver exit as evidence. The selftest's full reference byte comparisons have not been independently replayed. The two W3 content pins are included in the hash-pinned W4 source; r4_regressions reads their reference JSONs outside the 19-file manifest, so independent freeze of the reviewed commit remains essential.

## 3. B2 — ACCEPT SCOPED (source-level identity enforcement)

The proof record's exact c0, c1 are m_j*2^e_j with tuples (1086324957910094173414457875632740785514726345335,-158) and (389963341406742017386679541510573444277057039337,-156). These are exactly the FIXED_WALLS in the candidate library (lines 775ff). _check_wall normalizes both dyadic representations and raises AssertionError on mismatch, so it checks equality rather than approximate agreement. This discharges the definition-to-implementation obligation at source level, conditional on execution of this check in the required profile.

Inspected all Tube constructions and precision changes in W3–W7:
- W3: fixed_walls=True for the ordinary sides and controls.
- W4: fixed_walls=True for both sides.
- W5: at the engine's 160-bit precision, both Tube objects use fixed_walls=True; the internal unasserted Tube constructions in arc_chain and arc_tail obtain only the tau function, not an alternative wall.
- W6: fixed_walls=not model, so the positive F/G legs use the exact walls; the intentionally different ZEROJUMP model is not used as positive evidence.
- W7: fixed_walls=True in the positive G-side branch check.
- build_engine sets 400 decimal digits for coefficients and 160 bits for the engine. No later flint precision assignment was found in the W3/W4/W7 scripts or the enclosure routines after this construction. The wall floor calls remain in _piece_check, zone1_check, R_upper (candidate library lines 878, 997, 1234).

The seed's 200-bit check and the independent wall-constants checker are intentionally not forced to have the 160-bit computed endpoint, and the proof uses the fixed c_j for eventual seed levels. This is consistent with the earlier B2 reconciliation. The regression mutates each recorded mantissa, expects rejection, and restores it.

The committed development regression output (blob edaf6f88bc2d07d2e13831a8af1ba78e3a904881) records B1/B2 pass and both wall negative cases refused. This is owner-run raw development evidence, not an independent runtime test. python-flint was not installed in the review container (ModuleNotFoundError); no installation or substitute numerical backend was used. Exact wall reproduction on the server and full runtime review remain separate. Recommend recording the two actual matched dyadic pairs in the final run receipt, in addition to the fail-closed check, to make the premise identity explicit.

## 4. C1 — ACCEPT SCOPED (statement correction)

Compared the revised proof record §§8 and 13 against the previous proof-interface review. The text now uses |w(t)|^2=(Re tau*)^2+t^2 to justify the implemented square-root threshold with upward w_min, and the branch limit is pi/6+arg(3 A3 c^3)/3, not exactly pi/6. Both are the required corrections. The exact limiting angle is explicitly unused in P4. This does not certify the actual arc. The P4 notation equating the graphs with the sectorial functions must continue to be understood after the D9 common-coordinate transport; no new claim of raw equality of differently normalized coordinates.

## 5. Disposition

B1 source/metadata defect addressed; B2 fixed-wall source assertion addressed; C1 statement correction addressed. These are scoped preliminary findings, not authorization or final r4 acceptance. B3/B4 gate implementation, proof integration, source-statement L0 applicability check, complete driver acceptance and server development-selftest receipt are still to be reviewed. Earlier B1–B4 and C1 dispositions on r3 are historical and unchanged. No r4 source edit, scientific adoption, merge, or DSN status change. No certified point separation or actual divergence asserted. Production/replay HOLD.
