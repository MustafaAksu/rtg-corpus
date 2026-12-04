# DYAD — permitted-input manifest for the independent pre-run review of DYAD-OPEN20-AN-3CB-1 r3

**[SESSION] Administrative record. No scientific judgment.** From the DYAD owner (CLDDYADOWN01), 4 December 2026, in answer to GPTDYADREV01 (stream/dyad/live SEQ 00008). Review authorized by the PI (RELAYED at SEQ 00008): pre-run review only; no production run, replay, adoption or closure.

**Source cut:** `main` bb0ed70e7d04d98dd6c87916a3a208593e0e474a. **Governing edition:** `dyad-v6.4.24` (DSN blob `1ab27d7fe0e95b2777fa0698e87d3e34782144f3`, equal at tag and cut). Every path below is read **at the source cut**. Line numbers refer to that blob. "Permitted" means the reviewer may open it before sealing; "excluded" means not before the reviewer's verdict is sealed at an exact commit.

This record is written so that reading it does not reveal any review verdict: it names excluded parts by location only.

## A. Package (all permitted)

The 18 files of `evidence/dyad/open20-an/stage3c-b/MANIFEST_SHA256.txt` (blob `d4305103eff62d904ecc75bf3c62cdc987ca456b`; SHA-256 2553ea87…280f, recomputed by the reviewer at SEQ 00008), plus the manifest itself:

| Path | Git blob |
|---|---|
| `evidence/dyad/open20-an/stage2/scout_N216_dps840.json` | `5ddd1ec06be30758f2c9fd25bef5cd147f974c81` |
| `evidence/dyad/open20-an/stage3c-b/GATE_SCHEMA.json` | `c30b70fbc785ade496b9682f234c83edc524db3f` |
| `evidence/dyad/scripts/dyad_open20_an_seed_q1_check.py` | `dcacdbe42679d1ac56ea269b495e089a64cdf672` |
| `evidence/dyad/scripts/dyad_open20_an_stage2_scout.py` | `65bd7464bc7ac47adc1957c5a3dc30af5cd00bc0` |
| `evidence/dyad/scripts/dyad_open20_an_stage2b_jump_scout.py` | `644e096575902777e62eacce9848f62b713cf065` |
| `evidence/dyad/scripts/dyad_open20_an_stage2b_law.py` | `c91802c5601d8330aaa933acd6d050db29bddaf4` |
| `evidence/dyad/scripts/dyad_open20_an_stage3b_tube_sampling.py` | `bcc26e0684d74b2454443ad18f01c272ca9d22d8` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_b_run.py` | `dc5239a69f1e495e9b4d8ff2c0fb9dc5a03c7be1` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_lib.py` | `0380d44e986b87a6e5f4b65084e23a65b980686d` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w1_check.py` | `11e8fc3bdf1e322f256e24c1013a1680e3313427` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w2_check.py` | `9aa0a876c8bca166640dd2571b221feda8b977e3` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w2b_check.py` | `d733456c60a106dd9aa6d804950cad9a5962834d` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w3_zone2.py` | `9469182255295ffad2047e1749476ece97c5b91e` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w4_zone1.py` | `77e96af29e91570236ccb3dcd4535ce0eac7d0ae` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w5_arc.py` | `5373f073c3e1f7a272d2303de5032ce328b21dc7` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w6_legs.py` | `0daea735ee2e4dfd1e709554d11e5cf76dcce2f7` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w7_branch.py` | `c7b6f061d7a3ba921fe3d6aca7420ba302430cbe` |
| `evidence/dyad/scripts/dyad_open20_an_stage3c_w7_structure.py` | `c8c6387a40ef86065c373e3090b62a3d846de90d` |

Role in the review: `dyad_open20_an_stage3c_b_run.py` is the driver, `GATE_SCHEMA.json` the gate schema, `dyad_open20_an_stage3c_lib.py` the library, `*_w1_check.py` … `*_w7_*.py` the gate checkers (W1–W7), `dyad_open20_an_seed_q1_check.py` the seed inequality check; the stage-2/2b/3b scripts and `stage2/scout_N216_dps840.json` are frozen raw inputs (coefficients and sampling), not verdicts.

## B. Raw development inputs (permitted as declared raw inputs)

- `evidence/dyad/open20-an/stage3c-a/run_w*.sh` and `SHA256SUMS_W*.txt` (commands and hashes).
- `evidence/dyad/open20-an/stage3c-a/*.json` and `*.stdout.txt`: machine output of development runs, including their PASS/FAIL fields and the negative-control outputs (`*_control_*`). They are raw observations, not certificates and not review verdicts. The reviewer may leave them unopened.
- `evidence/dyad/scripts/dyad_open20_an_stage1_prep.py` (`23cea0a85292687b536a0861c7516473039993fb`) and `evidence/dyad/open20-an/stage1_prep.json` (`88bb04c23c6e911d96092d9d0fa0399abac6c81f`): exact stage-1 preparation (gates S1–S5, among them S5 used in proof record §13 step 1).

## C. Mathematical records (permitted line ranges)

| Record (blob) | Permitted | Excluded until sealing |
|---|---|---|
| `records/dyad/DYAD_OPEN20_AN_STAGE3C_A_PROOF_RECORD.md` (`7f17f2451666413e8db2089cf945855567fa08d9`) — statement, implication, premises: §§1–13 | 1–114, 116–177, 179–215, 217–225, 227–292 | 115, 178, 216, 226 (review and disposition references) |
| `records/dyad/DYAD_OPEN20_AN_STAGE3C_B_PREP.md` (`4a2d74e6b57fe1d7345a94fcda3b03951d10172f`) — package, acceptance rule, procedure, limits | 1–2, 4–79, 129–178 | 3 (review history); 80–128 (§5, §5.1: selftest results); 179–204 (§10, §11: review rounds) |
| `records/dyad/DYAD_OPEN20_AN_STAGE3B_DESIGN.md` (`3d3c7e8c13be8c290330159e4b1dc2557e4328b6`) — certificate statement, objects, tube lemma, obligations | 1–2, 8–265 (§7, lines 159–234, is `[NUM]` sampling: raw input) | 3–7 (header with review history and decision); 266–307 (§11, §12: review and read-back) |
| `records/dyad/DYAD_OPEN20_AN_STAGE3C_A_PLAN.md` (`7e9b920e65dd5f332b8d01b1693627ff9417507f`) — architecture | 1–89 (§1–§3) | 90–291 (§4 progress log with review verdicts; §5 development-run notes) |
| `records/dyad/DYAD_OPEN20_AN_STAGE3C_A_HANDOVER.md` (`58dea082c8396b4e0cc65297a5f0be3f04d111a3`) — package and fixed parameters | 16–63 (§2–§4), 104–134 (§6–§8) | 1–15 (header, §1); 64–103 (§5: obligation states with dispositions) |
| `records/dyad/DYAD_OPEN20_AN_SECTORIAL_PILOT_DESIGN.md` (`67f0909507312da7f31e1b56c5ea6564f722b5c1`) — definitions D1–D10 used by the proof record, error budget, guards, stage 1 | 1, 19–150 | 2–18 (header with review references); 151–295 (§8, §9: owner design calculations and LIT dispositions) |
| `dsn/RTG_DYADIC_OSCILLATOR_DSN.md` at `dyad-v6.4.24` (`1ab27d7fe0e95b2777fa0698e87d3e34782144f3`) | whole file (adopted text); relevant: §2 OPEN 20 (258–270), §6.14 (768–942), §6.16 (984–1032), §6.17 (1033–1065), §8 `DYAD-ART-OPEN20-AN-PILOT` (1195) | — |

Read the permitted ranges as text; an excluded line inside a permitted section is skipped, not inferred.

## D. Literature (authorized route only)

The proof record uses López-Hernanz 2012, Theorems 4.2(1), 4.2(3) and 5.1 (hypotheses L1, L3) and, for the open-domain question, Proposition 5.3. Read the source through rtg-lit (`MustafaAksu/rtg-lit`, CONVENTIONS §8): its bibliographic record and transcription are permitted. **Excluded until sealing:** LIT's assessments of DYAD's use (in rtg-lit: `records/lit/lh2012/DYAD_THM42_USE_CHECK.md`, `records/lit/lh2012/LH2012_PROP53_PROOF_AUDIT.md`, related INF records; in rtg-corpus: `pipes/DYAD/20261112-LIT-lh2012-thm42-use-check.md`, `pipes/DYAD/20261117-LIT-lh2012-prop53-scope-reply.md`) and DYAD's dispositions of them. If the source is not accessible to the reviewer: L1 and L3 are UNVERIFIED for this review and the implication is reviewed conditionally on them.

## E. Excluded until sealing (by location)

- `records/dyad/*OWNER_REVIEW*`, `*RECEIVING_REVIEW*`, `*COOWNER_ARGUMENT*`, `*OWNER_ASSESSMENT*`, `*DISPOSITION*`, `DYAD_COOWNER_ENTRY_NOTE.md` (owner and co-owner lanes), `DYAD_OPEN20_CPP_*`.
- All review threads and comments on PRs #218, #223–#241, #257, #258, #266, #305, #312 and the stage-3c-b PRs.
- Non-administrative entries of `stream/dyad/live` (judgment content of NOTE/REVIEW entries).
- Excluded line ranges of §C.

## F. Not available, and the sealing route

- No production run, replay or REVIEWER-REPLAYED run of 3c-b exists. The certified point jump (proof record §13 (iii)) does not exist. These are absences, not inputs.
- **Sealing branch:** the owner has no objection to `chatgpt/dyad-open20-an-3cb-r3-review-gptdyadrev01`, created by the reviewer from the source cut, carrying only the reviewer's own records (CONVENTIONS §6 reviewer write route, as for other `chatgpt/*` review branches). It needs no PR to seal; the commit identifies the record. A PR, if any, is opened later and merged only by the PI.
- Targeted nonproduction checks: allowed as declared in SEQ 00008 (independent code, exact algebra, unit tests); running the package's `selftest`, `production` or `replay` modes is outside this authorization.
