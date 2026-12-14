# Atlas full-corpus audit — consolidation package

**Status:** [SESSION] / NONCANONICAL; D2 CONTINUATION; NOT READY FOR INDEPENDENT RECEIVING REVIEW.
**Preparer:** GPTATLASOWN01. Independent receiving reviewer after completion: CLDATLASOWN01. Ordinary Atlas refresh preparation remains Claude's separate lane.
**PI direction:** 2 December 2026, current Atlas conversation: start preparing the consolidation package. This authorizes preparation, not an Atlas edition, owner-science correction, adoption, merge, tag or publication.
**Coordination:** Initial increment: LOG CLAIM 00019 / B18; D1: CLAIM 00021 / B20. Current bounded D2 increment (3 December 2026): CLAIM 00023 / B22, commit `3820cae33f945ebc0ca43b5e7a2c0f132bf0150f`.
**Purpose:** one entry point for reconciling the two existing audit records; preserve their finding identities and evidence, separate proposed treatments from owner decisions, and expose every unfinished gate.

## Current continuation — D2, 3 December 2026

D2 annex: `records/atlas/ATLAS_CONSOLIDATION_D2_20261203.md`, prepared from #430 head `2c0e2a20df6ecbf7248d1f7523681cc87febbedd`. It adds **24 DYAD +24 NUMGEN +17 DZT =65** original-key draft treatments. Together with the initial 18 and D1's 55, **138/354 have draft treatments; 216 remain untreated**. Independent acceptances: zero. No original finding is removed or newly counted; the two original audit records and source manifest remain unchanged.

D2 has **24 stable L5 keys on 23 physical rows**, including separate NUMGEN.N-A and DYAD.X10 obligations on one shared line: **3 RETIRE +11 REWORD +10 KEEP**, proposed only. D1's fourteen L5 keys remain separately recorded. These 38 keys are not the complete Atlas L5/headline inventory. D2 has sixteen selected actual-use rows; D1 has fourteen. The two sets are scoped work rows, not a census of unique graph edges or closed dependencies.

Priority D2 operations: correct the unsupported synthetic-control inference `13/2∉Q_RTG^bd,dyn`; preserve OPEN18 historical non-export scope separately from step-indexed certification; distinguish numerical q_* from certified q_{3/4}; update M4's hold reason to approved design/preregistration rather than unanswered P2. Owner-science questions and prior SESSION deductions remain referrals, not source corrections or adopted closures. No Atlas changes applied.

**Executed checks:** the attached D1 package's seven listed Git blobs match the published identities. New read-only `d2_key_check.py` executed on the actual D2 annex: 65 finding keys, 24 L5 keys on 23 source rows, sixteen selected edge keys; eighteen synthetic positive/negative controls PASS. Command/output are in the D2 annex and `evidence/atlas/corpus_review_20261130/d2_key_check_output.txt`. These check local accounting and labels against the preparer's catalogue, not science, source-wide completeness or independent review. No owner certificate or shared Atlas checker run.

**G0 remains EXECUTION_BLOCKED/PENDING:** the local checkout/pinned object set is still unavailable and the local GitHub DNS test still fails; connector source reading works. No full-corpus report is manufactured from excerpts. The initial inventory/1 script retains its original eighteen-key historical batch, not current package status. The previous failed run and its execution boundary remain preserved.

## Prior continuation — D1, 3 December 2026

D1 annex: `records/atlas/ATLAS_CONSOLIDATION_D1_20261203.md`, prepared from `afcdc6619ac9f49fd664dac8bfa19d0ead4164cf`, remains unchanged: 55 draft treatments (16 PROG,27 OFN,12 RRF); fourteen L5 keys (5 RETIRE,7 REWORD,2 KEEP); fourteen selected use rows. Its key checker passed fourteen controls and the actual 55/14/14 catalogue. The initial inventory's fifteen synthetic tests were rerun then; its full pinned-corpus invocation exited 2 before producing a report. See the retained D1 output and `execution_boundary.txt`; no later claim upgrades that execution.

Sections 1 and 3–6 retain the first increment's inputs, proposals and execution context. Section 2 and G0–G8 below give current accounting. No source/Atlas edits, independent receiving review, new edition, adoption, merge or tag.

## 1. Input identity and boundaries

The preparation baseline is PR #430 head `42576ced6c0cb385e4738392e9a64465644c1cec`. The original scientific-source freeze remains `41f14723bd7dab301a1e2f541476e76eadadfa99`; this consolidation does not replace it with current main. Atlas v0.15's own source snapshot `357b963f4a8e33a2dd962952330761bda73a7c05` is a third, distinct object.

| Input | Exact ref / location | Git blob |
|---|---|---|
| Parent source audit | preparation baseline, `records/atlas/ATLAS_CORPUS_REVIEW_20261130.md` | `76d88a7ff987bd94018acecc03cef7434e7d1866` |
| Atlas self-review | preparation baseline, `records/atlas/ATLAS_SELF_REVIEW_20261202.md` | `be0df17dcf8fa5d1006a140c12548f36af8afbf6` |
| Frozen manifest | preparation baseline, `evidence/atlas/corpus_review_20261130/source_manifest.json` | `7e0775ed7c09acee25ab60fb7cfe7591d071769e` |
| Derived Atlas | `atlas-v0.15:atlas/RTG_STATE_ATLAS.md` | `76755bc1f9f29d38277dd8bcc8d0ceb48b7b96cb` |
| Atlas Method | `atlas-method-v0.3:atlas/RTG_STATE_ATLAS_METHOD.md` | `3de0961c09de0f4689e6fff826c1255b3401ced9` |
| Governing Methodology | `methodology-v1.4:dsn/DSN_METHODOLOGY.md` | `8a8866fee9304788ef548d09cf500092bd680efa` |

Blob values for reopened texts were returned by the live connector. The manifest blob is retained from the pinned audit/LOG receipt; a fresh complete-manifest byte/hash check is still an inventory-execution gate. Published Atlas/Method SHA-256 values remain in the self-review; this increment does not claim a fresh full-file hash execution on them.

Current operational guidance was read on main `5e544a8fab9918c5e029484b6969a79a7359779b`: README blob `d849e97969d9783defbc03ca19fae9860adb529b`; CONVENTIONS retains the LOG and ordinary write-route rules. LOG #445 was inspected at `d07e680d477b7089cc46cf7e34bcd88668e20bda`, segment 0001, frontier 00018, before the claim. This is operational discovery, not a fresh all-source scientific census. PR #430 remains a draft; mergeability is not review readiness.

The 18 source tags and their exact hashes remain in the existing manifest and parent work list. Five moves relative to Atlas v0.15 are already recorded there: PROG, OFN, NUMGEN, UVM, RRF. They are source movement, not retroactive errors in v0.15. Later RER S2 and other live work require a separate divergence pass; drafts, recovered evidence and reviewed SESSION results are not silently promoted to governing inputs.

## 2. Accounting and decision semantics

The preserved records report 348 parent findings plus six Atlas-local findings: **354 tracking items before final deduplication**. Reading completion is 20/20 texts as recorded in the self-review; it is not 354 completed reconciliations or 354 certified scientific errors. The parent table's Atlas row still says targeted-only; the self-review is its explicit reading-completion addendum, not a reason to rewrite historical bytes.

The initial increment supplied **18 draft treatment rows** below: A-METH-01–12 and A-ATLAS-01–06. D1 supplies **55** and D2 **65** additional rows, giving **138 drafted / 216 not yet treated** at preparer level. No finding is independently accepted or closed by these increments. Shared references, sub-obligations and duplicate-home work rows are not additional findings. Do not reduce the 354 denominator until an explicit equivalence/disposition record accounts for every original key.

Each completed reconciliation must eventually identify: original key(s); source and statement locus; object/model/domain/clock; claim and identifier type; actual producer and consumer pins; evidence state; proposed treatment; existing L5 relation; affected dependents; acceptance criterion; remaining gate; independent reviewer disposition; owner/PI decision where required. `DRAFT_TREATMENT`, `NOT_RECONCILED`, `UNVERIFIED` and an adopted scientific status are different fields.

Preparation routes used here are local workflow labels, not new Methodology grades:

- **Atlas correction:** repair the derived text against its identified source; never change the source theorem by transcription.
- **Owner/governance referral:** preserve the issue for the responsible authority; an audit argument is not an adopted owner correction.
- **Structure/evidence operation:** single-home references or justified span relocation, with all statement content and evidence limitations preserved. A formula, grade, premise or diagnostic-semantics change is not layout-only.

## 3. First treatment register — all PROPOSED

Source: parent audit §2.2 and Atlas self-review §2, at the exact preparation baseline. Rows preserve those keys; they do not overwrite the original observations.

| Key | Route / proposed treatment | Reconciliation boundary and remaining gate |
|---|---|---|
| A-METH-01 | Atlas correction: REWORD L0.M unconditional/conditional distinction. | METH §3.4 and Atlas Method D-GRADE agree. Keep a complete proof of H⇒P at its actual grade while H remains assumed. No automatic regrading of dependent claims; inspect affected uses before closure. |
| A-METH-02 | Atlas correction: SPLIT the two rigorous-IA descriptions. | METH §9.1 requires a complete theorem argument as well as a certificate for THM-ALG via IA. Certificate format alone is not promotion. Carry domain, rounding/coverage and evidence conditions; final wording review pending. |
| A-METH-03 | Atlas correction: REWORD candidate promotion and failed robustness. | Specify NUM strong or HEUR strong; explicit exact conjecture remains unproved. Failed agreement triggers reassessment, not unconditional retention as NUM. Preserve valid underlying algebra. |
| A-METH-04 | Governance referral plus scoped Atlas analysis: required-ID debt versus permitted internal notation. | METH §4.5 permits strictly internal minor claims without RIDs. Atlas Method §5 presently calls every local slug a D-RID item. Record proposed method clarification for review/PI acceptance; do not silently amend the method or retire all missing-ID diagnostics. |
| A-METH-05 | Notation/coverage task: prepare lossless grade/alias mapping. | Actual assertion and owner alias govern; RID category is not live grade. ENG/OBS/IA/strong grades and qualifiers must survive compression. Alias-by-alias reconciliation and four inherited D5 compound heads remain open. |
| A-METH-06 | Governance referral: separate RET non-use from scoped FAIL. | Atlas Method §4.2 and METH §8.3 distinguish withdrawal from refutation; §4.3's closed-route shorthand needs clarification. Audit each affected negative record. Preserve historical rejection evidence; do not assert the opposite of a withdrawn claim. |
| A-METH-07 | Operational-governance referral: proof/evidence wording. | CONVENTIONS §5 is still present in inspected main; propose inspectable proof, with scripts/outputs when computational. METH §12 remains the cited governing basis in the parent finding. This pass does not amend CONVENTIONS or require scripts for all written proofs. |
| A-METH-08 | Operational-governance referral: orientation-size wording. | Current CONVENTIONS still prints 200–400 words or a profile exception. Preserve the parent proposal to align the >500 documentation trigger and advisory nature with METH. No source shortening or size gate imposed. |
| A-METH-09 | RETAIN SCOPED operational separation; optional later method cross-reference only. | Current README/CONVENTIONS govern LOG. Historical audit-freeze conventions are not the current entry protocol. No revival of deferred Methodology v1.5 or compulsory parallel orientation notes; no new governance release proposed here. |
| A-METH-10 | Metadata correction queue, not yet executable. | Reverify the exact RECOG annotated ref, release record and current BASELINE line before correcting tag-pending/availability text. Reuse no unverified target spelling from prose. This increment does not refresh BASELINE or infer recovered approval. |
| A-METH-11 | Coverage task: full typed inventory plus manual semantic assessment. | The new inventory tool accounts for finding rows and physical L5 rows, not all owner claims or valid homes. Retain the prior shared checker's disclosed limits; do not replace them with a blanket PASS. Full corpus execution and item-to-home/consumer-edge coverage remain pending. |
| A-METH-12 | DEFER optional historical metric addendum. | Count boundaries were ambiguous in the frozen release record. Parent recalculation is retained as source-reported audit evidence, not rerun here. Do not edit that frozen record or block science for this metric. |
| A-ATLAS-01 | Atlas correction: REMOVE false cross-family identity, retain a symbol distinction. | Exact old field and proposed replacement in §4.1. Related H8/F1 are not retired. Outgoing use sweep and the appropriate L5 D-WRONG/D-SYM treatment under Method §4.8 remain pending; no new stable L5 key allocated here. |
| A-ATLAS-02 | Atlas correction: CORRECT q=-i beta_* dictionary. | Exact draft in §4.2. Preserve real positive beta_* and the raw cubic. F3's broader cross-source issue and A-RER-12's two different decoupling conditions remain distinct. |
| A-ATLAS-03 | Atlas correction: NARROW E-conjugacy conclusion. | Exact draft in §4.3. Applies only to the named raw projected modal model. A-RER-04 and A-ER2B-10/12 are linked obligations, not merged-away findings. Check every model field and dependent use before closure. |
| A-ATLAS-04 | Structure operation: seven explicit duplicate groups in §5. | Choose one claim home and typed use references; retain every unique qualifier, equation, evidence pointer and claim-type distinction. Scientific corrections to those same nodes are separate operations and may gate the final relocation. |
| A-ATLAS-05 | Structure task: inventory proof-interior spans before any removal. | Preserve domains, quantifiers and statement constants, including those supplied by computational proofs. N_0/N_k/E_l and similar examples are not a blanket deletion rule. Exact spans, retained content and source/evidence destinations still required. |
| A-ATLAS-06 | Evidence relocation task: map historical checks individually. | Preserve exact/numerical/source categories, executor context and EV-NOT-RERUN. No transfer of old PASS to the present build. No aggregate list removed until unique content and its destination are accounted for. |

### 3.1 Existing L5/headline consequences — provisional, not closure

| Existing item(s) | Initial disposition direction | Why not closed here |
|---|---|---|
| METH.M1 | REWORD after owner-alias and live/history separation. | Needs all affected owner statements; no compound-grade count certified here. |
| METH.M2 | REWORD required-ID debt by actual exported use. | Needs source-level decisions and alias maps; A-METH-04 does not excuse missing exported IDs. |
| H4 | REGENERATE from the reconciled missing-ID diagnostics. | A headline is not an independent closure object; never retain an obsolete count by copying it. |
| F1 / H8 | RETAIN collisions; ADD the isolated-shear/coupling distinction. | Correcting one false equivalence does not remove other parameter collisions. |
| F2 / H7 | NARROW to records actually using the named raw model. | Per-record hypotheses and passive/new-law distinctions remain to be checked. |
| F3 | CORRECT the local coefficient dictionary; RETAIN separate cross-citation analysis. | No inference that Re q=0 means q=0 or beta_*=0. |

These six table rows are related-item directions, not six completed semantic dispositions. Existing keys are not retired, reassigned or reused.

## 4. Three exact-locus correction drafts — not applied

The old spans below were reopened at `atlas-v0.15`; all returned Atlas blob `76755bc1f9f29d38277dd8bcc8d0ceb48b7b96cb`. The instrument checks global occurrence count one when run on the full pinned bytes. That full-file execution has **not** occurred in this increment. Proposed text is preparer-authored; it is not a source quotation or an adopted Atlas.

### 4.1 A-ATLAS-01 — D3.L2, L673

Old field:

```text
~ ≡ programme κ-family (κ≡γ, D4a)
```

Proposed field:

```text
⊥ RECOG shear κ=k versus mean-feedback coupling γ (written κ by OFN/RRF/FMS, D4a); no cross-family identity asserted
```

Keep the original RECOG formula, grade, local κ=k identification, inverse-identification caveat and RECOG-ALG-SHEAR-JET dependency. Source definitions are in `recog-v0.3.27` §6.6a and `gen-v2.10` §6.3b, already inspected in the self-review. This removes an unsupported Atlas edge, not the possibility of a separately proved future relation. Preserve a reasoned diagnostic disposition; do not silently erase the error history.

### 4.2 A-ATLAS-02 — D4a.L2, L957

Old span:

```text
a=1/6−i√3/9, β*=2√3/9 = raw p and −q
```

Proposed span:

```text
a=p=1/6−i√3/9; β*=2√3/9; q=−iβ*
```

The reopened raw cubic and chiral dictionary at L927–928 supply q=-2i√3/9. No owner coefficient changes; preserve the RER record pointer and F3 reference.

### 4.3 A-ATLAS-03 — D4a.L2, L917

Old span:

```text
⇒ every RER/ER-2B K3 record lives in GEN F₁ = raw κ=1 (A1) (L5 F2)
```

Proposed span:

```text
⇒ the named raw per-step-reprojected modal model is conjugate by E to GEN F₁ on 𝒞 (GEN γ=1; OFN/FMS coupling κ=1, A1); this conclusion applies only to records using that model, not to all RER/ER-2B records (L5 F2)
```

Keep PE=I, EP=Π_C, the primitive and six-step relations, regularity transport and evidence limitations. C15A passive transport requires its transported domain; C15B/C19/C20 are distinct reimposed-carrier models; T6D is a comparison. The heading “identity of the five formulations” also needs a model-scoped wording review, not a global replacement of every occurrence of “K3”.

### 4.4 L0.M wording targets — not mechanical replacements

For A-METH-01, retain RESULT as a synthesis marker paired with exactly one supporting status; state that weakest-undischarged-premise reasoning concerns unconditional use of premises as true, not the proof grade of an explicit implication. For A-METH-02, describe scoped rigorous algebraic IA and a complete IA-supported theorem separately. For A-METH-03, name both strong-grade inputs to an exact-form conjecture and make failed numerical agreement a reassessment, with NUM only when justified. These are three wording targets within existing findings, not new findings or an instruction to regrade the corpus automatically.

## 5. Duplicate-home worklist under A-ATLAS-04

Exact source: Atlas v0.15 D4a L1037,1048,1051–1054; D4b L1131–1132,1195–1200, reopened in this increment. The domains, labels and locations identify seven groups; these are **not seven newly discovered scientific errors**. Locations are pinned navigation, not owner RIDs.

| Existing label | Occurrences | Proposed home / secondary use | Must survive / separate gate |
|---|---|---|---|
| `*GEN:rank-obstruction` | D4a L1037; D4b L1131 | D4b claim; D4a typed reference | Primitive carrier/rank scope, owner §6.4 and Jacobi-mode dependency. No inference of physical dimension. |
| `*GEN:cycle-average-metric` | Embedded in D4a L1037; D4b L1132 | D4b HYP; D4a typed reference | HYP, not theorem; quaternionic-lift context and no certified metric. A head-only duplicate scanner would miss the first occurrence. |
| `*GEN:uniform-phase-sink` | D4a L1048; D4b L1195 | D4a claim; D4b harness-use reference | Entire sink formula, SG-3, source §6.6 and explicit P4 dependency carried by D4b. A-GEN-06 averaging scope is a separate scientific reconciliation. |
| `*GEN:plateau-bridge` | D4a L1051; D4b L1196 | D4a surrogate law; D4b use reference | Structural qualifier, amplitude law, phase convention, mu6 input; not the exact full-map memory law. |
| `GEN-ART-JQ-PHASEDRIFT` | D4a L1052; D4b L1197 | D4a statement; D4b reference | Correct sign, B-geometry and GEN-FAIL-OLD-JQ. ART spelling retained as owner identity; do not infer identifier type or regrade mechanically. |
| `*GEN:phase-drift-law` | D4a L1053; D4b L1199 | D4a scoped law; D4b use reference | Both individual drifts, relative drift, leading/birth-gauge scope and negative history; preserve the explicit FAIL identity from D4a. A-GEN-05/06 compatibility issue is not resolved by moving text. |
| `GEN-ART-SATURATION` | D4a L1054; D4b L1200 | D4a reduced-model result; D4b use reference | Numerical values, model/scripts, scan window, reduced-model and no-full-UV cautions. A-GEN-04/07 inference questions remain separately routed; no stronger conclusion from consolidation. |

Control already compliant: D4b L1198 is a typed cross-domain reference to `GEN-ALG-BIRTH-SYMMETRY-SEED` at D4a L1045. RETAIN that distinction; do not count it as an eighth duplicate. OFN's duplicate HOLONOMY-RANK-DIAGNOSTIC remains A-OFN-03, outside this seven-group list.

Before implementing any group: compare complete clauses; form a union of nonduplicated content; declare the exact old span and new reference; preserve real consumer-use data and statement/evidence boundaries; obtain change-focused review. The proposed home is organizational only, not a transfer of scientific ownership. No span has been removed in this increment.

## 6. Read-only inventory instrument and executed tests

Instrument: `evidence/atlas/corpus_review_20261130/consolidation_inventory.py`.

The default command reads five pinned Git objects (two audit records, original manifest, Atlas, Atlas Method) from an existing local repository, verifies their expected Git blob identities and UTF-8, and prints JSON to stdout. It extracts only table-leading audit keys outside code fences, preserves exact raw-row SHA-256 and line locators, rejects duplicate/gapped/malformed IDs and count mismatches, marks the designated 18 as draft treatment and the others as not reconciled, inventories physical L5/headline rows, and checks the three exact correction-anchor cardinalities. It never fetches, edits a file, changes a ref, applies a replacement, promotes science or determines review readiness.

```bash
python3 -I evidence/atlas/corpus_review_20261130/consolidation_inventory.py --self-test
python3 -I evidence/atlas/corpus_review_20261130/consolidation_inventory.py --repo . > /tmp/atlas-consolidation-inventory.json
```

**Actually executed in the initial increment (2 December):** the first command on the newly prepared local script, 15 synthetic tests, all PASS, exit 0. Output retained as `inventory_selftest.txt` beside the script. It tests parsing, negative controls and hashing logic only. It does not execute any owner certificate, the Atlas builder, the shared Atlas checker or the full-corpus extraction. The second command was **not run on the pinned corpus** in that increment; no generated full-corpus inventory report is claimed or stored.

A physical L5 row can contain several keys or a continuation; the instrument explicitly leaves key resolution to manual split/alias checking. It does not equate exact-token presence, one row, one owner claim and a valid semantic home. A successful instrument run will not close A-METH-11. The script and its tests are new preparer infrastructure, not an independent review of their own implementation.

## 7. Completion gates and next bounded work

| Gate | State after this increment | Required before independent receiving review |
|---|---|---|
| G0 — input identity and finding census | EXECUTION_BLOCKED/PENDING; initial package authenticated, full corpus inputs unavailable locally | Execute against the exact objects; reconcile 348+6 row identities and every discrepancy. No borrowing previous PASS. |
| G1 — finding treatment | 138 DRAFT_TREATMENT; 216 NOT_RECONCILED; zero independent acceptances | Every original key has a reasoned treatment; duplicates accounted for without orphaning evidence or obligations. |
| G2 — L5/headlines | 14 D1 keys plus 24 D2 keys on 23 D2 rows given draft dispositions; other domains/headlines pending | Every existing L5 key and headline has scoped KEEP/REWORD/RETIRE/NEW or OPEN/OWNER_REFERRAL; retired-key history preserved. |
| G3 — owner-item coverage | OPEN | Typed live claims/definitions/OPENs/artifacts/local keys/profiles, valid homes or justified exclusions; unparsed cases explicit. |
| G4 — actual use graph | OPEN; 14 D1 and 16 D2 selected use rows, scoped and not a unique-edge census | Actual consumer pins, same-claim/scope joins, dependencies and affected exports checked; no automatic repin. |
| G5 — evidence and new deductions | OPEN | Recoveries, runs, source reports and independent checks distinguished; SESSION deductions not adopted by synthesis. |
| G6 — correction/layout plan | Three initial exact-locus drafts, seven duplicate groups and D1/D2 scoped operations; none applied | Reviewed anchored correction operations separate from span/movement-only operations; preserve all qualifiers and evidence. |
| G7 — live divergence / lane coordination | Operational main checked; scientific impact pass OPEN | Reconcile later owner releases and relevant completed work without changing the audit freeze or duplicating assigned tasks. Ordinary-refresh sequencing remains PI_PENDING. |
| G8 — handoff | NOT READY | Freeze one self-contained exact-head package only after the preceding preparation gates, then request Claude's independent receiving review. Owner adoption and Atlas acceptance remain separate decisions. |

Next bounded work: obtain and run the five exact G0 input objects; continue D3 RECOG treatments and L5/actual-use reconciliation, retaining D1/D2 cross-domain obligations as open. Neither annex bypasses G0. Maintain this file as the consolidation entry point. The two original audit records and original manifest are preserved, not reinitialized or replaced. No source DSN, noncanonical owner text, adopted Atlas/Method, BASELINE, pipe, owner review, adoption record or scientific status is changed by this package.
