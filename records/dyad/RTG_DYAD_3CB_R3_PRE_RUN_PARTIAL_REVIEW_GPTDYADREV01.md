# DYAD-OPEN20-AN-3CB-1 r3 — partial independent pre-run review

**Reviewer:** GPTDYADREV01 (PI-assigned scientific peer reviewer)  
**Date:** 2026-12-04  
**Status:** UNSEALED / SESSION / PARTIAL. HOLD production and replay pending correction and further review. This is not a full scientific verdict, certification, or adoption.  
**Target source:** `MustafaAksu/rtg-corpus` commit `bb0ed70e7d04d98dd6c87916a3a208593e0e474a`.  
**Governing edition:** `dyad-v6.4.24` (identity previously checked, not a fresh DSN proof audit).  
**Frozen manifest:** `evidence/dyad/open20-an/stage3c-b/MANIFEST_SHA256.txt`, blob `d4305103eff62d904ecc75bf3c62cdc987ca456b`, SHA-256 `2553ea87400a09e225597c1b287b7cabadb3ec2838575ae0576e9dcb022d280f`; previous independent byte preflight 18/18 matched, recorded at LOG SEQ 00008.  
**Authorization:** PI pre-run assignment; not production, full replay, adoption or publication. LOG SEQ 00007–00008. Current governance observed at main `8d20718a4b6ef1615f94d48bb276107144d7b57e` (CONVENTIONS blob `4cbf5c7ba64b5dd7aa623b1cdb8f6ad458298579`).

## 1. Input scope and exclusions

The owner-provided section-pinned permitted-input manifest and separate authorized sealing branch have not been received. To make bounded progress without opening mixed proof/review records, the reviewer narrowed this pass to source code and the declared gate schema at the exact frozen source cut. The reference W3 files were accessed solely for SHA-256 and the administrative `status` string; their numerical results and gates were not exposed to the reviewer. Prior owner/co-owner verdicts, review discussions, audit conclusions, selftest/replay conclusions, mixed proof records and literature-dependent proofs were not examined. Some source comments refer to previous reviews; no independent prior review record was consulted. This is not a claim of clean-room independence from the creation of the broader RTG programme. No campaign, production, replay or selftest was run. The hash experiment below is a nonproduction metadata-only calculation, not numerical certification.

Relevant source identities (paths relative to `evidence/dyad/scripts/`):

| File | Git blob | Inspected scope |
|---|---|---|
| `dyad_open20_an_stage3c_b_run.py` | `dc5239a69f1e495e9b4d8ff2c0fb9dc5a03c7be1` | Job table, manifest, rule, run and validator |
| `dyad_open20_an_stage3c_lib.py` | `0380d44e986b87a6e5f4b65084e23a65b980686d` | Status, selected enclosure routines, inverse lemma, zone checks and legs |
| `dyad_open20_an_stage3c_w3_zone2.py` | `9469182255295ffad2047e1749476ece97c5b91e` | Production/cover and output construction |
| `dyad_open20_an_stage3c_w4_zone1.py` | `77e96af29e91570236ccb3dcd4535ce0eac7d0ae` | Zone I and seam checks |
| `dyad_open20_an_stage3c_w1_check.py` | `11e8fc3bdf1e322f256e24c1013a1680e3313427` | Structural consistency checks |
| `dyad_open20_an_stage3c_w2_check.py` | `9aa0a876c8bca166640dd2571b221feda8b977e3` | Structural consistency and sampled comparisons |
| `dyad_open20_an_stage3c_w2b_check.py` | `d733456c60a106dd9aa6d804950cad9a5962834d` | Jet, remainder and inverse diagnostics |
| `dyad_open20_an_stage3c_w5_arc.py` | `5373f073c3e1f7a272d2303de5032ce328b21dc7` | Main gate implementation |
| `dyad_open20_an_stage3c_w6_legs.py` | `0daea735ee2e4dfd1e709554d11e5cf76dcce2f7` | Main gate implementation |
| `dyad_open20_an_stage3c_w7_branch.py` | `c7b6f061d7a3ba921fe3d6aca7420ba302430cbe` | Main gate implementation |

Gate schema: `evidence/dyad/open20-an/stage3c-b/GATE_SCHEMA.json`, blob `c30b70fbc785ade496b9682f234c83edc524db3f`. Not all manifested sources or library routines have received a complete scientific audit.

## 2. B1 — BLOCKING: production/replay W3→W4 seam identity conflict

[ALG, independently checked] `stage3c_b_run.py` lines 110–116 run W3 F and G, then W4 with `--w3dir {OUT}`; lines 373–381 and 497 set `DYAD_OPEN20_3CB=1` in production and replay. `stage3c_w3_zone2.py:148` writes its status via `L.run_status`. `stage3c_lib.py:33–42` changes the development status string to a different production string. `stage3c_w4_zone1.py:42, 74–87` requires the entire incoming W3 file to hash to the literal development-reference SHA-256, with other gate checks. The positive W4 schema requires `SEAM_zones_cover_the_sector` true.

Independent hash check (SHA-256 implementation tested against empty-string and `abc` known answers). At the pinned commit, only the exact status field of each reference JSON was replaced. No numerical field or gate was interpreted or changed.

| Side | Development reference blob | Original SHA-256 = W4 literal | SHA-256 after production status substitution only |
|---|---|---|---|
| F | `c7a686a2d332b26d3fef934f463b47e48ce34ec6` | `bbfac730ec743056b6e2d36c1f60bdd7e2cd3e7d36440bb891eff7cddda029f3` | `a96092b6f27b6343cb6f573defd657f5622c2c4e18a7753783b202539bd87b9a` |
| G | `92b054a04c6fe2971425a3f318938d10a81e45fa` | `e8874133be8500f902d71c72b2fdcbe83fc2296da0030b8e1376624fd5f4cba0` | `096bcda67a01498666c48f22afa9d3e046120f414c5368fb6c28f5bb8c62df85` |

Reference paths: `evidence/dyad/open20-an/stage3c-a/w3_zone2_F.json` and `w3_zone2_G.json`. Original string: `stage 3c-a development run; not a certificate`. Replacement: `stage 3c-b run; one output of the run; the verdict is the ledger of the run with its replay, not this file`. F bytes 1482→1543; G 1461→1522.

[ALG] Under the intended deterministic reproduction of the other output bytes, the seam fails, even when every numerical predicate is correct. The full-file development hash is not an appropriate production dependency identity. The experiment is not a prediction of the exact full production output under all possible environments; it isolates a concrete incompatible required metadata change.

**Required correction:** bind W4 to the actual verified W3 artifacts of the same mode/run and frozen parameters, either via a separately authenticated dependency digest (with independent driver validation) or a documented mode-aware canonical payload identity plus explicit mode and gate checks. Preserve side, domain/coverage, all gate outcomes, control status, and exact artifact provenance. Do not remove the seam test or merely ignore the mismatched hash. Add a nonproduction regression for both modes and a negative control for substituted, wrong-side or stale W3 payload. Freeze a new reviewed package; do not overwrite r3.

## 3. B2 — BLOCKING proof obligation: unsafe direction of sector-threshold interval endpoint

[ALG, independently checked] `stage3c_lib.py:837–839` in `_piece_check` computes

```
s_lo = arb(TB.cw.upper()).max(arb(second.lower()))
R_hi = arb((TB.eps * arb(xa.upper()) * f_lo**(-q3) * s_lo**(-q3)).upper())
```

The same `s_lo` is used at line 880 in the inverse ratio upper bound, and lines 1190–1194 in `R_upper`, which supplies a-priori fibre bounds for the legs (`_apriori`, `leg_F`, `leg_G`). `Tube.__init__` defines `cw` by a ball computation (`Re(rot*tau*) - 0.15`); `functionals` computes `second`. The stated domain condition is second(x) > c_j, where c_j is the exact threshold enclosed by `TB.cw`. If C=[c_-,c_+] encloses c_j and S=[s_-,s_+] encloses second(x), then on that domain

    second(x) >= max(s_-, c_-).

It does not in general follow that second(x) >= max(s_-, c_+). An exact rational countermodel is c_j=2, C=[1.99,2.01], second(x)=2.005. The wedge inequality holds, yet 2.005 < 2.01. For q3=3, using 2.01 as a lower bound gives 2.01^(-3) < 2.005^(-3). Consequently a claimed upper bound for R or the inverse ratio may underestimate it; ball arithmetic around the wrong endpoint does not fix that implication.

**Required correction or discharge:** use `TB.cw.lower()` (with a verified positive lower bound) in both routines, or prove that every relevant point/piece satisfies second >= c_+ or that the extra conservatism elsewhere covers the discrepancy. Recheck all dependent zone and leg inequalities with the repaired bound. Add a rational interval boundary negative control. This is a general implication defect in the implemented bound; no claim is made that the actual numerical certificate would fail after repair, that the actual enclosure is violated at a specific computed point, or that the intended theorem is false. No actual margins were evaluated.

## 4. Scoped conditional mathematics: local inverse lemma

[THM, conditional] The local Rouché argument in `stage3c_lib.py:680–709` is valid provided the lifted map is holomorphic on neighbourhoods of the relevant closed discs/polydisc, the stated uniform bounds are rigorous, and the two strict inequalities hold. For fixed x and target d', the fibre inequality `inf|mu0| rho > Rp + sup|E| + sup|nu|` makes `mu0(x)d` dominate the other terms on |d|=rho, so there is exactly one interior zero counted with multiplicity. It is simple, giving a holomorphic local fibre solution delta(x); uniqueness patches these solutions. For fixed target x', `r(1-L) > |b0(c)-xcp| + rp + sup|beta|` bounds the difference of the remaining scalar equation from x-c on |x-c|=r, giving exactly one interior root counted with multiplicity. Thus a local inverse is certified *if* these hypotheses are established. Identification with the intended global branch, holomorphic-domain coverage, and actual numerical discharge remain separate and unverified by this partial check.

## 5. Acceptance protocol and remaining scope

[ENG] The driver acceptance logic checks one record per scheduled job, exact exit codes, exact named Boolean gates and expected false-gate sets, conjunction consistency, and selftest byte identity. This is a static finding, not an execution of rule-test. A status-consistency check is performed in `validate_dir` via `mode_problems` (lines 576, 584–622), but is not part of the immediate `run()` verdict (lines 497–509); a follow-up validation is required for mode consistency. The manifest checks local content against the local manifest, not an independently supplied expected frozen manifest digest. Both points should be strengthened before treating the driver exit as an authoritative pre-run/run gate. The schema is a declared contract derived from reference outputs, not independent mathematical evidence.

[OPEN] No proof of the complete implication, seed, divergence step, literature applicability, entire-series structural zeros, global inverse-branch identification, or full whole-domain coverage is issued here. The finite mpmath samples and finite-difference/DFT comparisons in W2/W2b and other SND checks are diagnostics; they cannot supply a missing uniform proof. Obtain the permitted-input manifest and audit the relevant proof sections and numerical enclosures before any full scoped verdict.

**Disposition:** HOLD production and replay on frozen r3. B1 is a concrete implementation incompatibility; B2 is a load-bearing mathematical enclosure obligation. A new reviewable immutable candidate should address both. This record remains unsealed pending authorization of a separate reviewer branch; it must not be represented as a committed review, adoption, or theorem refutation. No repository science files modified.
