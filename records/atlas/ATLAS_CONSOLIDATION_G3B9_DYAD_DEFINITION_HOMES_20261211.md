# ATLAS consolidation — G3-B9.11a.1 DYAD definition homes
**Status:** SESSION / NONCANONICAL / DRAFT_UNAPPLIED
**Preparer:** GPTATLASOWN07 · 2026-12-11 · CLAIM00192 · PR #430
**Parent:** `57d27f19a124c0a676d1c3c9c92187ffd2037278`
**Scientific freeze:** `41f14723bd7dab301a1e2f541476e76eadadfa99`

## 1. Scope and source identity
Frozen DYAD v6.4.24 and Atlas v0.15 Git blobs match the corresponding tag reads. DYAD release record records PI adoption on 11 November 2026 and the final SHA-256; no fresh SHA-256 was run. Prior registered inventory 155 unique IDs, partition 2 definitions + 62 claim/local + 1 export + 15 lifecycle + 75 artifact. This batch is exactly both definitions; all other keys reserved.

| RID | Proposed existing home | Grade | State |
|---|---|---|---|
| DYAD-DEF-PRIMITIVE-MAP | D2.L1 L260 | DEF | UNREVIEWED / UNAPPLIED |
| DYAD-DEF-CRITICAL-CURVE | D2.L1 L263 | DEF | UNREVIEWED / UNAPPLIED |

## 2. Scope-preserving treatments

### DYAD-DEF-PRIMITIVE-MAP
Source dsn/RTG_DYADIC_OSCILLATOR_DSN.md L438; Atlas atlas/RTG_STATE_ATLAS.md L260. Retain the unique owner definition at L260, explicitly carry the §1 scope added in v6.4.24: Programme reference map; generator selection OPEN-P0/RTG-OPEN-GENERATOR-SELECTION remains OPEN. Retain DYAD custody and GEN-DEF-PRIMITIVE-MAP as an import/alias (not retired), not a new independent result. Preserve lifted eta and wrapped representative (-pi,pi]; fixed-point list, linear eigenvalues and approximate escape law are separate adjacent results. Wrapped nonzero-winding fixed points are not fixed on the lift. Local germ statements retain P1 and §6.15. Preserve NUMGEN v6.4.18 RID-unavailable, OFN and RECOG v6.4.22 historical references; actual use and repinning outside this batch.

### DYAD-DEF-CRITICAL-CURVE
Source dsn/RTG_DYADIC_OSCILLATOR_DSN.md L451; Atlas atlas/RTG_STATE_ATLAS.md L263. Retain exact rank-one definition at L263, determinant-zero equivalence and kernel direction. The first row contains 1, so determinant zero implies rank one; multiplying DT by (cos eta,1)^T gives (0,det DT)^T. For rho<ln 2 the zero equation has no solution, since e^rho>0 and |cos eta|<=1; equality rho=ln 2 permits cos eta=-1. Separate source's approximate Q_min≈2.9159 and adjacent saddle/escape statements from exact DEF. No certified global minimum, global hitting or escape bound. Preserve owner non-invertibility wording without asserting global injectivity on any complement or proving receiving Whitney-fold theorem. Q_c pre-crossing guard belongs to separate reserved DYAD-ALG-QC-CRITICAL-AMPLITUDE. Preserve RECOG reference and historical pin; G4/G5 open.

## 3. Evidence and limits
- Frozen inventory only; no source repin or owner/Atlas change.
- Prior global 405/725 and original 354 findings inherited from NOTE00190, not globally recomputed. Only current DYAD inventory and two disjoint dispositions checked.
- No certificate execution, numerical minimization, owner M2 replay or native scientific run. Exact elementary identity checked by algebraic reasoning only.
- Historical pin/alias references are navigation; actual-use graph, evidence authentication, applied edits and independent acceptance remain open.
- No coverage PASS, new RID, adoption, merge, tag or publication.

## 4. Executed document/inventory assertions
- PASS: Exact pinned inventory/source/Atlas blob IDs match earlier reads
- PASS: 155 unique IDs; exact partition 2+62+1+15+75
- PASS: Both exact registered declaration locators
- PASS: Two unique existing candidate heads L260/L263
- PASS: Reference-map scope, alias custody, winding and germ boundaries
- PASS: Exact kernel identity and approximate minimum located
- PASS: Exact residual 153 unique DYAD keys
- PASS: Three unique entry update anchors

## 5. Residual
DYAD 2/155 draft dispositions; 153 remain. Global inherited 405 + 2 = 407/725, 318 remain; zero independent acceptance or applied edits. G3-B OPEN_PARTIAL; G8 NOT_READY. Next bounded claim/local-result batch only after fresh claim check. Machine-readable record: `evidence/atlas/corpus_review_20261130/g3b9_dyad_definition_homes_20261211.json`.
