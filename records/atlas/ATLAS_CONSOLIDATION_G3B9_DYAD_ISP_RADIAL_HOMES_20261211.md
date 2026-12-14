# ATLAS consolidation — G3-B9.11b.4 DYAD ISP/radial homes
**Status:** SESSION / NONCANONICAL / DRAFT_UNAPPLIED
**Preparer:** GPTATLASOWN07 · 2026-12-11 · CLAIM00204 · PR #430
**Parent:** `cf409db88a9e13632f44c6d3253d8aa2d8665811`
**Scientific freeze:** `41f14723bd7dab301a1e2f541476e76eadadfa99`

## 1. Scope
Four registered owner ALG keys disjoint from previous fourteen DYAD dispositions; no new result or adopted edit.

| RID | Existing proposed home | Owner grade | State |
|---|---|---|---|
| DYAD-ALG-ISP-MAPS | D2.L1 L267 | ALG | UNREVIEWED / UNAPPLIED |
| DYAD-ALG-QC-CRITICAL-AMPLITUDE | D2.L1 L268 | ALG | UNREVIEWED / UNAPPLIED |
| DYAD-ALG-RAW-ANGULAR-MEAN | D2.L2 L345 | ALG | UNREVIEWED / UNAPPLIED |
| DYAD-ALG-ONE-BLOCK-BURST | D2.L2 L346 | ALG | UNREVIEWED / UNAPPLIED |

## 2. Scope-preserving treatments

### DYAD-ALG-ISP-MAPS
Source L502; Atlas L267. Retain L267. For W=rho-eta_wrap/2+i sqrt(3)eta_wrap/2, Q=|W|² and Theta=arg W on Q>0. At Q=0 there is no mathematical angle; reconstruction at zero gives origin but not a unique angle. Inverse reconstructs the wrapped representative on its valid strip, not a unique lifted eta or a global bijection from unrestricted polar coordinates. U+iV=W exp(-i pi/6) gives U=sqrt(3)rho/2 and V=eta_wrap-rho/2. At Atlas L266 distinguish lifted W_L=rho+omega eta from wrapped W_wrap=rho+omega eta_wrap; their equality holds on the local representative chart only, not for arbitrary winding. Winding invisibility pertains to sin/cos, not all lifted quantities; unnumbered source L513 separate from the registered forward/reconstruction RID. RECOG L1155 records dyad-v6.4.23 for ISP/Qc, not automatic repin; L606 older v6.4.22 counterpart note retained as historical context. NUMGEN frame equivalence limited to matching representatives, angle shift and normalization.
Evidence: EV-SRC-READ; direct coordinate reasoning; M4 historical same-script replay source-reported; EV-NOT-RERUN.

### DYAD-ALG-QC-CRITICAL-AMPLITUDE
Source L515; Atlas L268. Retain L268 with explicit SG-8 predicate rho<0, sin eta<0, rho-sin eta>=0; Q uses wrapped eta. If landing were on C0 then rho'=rho-sin eta>=ln 2. Set t=-rho>0 and y=-eta_wrap in (0,pi), so sin y>=ln 2+t. With y0=arcsin(ln 2), y>=y0 and sin y-sin y0<=y-y0 by the Lipschitz bound, hence y-t>=y0. Q=t²-ty+y²=(y-t)²+ty>=y0²=Qc, consistent with the owner's exclusion for Q<Qc. Elementary scope reasoning, not a new certified theorem or a sharpness/attainment result. No converse, guarantee for all future steps, or replacement of approximate Q_min(C0)≈2.9159. Do not treat Qc or the ISP safe-funnel sector alone as a crossing predicate or certificate. RECOG L861 records same semantics and older v6.4.10 pre-RID pin; L1155 cites v6.4.23, keep both distinct. Diagnostic twin has separate bound and map; no transfer. Source M3 evidence table states value to 4 d.p.; fresh scalar float evaluation 0.5865203941188646 agrees to four decimals, not an interval certificate or M3 replay.
Evidence: EV-SRC-READ; elementary scope reasoning plus scalar float evaluation only; M3 historical same-script replay source-reported; EV-NOT-RERUN.

### DYAD-ALG-RAW-ANGULAR-MEAN
Source L523; Atlas L345. Retain L345 with Q>0 small in primitive raw local W chart, all angles at one radius and uniform angular measure. Q-Q²+47/54 Q³+O(Q⁴) is the averaged image amplitude. Odd homogeneous total degrees vanish under theta->theta+pi; degree six angular constant mode is W³ Wbar³. From owner coefficients |mu|²=19/12 and Re c32_raw=-77/216, 19/12-77/108=47/54. Keep this identity distinct from pointwise expansion (degree-five radial term), 37/40 ray, 245/216 chart mean coefficient, 19/12 cubic-vector truncation and fitted 7/54 logarithmic correction. No assumption of uniform distribution along a trajectory, exchange of ensemble average and iteration, autonomous backbone theorem, fitted offset validation or transfer through h. RECOG R11 chart scope closed, exact orbit/fitted identification OPEN. NUMGEN SG-NG-18 uses distinct objects with only leading -Q² shared under its scope; no new use edge or repin. Historical M8 exact rational-jet check source-reported, not replayed.
Evidence: EV-SRC-READ; exact coefficient arithmetic; M8 historical same-script replay source-reported; EV-NOT-RERUN.

### DYAD-ALG-ONE-BLOCK-BURST
Source L533; Atlas L346. Retain L346. Q(T^6(t,0))=t²-t⁴-(5/24)t⁵+(37/40)t⁶+O(t⁷). Substitution into P5 at eta=0, rho=t gives -(5/24)t⁵, hence Q0^(5/2) term with stated negative sign on the positive ray only. Q0³ coefficient 37/40 distinct from raw angle mean 47/54; remainder O(Q0^(7/2)) on named ray, not all phase angles, negative ray, arbitrary blocks or exact scalar recurrence. Do not conflate radial one-block output with phase extraction, global asymptotics, normalized chart, or fitted-log coefficient. Preserve separate P5-RADIAL identity and owner M7 same-script replay (not independent proof); no replay in this batch. NUMGEN SG-NG-18 reference is typed non-conflation not transfer.
Evidence: EV-SRC-READ; ray substitution reasoning; M7 historical same-script replay source-reported; EV-NOT-RERUN.

## 3. Executed document/inventory/arithmetic assertions
- PASS: Pinned inventory, last shard, source, Atlas, receivers and entry blob identities
- PASS: 155-key inventory, exact earlier four-shard fourteen-key union (read before claim), residual141
- PASS: Four disjoint registered keys and unique source/home locators and grades
- PASS: ISP forward/inverse, winding and separate unnumbered statement boundaries
- PASS: Qc pre-crossing guard, receiver pin and historical check's stated precision
- PASS: Raw angular mean scope and receiver non-conflation guard
- PASS: Ray-burst half-power and distinct coefficient guard
- PASS: Historical M3/M4/M7/M8 same-script replays, not second methods
- PASS: Scalar floating-point Qc rounds to 0.5865 and exact integer arithmetic for 19/12-77/108=47/54
- PASS: Residual137 exact partition 46+15+1+75
- PASS: Unique entry anchors and no existing batch links

## 4. Limits
- Frozen document inspection, elementary scope reasoning and single floating-point scalar evaluation only; no source repin, new proof/RID or owner/Atlas change.
- Prior global 419/725 inherited plus four disjoint IDs; not a fresh global recount.
- No native scientific run or M3/M4/M7/M8 certificate replay, fresh SHA256 or historical original-proof authentication. Scalar Qc evaluation is not certified interval arithmetic.
- Historical receiver pins and provenance retained; no actual-use edge certified or pipe sent. Earlier AZ referral remains unsent.
- No independent acceptance, applied edit, adoption, publication, merge or tag.
- Initial payload construction stopped on an incorrect integer-expression assertion before any write; corrected 19*9-77=94=47*2, refs reverified, no duplicate write.

## 5. Residual
DYAD18/155, residual137; inherited global 419+4=423/725, 302 remain. G3-B OPEN_PARTIAL; G8 NOT_READY. Machine-readable record: `evidence/atlas/corpus_review_20261130/g3b9_dyad_isp_radial_homes_20261211.json`.
