# K5 geometry A preparation (2026-12-06)

[SESSION] GPTDYADOWN01; preparation only, supplement to PR #460. No new map evaluations. Source cut 261592ef04d13fa2c48a87ce37eeedb3fab2b457; accepted 55-row sample and old ledger unchanged. The owner review and separate PI A scope decision remain pending. B, exclusions, campaign, M modification and 3c-b remain outside scope.

Unchanged local helper `geometry_a.py` uploaded at cd5ed1460eb9ac52040c8a982c2733d7dadb202d on upload/dyad-k5-geometry-a-20261206, SHA-256 ff896be83e68ba73ca7bcd5fb943a3bda9832cbebf7d9fd890f5e702e797a99a, Git blob e662d07454b7757484868655ec4c0b26883b6103; remote intake read back byte-identically. The helper is deliberately separate from the inherited driver. It pins five exact #458 inputs, replaces exactly one success-output block in the old driver and adds a readout only. The original 21-field prefix must equal the corresponding accepted row exactly. On any failure or timeout, stop without completed summary. The extra fields include input and necessary centres, slope components, point value and derivative rectangles, shift rectangle, floor-sqrt Euclidean denominator and its radius. Exact Python checks use rational corner cross-products for the shift (valid for an exact nonzero slope), the floor midpoint, existing L1 centre error, Euclidean lower denominator and radius nesting. Report the bounding-box hulls of centres and necessary discs for the core and stress groups separately, with the old population hull only as a comparison scale. No rectangle intersection, deletion, or inference about the rest of the population.

Local author tests: Python compilation PASS, synthetic geometry checker 3 positive/10 negative PASS, --run without scope receipts refused before creating an output directory. No native augmented-driver build, full input preparation or A sample run was performed locally. Review source and preflight before using run mode; the receipt strings are provenance, not authentication.

Preparation only, from a clone containing the pinned source cut:
```bash
python3 -I geometry_a.py /path/to/rtg-corpus /path/to/new-a-preparation
```
This reads the pins and emits the source without compiling or executing map evaluations. After the owner review and explicit PI A authorization, the same helper can be invoked with a different new output directory and --run --pi-authorization '<actual decision>' --owner-review '<actual review reference>'. It invokes the original pinned preflight and then the augmented 55-row diagnostic. No full frontier run is implemented.
