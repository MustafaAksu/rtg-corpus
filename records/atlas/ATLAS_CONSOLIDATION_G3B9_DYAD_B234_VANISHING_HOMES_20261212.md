# ATLAS consolidation — G3-B9.11b.10 DYAD B234 raw-vanishing homes
**Status:** SESSION / NONCANONICAL / DRAFT_UNAPPLIED
**Preparer:** GPTATLASOWN07 · 2026-12-12 · CLAIM00216 · PR #430
**Parent:** `224f0d864d6ae13b6e7e0cc82fa71c73269a9a52`
**Scientific freeze:** `41f14723bd7dab301a1e2f541476e76eadadfa99`

## 1. Scope
Three registered ALG keys disjoint from previous twenty-nine DYAD dispositions; no adopted edit.

| RID | Existing proposed home | Grade | State |
|---|---|---|---|
| DYAD-ALG-VANISH-B2 | D2.L2 L443 | ALG | UNREVIEWED / UNAPPLIED |
| DYAD-ALG-VANISH-B3 | D2.L2 L444 | ALG | UNREVIEWED / UNAPPLIED |
| DYAD-ALG-VANISH-B4 | D2.L2 L445 | ALG | UNREVIEWED / UNAPPLIED |

## 2. Treatments

### DYAD-ALG-VANISH-B2
Source L666; Atlas L443. Retain L443. At degree two no nonlinear cross path, since composing nonlinear terms of degrees a,b>=2 first gives a+b-1>=3. Direct orbit sum (not individual weight) is zero when p does not divide 3; p>=4 suffices. Source numerical regression through p=35 not replayed. New explicit axis-support derivation and exact direct composition p=3..8 reproduce the named exception and clean zeros; finite results supplement rather than replace the algebraic argument. No p=2 eigenframe claim, no subgroup/normal-form substitution.
Evidence: EV-SRC-READ; selected code inspected; new exact axis support and finite cyclotomic computation; historical certificates not rerun; no independent receiving acceptance.

### DYAD-ALG-VANISH-B3
Source L668; Atlas L444. Retain L444; replace bare v2 cert pointer with typed missing-original and available-evidence route. Complete axis expansion S03 includes quadratic-quadratic terms; source beta bound {-3,-2,0}, no secular beta=1, exceptions {2,3,4}. Exact finite check p=3 has nonzero cross contribution and zero direct contribution, p=4 has both direct resonant and nonzero cross contributions, so not a blanket direct-only rule. Predecessor symbolic Route A treats coefficient symbols as self-conjugate and checks only b=3 at p=5,6,7,8,9,11,13; Route B is 50-dps finite checks (four clean orders per b and p=b+1). Preserve owner exact beta engine proof and distinguish actual ranges. The historical beta engine and predecessor not executed or hash-authenticated here. AZ L521 cross wording must preserve p=4 direct-resonant plus cross, and p=3 direct zero plus cross. DZT individual RID pin .24 retained.
Evidence: EV-SRC-READ; selected code inspected; new exact axis support and finite cyclotomic computation; historical certificates not rerun; no independent receiving acceptance.

### DYAD-ALG-VANISH-B4
Source L670; Atlas L445. Retain L445. Full axis expansion S04 and safe lower denominators give beta support bound {-4,-3,-2,-1,0,2}, no secular mode, exceptions {2,3,4,5}. One selected cross-sum identity is not the entire proof. New finite exact composition confirms p=4 cross-only boundary and p=5 nonzero raw coefficient, with p=5 lattice gap handled separately in B9.11b.9. Do not claim p=4 resonant direct contribution or p=5 harmonic absence. Preserve B5 separate result and higher-b OPEN. Historical v2 registry custody OPEN; beta engine and predecessor distinct, finite scan not all-p enumeration. Earlier AZ L526 wording issue remains unsent; align with owner SG-16, no repeated referral. DZT individual imports .24 and structural clean range retained.
Evidence: EV-SRC-READ; selected code inspected; new exact axis support and finite cyclotomic computation; historical certificates not rerun; no independent receiving acceptance.

## 3. Axis-support derivation
Let g_n=f^n, A_ab=[g_n]_(a,b), U=g_n(0,t)=A02 t²+A03 t³+..., V=conjugate-component g_n(0,t)=B1 t+B2 t²+B3 t³+..., B1=lambda^(-n), B2=bar A20, B3=bar A30. In the recurrence A(n+1)=lambda A(n)+S(n), expand nonlinear f(U,V) by total t-degree. S02=c02 B1²; S03=c11 A02 B1+2c02 B1 B2+c03 B1³. S04=c20 A02²+c11(A03 B1+A02 B2)+c02(2B1 B3+B2²)+c12 A02 B1²+3c03 B1² B2+c04 B1⁴. On z-axis S20=c20 lambda^(2n), S30=2c20 lambda^n A20+c11 lambda^n bar A02+c30 lambda^(3n). These exhaust axis terms at the named degrees because all omitted components contribute at higher order. For each lower source mode beta !=1 with lambda^(beta-1)!=1, solution starting at zero is C lambda^(-1)(lambda^(beta n)-lambda^n)/(lambda^(beta-1)-1), so solved support lies in source union {1}; conjugation reverses beta. Set arithmetic gives support upper bounds {-2}, {-3,-2,0}, {-4,-3,-2,-1,0,2} for S02,S03,S04 and {2},{0,2,3} for S20,S30. These bounds equal the printed generic sets without needing every coefficient nonzero. All needed lower denominators nonzero at the clean p thresholds (degree 2 direct; degree 3 lower quadratic; degree 4 lower quadratic/cubic); all target geometric sums vanish. This is a sufficient cancellation argument, not an iff criterion or a proof of nonzero for arbitrary coefficients at exceptional p. The finite checks separately use the declared dyadic K_p map in Z eigenframe.

## 4. Executed exact checks
Five support-bound checks and eight finite arithmetic gates PASS, including 12 clean zeros, five named nonzero boundaries, all orbit-sum checks and explicit direct/cross boundary splits. Corrected code and outputs in JSON. No historical replay.

## 5. Preparation assertions
- PASS: Pinned inventory, last shard, source, Atlas, receivers, selected code and entry blobs
- PASS: Exact 155-key inventory, earlier ten-shard 29-key union checked before claim and residual126
- PASS: Three disjoint registered keys and unique source/home locators
- PASS: Owner full-degree and cross-path guards, printed beta sets
- PASS: Owner evidence distinction: missing v2, beta engine, predecessor and finite scan
- PASS: Read beta-engine scope/gate limits and predecessor actual Route A range
- PASS: Receiver pins and cross-path/finite-range wording issue; DZT separate actual RIDs
- PASS: Executed exact support bounds 5/5 and finite degree-four cyclotomic checks 8/8 PASS (12 clean zeros, five named nonzero boundaries, explicit geometric sums)
- PASS: Residual123 exact partition 32+15+1+75
- PASS: Unique entry anchors and no existing batch links

## 6. Limits
- Frozen source and selected code inspection, new bounded axis-support proof/check and exact finite p=3..8 degree-four composition only; no owner/Atlas edit or source repin.
- Global 434/725 inherited plus three disjoint IDs; not a fresh global recount.
- First auxiliary direct/cross split mistakenly used p%(b+1) instead of (b+1)%p; raw full-composition coefficients unaffected. Corrected by computing explicit geometric sums and checking divisibility plus zero quadratic cross and boundary splits before repository write. Only corrected outputs retained.
- Support sets are upper bounds sufficient for all-p clean-range cancellation; exceptional modes do not force nonzero arbitrary coefficients. No extension to b>=5, higher polynomial modes or arbitrary subgroup cancellation.
- Located beta code has an overstrong iff docstring and placeholder for unresolved higher polynomial modes; MAXDEG<4 does not cover all B234 despite printed status. Earlier predecessor symbolic Route A only b3 with self-conjugate symbols and subset of listed p; finite Route B only. Historical hashes and v2 original identity unverified; no script replay.
- No independent acceptance, applied edit, new RID, pipe sent, adoption, publication, merge or tag. Earlier referrals remain unsent.

## 7. Residual
DYAD32/155, residual123; inherited global 434+3=437/725, 288 remain. G3-B OPEN_PARTIAL; G8 NOT_READY. Machine-readable record: `evidence/atlas/corpus_review_20261130/g3b9_dyad_b234_vanishing_homes_20261212.json`.
