# K5 contraction B — frozen full-population proposal runner

[SESSION] GPTDYADOWN01; 2026-12-06. #462 merged at 43c07ebe6ffb9ee2b7706189d7465e0aaef847cf. PI B authorization relayed in LOG 00038, under owner conditions 00027: one complete no-split same-horizon pass, owner exact-head review before any run, independent full replay and separate PI acceptance before applying any intersection as exclusion, cover or next-stage input. Feasibility is conditional on the original K5 graph/tube hypotheses. No actual B evaluation in this preparation.

## Identity and implementation

Unchanged local helper entered on upload/dyad-k5-contraction-b-20261206, commit 4376d1d2b4e102639473ac6049b074bcf0191717; source byte readback matches local tested file. `run_b.py` SHA-256 b025cabba23956d59f8fec3a6c41459b20641a09d3039c28ef8ff5d905678e8e, Git blob 3bde9bd96d25d3c23c3ff3ce0316d6c62ab2a89b, 19815 bytes.

Pins: merged A cut 43c07ebe6ffb9ee2b7706189d7465e0aaef847cf; A ledger aa07a7300f0a482b3cd78b9b786b6180062640c8151d53b0aa59bbe65c0e2125; A helper 014c78811a9d111049976c5f08f1b2c64bc203cd2c0a99a637fb3c35d7ae89b6; original population SHA-256 44dd224a7b05402364a4e5c8359aba23cad8efab0aa555b025eee77ae10d8d83, 2640 distinct depth-1 rows, original L1 hull radius 3714523421042452277742559632711178737172657526167195841067591670835648596 / 2^256. Reuse A's exact successful readout and sample's pinned interval library, transfer, source archives and member hashes. Reconstruct the frozen 55 sample selection from the full population and verify A ledger prefixes and geometry. Generated B library SHA-256 d86d7b867288379f3ea462626b03fa85be5462ca4eb3ab4b6ff67d709ff41c4d (local reconstruction from exact ZIP); generated B driver SHA-256 786bc3a35dd61e6847520aa28165c9fda93f8c1ed2f8d481a939dc1094646e2b (independent connection-side byte substitution from accepted A). Only count/selector/usage substitutions change the A source; no M, jet, arithmetic, readout or subdivision law changes. Native B source preparation and build are not yet executed as an integrated run.

## Pass and retention contract

One attempted K=5 child per original row, fixed original order, original affine lift; no retries, split, extra iteration or cover mutation. Valid 41-field geometry checked by both the prior sample integer validator and A corner/centre/radius validator. Every valid sample anchor must reproduce the complete A row after changing only its row index to the population index; otherwise STOP. Unresolved anchor stays original and is reported as unmatched, not silently counted as a replay.

The primary proposal uses inherited lb, and ell2 comparison is separate. Exact integer closed bbox intersections: disjoint -> CONDITIONALLY_EMPTY_NOT_APPLIED; nonempty -> CONDITIONAL_INTERSECTION_NOT_APPLIED. Both remain proposals, not deletions. OLD_DOMAIN, JET_DOMAIN_FALLBACK, timeout, or missing stdout on expected exit codes keep the entire original rectangle in both variants. Any unexpected exit, malformed nonempty output, inconsistent identity or invariant failure stops; raw attempted result retained. No completed summary on partial coverage. Per-row timeout fixed at 180 seconds; no parallel scheduling in this version.

Raw stdout/stderr retained losslessly as base64 in raw_jobs.jsonl. Offline rederivation requires all 2640 ordered distinct IDs and validates candidate_rows.jsonl, valid_geometry.tsv and summary.json byte-for-byte; the summary carries exact hashes, counts, candidate-hull radii, anchor matches, zero operational exclusions and no next-stage input. Empty entire candidate hull in either variant is INCONCLUSIVE, not a certificate. No frontier-format output is emitted. All unresolved rows retained. Return 0 means only complete all-valid conditional proposal with both nonempty candidate hulls; return 2 means unresolved or empty-conditional-proposal incident; return 3 means stopped/incomplete error. The separate owner replay is a fresh dynamics run, not the offline verifier.

## Tests and commands

Local author: Python compilation PASS; 20 positive and 12 negative synthetic controls PASS, including a full-cardinality synthetic raw-job ledger (1 mock valid, 2639 timeouts), byte-identical offline reconstruction, unresolved retention, missing/duplicate row refusal, tampered candidate refusal and empty-proposal incident. Missing authorization receipts refused before output creation (exit 3). The initial synthetic full-ledger test exposed missing mock header attributes; corrected in the local test fixture before this frozen version. No scientific result from these tests. No full native B preflight/compile, dynamics or owner review yet.

Preparation (no dynamics, new directory outside clone):
```bash
python3 -I run_b.py /path/to/rtg-corpus /path/to/new-b-preparation
```
Only after exact-head owner review, execute with a different new directory:
```bash
python3 -I run_b.py /path/to/rtg-corpus /path/to/new-b-run --run \
  --pi-authorization 'LOG 00038: B-only, 2026-12-06' \
  --owner-review '<actual exact-head owner review reference>'
```
Offline verification of that completed directory:
```bash
python3 -I run_b.py /path/to/rtg-corpus /path/to/new-b-run --verify
```
Receipt strings are provenance, not authentication. Clone must contain all immutable pins. Preserve full run source files, environment, raw jobs and output files unchanged for review. Owner to review source and preflight, then independently run/replay; any application of proposals requires separate PI decision. B-an/B-6 OPEN; no M change, new horizon, subdivision, r4, 3c-b, adoption, or DSN change.
