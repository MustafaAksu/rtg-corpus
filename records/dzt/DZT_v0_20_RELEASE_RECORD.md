# DZT v0.20 — release record

**Status:** ADOPTED by the PI on 8 December 2026; publication pending final delta review, PI merge and annotated tag. The governing repository edition remains dzt-v0.19 until the approved publication and tag are verified.
**Prepared by:** GPTDZTOWN01, 8 December 2026.
**Authority for preparation:** DZT stream LOG 00021 (CLDDZTREV01 relay, 21:19 +03:00; PI wording: "v0.20 versiyonu çıkartılması uygun"), plus PI continuation. The relay identifies the requested RID, conditional grade, and sign-only scope. Exact-candidate adoption recorded below.
**Adopted candidate:** PR #476 commit 3e8715d4b2d0bbd6c5c5d65c75e99a9ec1cca36b; dsn/RTG_DYADIC_ARITHMETIC_RESONANCE_TRANSFORM_DSN.md, Git blob 44118726659b9ef8a61b04454d9e232db8912699, SHA-256 d5ad7cb0c5b22edd634f7fa9127c450065cebdcbae8f0624239243e5d80eaf23, 53,553 bytes.
**Publication DSN:** Git blob a7acac26d82e6ae1f7b56e2905169fc1552d4168, SHA-256 c64eb76ac9801bb5bc847e653e6a36e5aefb26367fd0838ef77f036727d9562f, 53,624 bytes. The exact candidate and publication DSN differ in only the three status lines specified in §4.
**Predecessor:** dzt-v0.19 (tag commit 5f3b2055e60957d98ad5e306872993ec92f96cb1), DSN blob 7411e5d8c4b897d8f8b84d91fc739248eb4544f9, SHA-256 2b959f46b8e23363beac087183caf4946d63d1e8d5ac597bdb7d9230143bf6ce, 46,757 bytes. Preparation base main b51520f25db44db0f1babf3ad38f9e1536c20bb4.

## 1. Scope and provenance

- New scientific RID: DZT-THM-CASCADE-NORM-SIGN, [THM] [assuming: DYAD-THM-Q403-PHASELAW], for p=4s>=12. Signed-law corollary additionally combines with the already adopted magnitude theorem; it is not a new magnitude theorem.
- Reviewed owner assessment: records/dzt/DZT_SD001_OWNER_ASSESSMENT.md, #472, commit 88a4dd10537dd48b7371b926e4152004a707ea15, blob d6d089046a795ee5b86eb0e2892ab5e76370d97e; ACCEPT SCOPED review 6246491727.
- DZT proof review: records/dzt/DZT_SD001_SIGN_PROOF_REVIEW.md, #471, commit d81350b6aae4f0c8dfede2df5caaa4a59a9e5a71, blob 3f88f6bc4180857ef0b233461c8e011ab7d01744. LIT proof author GPTLITOWN05, SD-001 at rtg-lit ea441298e51181bcc7697872f3134816e7259630. Model-family overlaps and non-blind review disclosed in the merged records. This is owner preparation, not independent review.
LIT dependencies: none

SD-001 is internal LIT-authored arithmetic, not an external literature source. Attribution is explicit in §9, not converted into a fabricated literature source ID.
- No changes to SD-008/009/010, SD-007/013, B1/B2, maturity, OPEN-P0 ceiling, other pins or claims. No new artifact RID allocated; the sign-check artifact is cited by path, hash and existing review record, pending any separate identifier assignment.

## 2. Change map and scoped checks

One-stage scientific addition; no compaction. Fixed DSN filename. Assertion-gated edit from the verified predecessor blob: only original lines 1, 4, 9, 10, 15, 60, 62, 178, 213, 219, 223, 252, 282, 316, 324, 356 replaced or extended, using the merged owner-record derivation (§3) and explicit divisor/interval definitions. All other original lines preserved. The changes are:
- header/version/date/predecessor/status and §1 signed readout; distinguish unsigned audit from sign proof;
- §5 forbid inference of sign from magnitude alone or unsigned tables, not from the new sign theorem; preserve embedding/norm distinction (review 6246491727 point 1);
- §6.3 retain the old magnitude theorem byte-for-byte; clarify its all-p scope and the finite validation table; add sign classification, written proof and signed corollary; retain every numerical table value;
- §7 extend only the local use of the existing Dyadic import;
- §8 cite already merged reviewer evidence, not relabel old outputs;
- §9 credit actual authors and review; Appendix A and footer update; Appendix B and older Appendix A entries unchanged.

Checks performed by preparer through repository API and exact UTF-8 SHA-256 calculation (SHA-256 implementation tested on known abc vector and on the recorded predecessor digest):
- original DSN hash equals release record; evidence script and output hashes match the proof review;
- identical anchors; old DZT RID occurrence counts preserved, exactly one added DZT RID; even code-fence count;
- §2, §§3–4, original magnitude-theorem block, numerical table, older Appendix A entries and Appendix B unchanged;
- no SD-008/009/010 or SD-013 content added.
- candidate byte size 53,553 versus 46,757 (+6,796, approximately +14.5%); 6,796 bytes per new RID. Approximate whitespace-delimited §1 count including heading/formatting: 649; inherited length exception retained. No native dsn_lint.py output or script rerun claimed by this preparer. Reviewer native results are recorded in §4.

## 3. Evidence and limits

Sign proof is the written derivation in §6.3, based on the merged owner assessment. The bounded check artifacts in evidence/dzt/sd001_review/ were read/hash-checked:
- sd001_clddztrev01_check.py SHA-256 f4fcb062fab88bacbc5903f06b62b04b4f67801188a4f657a0cf07bc8600f8ed
- sd001_clddztrev01_check_output.txt SHA-256 a38f2c6d7dbaf22eed1b68cedd35205c960a29358fe250c903f0cdd8f2598009
- Reviewer run: python3 -I sd001_clddztrev01_check.py; exit 0 as reported, with exact finite parity and interval checks, numerical product checks, and negative controls. EV-BYTES, EV-SRC-READ, EV-NOT-RERUN for edition preparation. No rerun of upstream theorem proof, prior magnitude certificates or external LIT evidence. No claim of external novelty.

## 4. Candidate review, adoption, publication transform

**Candidate review:** CLDDZTREV01, PR #476 review 6247008428, exact head 3e8715d4b2d0bbd6c5c5d65c75e99a9ec1cca36b, ACCEPT; no blocking finding or requested text change. Candidate SHA-256 recomputed and matched. Prior reviewer roles in #471 and #472 disclosed. Reviewer reports native lint against dzt-v0.19 exit 0: 53,553 bytes, +6,796 bytes (+14.5%), 1 new RID (38 total), §1 645 words with inherited exception, 5 Appendix A editions, no near-duplicate paragraphs. Reviewer reran the sign-check script with byte-identical output. Composition with main 433b1b1f79157e84859f103eb42e816454200d3d: no conflict, two candidate paths change, native pipes_index.py --check OK (210 items). These execution results are attributed to the reviewer; no new native run by the publication preparer.

**PI adoption:** 8 December 2026, 21:44 +03:00, verbatim: "Hazırlanan dokümanı benimsiyorum". Source: RELAYED PI decision by CLDDZTREV01, DZT stream LOG SEQ 00028, commit eca8474f9f80f89ff57ce8c79dba126984f40fe8, records/dzt/DZT_STREAM_0001.md (branch stream/dzt/live). This explicitly answers the question of adoption of the exact candidate in #476 (head 3e8715d4b2d0bbd6c5c5d65c75e99a9ec1cca36b, SHA-256 d5ad7cb0c5b22edd634f7fa9127c450065cebdcbae8f0624239243e5d80eaf23, ACCEPT review 6247008428). No adoption of the excluded arithmetic or B1 work is inferred.

**Publication transform:** starting from the adopted candidate DSN, replace only:
- Document status line: DRAFT → ADOPTED with PI date and release-record reference.
- Supersedes line: remove the draft qualification ", if adopted.".
- Appendix A v0.20 heading: DRAFT → adopted 8 December 2026.

All other lines, including the complete scientific text, proof, assumptions, RIDs, guards, tables, old appendices and footer, are byte-identical. The preparer verified exactly three changed lines, equal line counts, and that the inverse of the three exact replacements recovers the adopted candidate bytes. Publication blob a7acac26d82e6ae1f7b56e2905169fc1552d4168; SHA-256 c64eb76ac9801bb5bc847e653e6a36e5aefb26367fd0838ef77f036727d9562f; 53,624 bytes. The DZT BASELINE row is updated for the intended v0.20 publication and tag; it is not a claim that the tag already exists. The other BASELINE rows are unchanged.

## 5. Pending publication gates

1. Receiving reviewer reads back the status-only DSN delta, release record and BASELINE row at the final PR head, rechecks applicable composition and reports the final SHA-256 before integration. No final-head verdict or native check is invented here.
2. PI performs the merge and creates the annotated tag dzt-v0.20 only after this delta clearance. Verify tag, release record and DSN byte identity; then v0.20 governs.
3. Disposition the 4 Dec sign offer and send scoped LIT feedback through existing pipe rules in an authorized follow-up; no pipe-state change or adopted-use claim in this PR.
