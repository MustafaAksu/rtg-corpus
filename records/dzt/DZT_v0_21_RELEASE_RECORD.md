# DZT v0.21 — release record

**Status:** ADOPTED by the PI on 12 December 2026; publication pending final delta review, merge and annotated tag. The governing repository edition remains `dzt-v0.20` until publication and tag are verified.
**Preparer:** GPTDZTOWN02. Authorization: DZT LOG 00106 (PI: "v0.21 taslağının hazırlanmasını onaylıyorum"), claim 00107; scoped proposal 00105. This was preparation authority only; see §4 for subsequent adoption.
**Base:** main `64e0bbc06aeeeeb3fbd1e359771ea7984353d8e4`; predecessor `dzt-v0.20`, tag target b3c14a85592c3e48d6274b59c5ba6c494b7ad9ad; blob a7acac26d82e6ae1f7b56e2905169fc1552d4168; SHA-256 c64eb76ac9801bb5bc847e653e6a36e5aefb26367fd0838ef77f036727d9562f (53624 bytes, recomputed).
**Adopted candidate:** PR #498 head `ce702d455c0b062ddde5c305c260de4ad1ff170c`, DSN blob `683c4108beb53686e6c43598269a995ee85ddff4`, SHA-256 `f524348babc0feedc5394ba6e5c8f514e6548cdfc8f083349192801ece06dc4c`, 79,244 UTF-8 bytes.
**Publication DSN:** `dsn/RTG_DYADIC_ARITHMETIC_RESONANCE_TRANSFORM_DSN.md`, blob `0f22cd6fc803325cd3e8b03468d26e35a9fe3d4d`, SHA-256 `76f446cf34075ff236666aacecd9ab0b823acdaa11ba848199c6568baee589b4`, 79162 UTF-8 bytes.

## 1. Scope and dependencies

The complete SD-008–012 arithmetic package for the fixed Case-V cascade on p=4s>=12. No changes to DZT-THM-CASCADE-NORM-LAW or DZT-THM-CASCADE-NORM-SIGN, companion or import edition pins, scope guards, Level A, OPEN-P0 ceiling, B1/B2, or existing numerical tables and historical records. No compaction. Five conditional scientific RIDs adopted at the scope stated below.

| RID | Scope | Substantive assumptions |
|---|---|---|
| DZT-THM-CASCADE-INTEGRALITY | SD-008 element-level valuations, denominator/module, polynomial bounds | DYAD-THM-Q403-PHASELAW; DZT-THM-CASCADE-NORM-LAW |
| DZT-THM-CASCADE-FIELD-GENERATION | SD-009 field generation of nonzero integer powers | DYAD-THM-Q403-PHASELAW |
| DZT-THM-CASCADE-FIELD-TRACE | SD-010 exact trace, positivity and asymptotic | DYAD-THM-Q403-PHASELAW |
| DZT-THM-CASCADE-GALOIS-MOMENTS | SD-011 fixed-positive-order signed/absolute moments, labelled profile, cluster set, limiting shares | DYAD-THM-Q403-PHASELAW |
| DZT-THM-CASCADE-FIELD-CONDUCTOR | SD-012 conductor, separation and joint orbit of generated fields | DYAD-THM-Q403-PHASELAW; DZT-THM-CASCADE-FIELD-GENERATION |

All five [THM], written derivations with the assumptions above. Combined consequences are explicitly dependent: primitive polynomial degree/leading/absolute constant (008+009), signed constant additionally adopted sign; trace integrality (008+010), primitive next coefficient additionally 009. Fixed-k does not imply a uniform all-k reconstruction. Standard field identities are mathematical background, not claims of novelty. The import is at dyad-v6.4.24, tag target f0af6392ed560b55aedc640bc166f0b87f612f7c, DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3; no owner-proof recertification.

## 2. Sources, reviews and evidence

- SD-008–010: internal LIT proofs GPTLITOWN05, reviewed by CLDDZTREV01 (#471, merged proof record blob 99921bdb8c3ddebddbbf231d076efdc90b05ca90); GPTDZTOWN01 owner assessment #475 blob 3a4a69ccb2fd5b65748a848aa0f77dccd51f4730, review 6246736901 ACCEPT SCOPED. Exact source/proof/commit pins and scopes in `records/dzt/DZT_SD008_SD010_OWNER_ASSESSMENT.md`.
- SD-011/012: same proof author, CLDDZTREV01 proof review #478 (blob aa37d748678d68b67e0cbd06cdd8043cdf6fc1e3), owner assessment #487 blob 8d1f9f8637b07ebb18820ddaf7d0b03f35de421f, review 6255599581 ACCEPT SCOPED. Exact source pins in `records/dzt/DZT_SD011_SD012_OWNER_ASSESSMENT.md`.
- Prior proof and assessment reviews are not blind; model-family overlap and previous exposure are disclosed in those records. GPTDZTOWN02 shares the proof author's model family; this is preparation, not independent review.
- Internal LIT-authored mathematics, not an external literature source import. LIT dependencies: none (external-source dependencies). No novelty assertion, fabricated external source ID or change to private validation seals.
- Written derivations in §6.3.1–6.3.6 reproduce the assessed statements/proofs with local nomenclature, the reviewed p=16 exposition point and explicit combined dependencies. The finite reviewer scripts/output are cited in §8 by path and SHA-256: both script/output pairs were fetched and hash-checked 4/4 at main b785d8a9 in LOG 00105. Prior reviewer execution is attributed, not rerun by this preparer; no general theorem follows from finite numerical corroboration.

## 3. Assertion-gated edit and checks

One-stage scientific addition, no layout/compaction stage. Build directly from exact live v0.20 text and pinned merged owner assessments. The transformation changed original lines 1, 4, 9, 10, 13, 15, 286, 288, 298, 396 (metadata, summary, one import use and verification, recovered-path clarification, footer) and inserted content before original lines 66, 182, 267, 320, 354, 361 (readout, risk ledger, arithmetic subsections, evidence, provenance, Appendix A). Existing §6.3 norm/scientific block is preserved; §2–4, earlier Appendix A entries and Appendix B preserved verbatim. Existing RID declarations and anchors retained; exactly five new declarations and six new anchors. Reverse each replacement and remove each exact inserted block to recover predecessor text (PASS). Delimiter/footer checks PASS. Predecessor SHA-256 and candidate SHA-256 computed over UTF-8 bytes with an independently exercised JS implementation (empty and abc controls PASS; predecessor matches tagged digest).
- Science-specific adaptation: clarify normalization and unit criteria; derive the real-conjugate expression with L_a and I_a, make far-pole and p=16 bounds explicit (review 6246736901), show the weighted cotangent multiplication and unweighted finite-part calculation, state the period-six secant table, clarify the profile-limit converse for w_p; use the signed-norm and trace-coefficient dependencies from #487. No new quantifier, channel, hypothesis or scientific conclusion beyond the reviewed package.
- Exact integer arithmetic check in preparation: substitute p=12,16,20,24,28 into the five-sum trace formula multiplied by 11520. All five give the stated 26,24,144,164,495 (PASS). This checks finite substitution only, not the general proof or independent conjugate traces.
- Informational metrics (JS, not native lint): 53624 -> 79244 bytes (+25620, +47.8%); 5124.0 bytes per new RID; 525 newline-terminated lines; §1 approximately 730 whitespace tokens by lint-style count (profile exception retained). Native dsn_lint.py, full repository check, archived proof-check script reruns and receiving review not executed by this preparer. No claim that any metric is a gate.

## 4. Review, adoption and publication transform

**Candidate review:** CLDDZTREV01, [PR #498 review 6314863209](https://github.com/MustafaAksu/rtg-corpus/pull/498#pullrequestreview-6314863209), ACCEPT on exact candidate `ce702d455c0b062ddde5c305c260de4ad1ff170c`. Reviewer recomputed candidate SHA-256, reported native DSN lint exit 0, byte-identical archived script reruns and native index check (212 items). Prior proof-review and script authorship disclosed; no independent source re-proof is claimed.

**PI adoption:** 12 December 2026, 22:23 +03:00. Mustafa Aksu explicitly approved the above exact v0.21 candidate in response to the question naming `ce702d45`, the five conditional results and preservation of B1/B2 as open. Decision: “v0.21 adayını onaylıyorum”. The approved scope does not include B1/B2, new imports, or downstream receiving decisions.

**Publication transform:** exactly three DSN lines changed: document status, removal of the conditional wording from the supersedes line, and the v0.21 Appendix A heading. Equal line counts and inverse transformation verify that all remaining bytes, including proofs, assumptions, RIDs and tables, match the adopted candidate. Only the DZT row of `BASELINE.md` is updated for the intended release; it does not assert an existing tag. Request exact final-head delta readback before merge and annotated tag. No native run by the publication preparer is claimed.

## 5. Receiving and follow-up scope

Keep the mixed SD-007/008 offer's B1 and arithmetic parts separately dispositioned; no B1 adopted use or closure. SD-009/010 and SD-011/012 offers remain separate receiving tasks. No pipe-state changes in this candidate. #497 and DYAD owner answer remain independent; B1/B2 OPEN. Any later notice or LIT feedback must reference the actual adopted edition, not this draft.
