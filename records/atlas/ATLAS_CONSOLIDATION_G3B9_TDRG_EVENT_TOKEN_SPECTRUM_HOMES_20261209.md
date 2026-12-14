# ATLAS consolidation — G3-B9.10c.4 TDR-G event/token/spectrum result homes

**Status:** SESSION / NONCANONICAL / DRAFT_UNAPPLIED. **Preparer:** GPTATLASOWN06. **Claim:** LOG 00172. **Date:** 2026-12-09.

## 1. Scope and pinned inputs

Draft #430 parent `635e4e3c838dca339d1354e0cdc64a715b656bf0`; unchanged scientific freeze `41f14723bd7dab301a1e2f541476e76eadadfa99`. TDR-G v2.13 `77b11fdb6f88ad2609968f658e89e231a43bb689` (frozen and tagged blob equal), Atlas v0.15 `76755bc1f9f29d38277dd8bcc8d0ceb48b7b96cb`. G3-A inventory `1562d515132d5d99a7d9a307f79dd338ed84bb86`, D5 `37eae49a33bd744ff5bf4fb58428d83da72eccec`, B8b.10 `60173942dcbd3017240f15d98f4e54adbbddb83c`, original audit `76d88a7ff987bd94018acecc03cef7434e7d1866`, preceding B9.10c.3 `34078bc2c2539bcddb324c54dd04b8ee1f521771`. Exact prior five-shard union 36/81. See `evidence/atlas/corpus_review_20261130/g3b9_tdrg_event_token_spectrum_homes_20261209.json` for exact source ranges, existing home lines, reference-only locators, evidence identities and checks. Eight existing exact-key node candidates; no new RID or exclusion.

## 2. Bounded typed-home dispositions

### TDRG-ALG-EVENT-INVENTORY — ALG

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L851; existing candidate D5.L2 L1299; RETAIN_SNAPSHOT_AND_EVENT_ACTION_DISTINCTION.

All six declared policies, either orientation rule: token permutations, identity, or selected-centre map x→−x with newborn x. Distinct pre-policy components and selected centres; no newborn re-enters the same tick. Multiple centres may fire under all_centers and several disjoint single-stars may fire in one tick. Structural SWAP/P3 events are not necessarily nonidentity token actions (equal tokens); ties and trapped/bound multistars inert in token state, despite different bookkeeping. Inspected v18 classify/step and three token-writing functions; owner conformance report covers pinned engines, not fresh execution here. Termination cap stops before the next tick, not inside it; last tick can exceed cap. No event-count or NUMGEN admission predicate, recurrence extension or new covariance claim.

Prior findings: A-TDRG-01, A-TDRG-03, A-TDRG-07, A-TDRG-22. UNREVIEWED / UNAPPLIED.

### TDRG-ALG-NARROW-BAND-CLASSES — ALG

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L853; existing candidate D5.L2 L1300; RETAIN_CLASSIFICATION_AND_POLICY_OUTCOME_DISTINCTION.

Under strict k<N/6, triangle exclusion implies pairwise nonadjacent neighbours; every defect degree≥3 gives a valid centre. With no valid centre, connected nontrivial components have maximum degree≤2 and are paths or cycles; C3 excluded. Preserve precedence isolated/single edge/one centre/multiple centres/path/cycle. One centre is not restricted to pure K1,3. Residual classifier labels triangle_forbidden_or_wideband and ambiguous_n... are excluded, not all policy-level ambiguity: path ties and trapped multistars can increment ambiguity counters. Frozen v18 classify_component L197–225 and step L780–821 inspected; classification is static, not evidence that every event fires or every policy is covariant.

Prior findings: A-TDRG-01, A-TDRG-05, A-TDRG-07, A-TDRG-08. UNREVIEWED / UNAPPLIED.

### TDRG-ALG-TOKEN-CENSUS-LAW — ALG

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L855; existing candidate D5.L2 L1301; RETAIN_CENSUS_SIGNED_CLASS_AND_RELATIONAL_FIREWALL.

For snapshot birth centre tokens x_a, C_next=C⊎{−x_a}; original x retained in multiset via child, not at same node. Coordinatewise count monotonicity and initial signed alphabet containment imply invariant set of signed classes, including self-inverse tokens; signed-class multiplicities can grow. Preserve exact initial A0 and symmetric closure S0, not assertion all its elements present at every tick. Item (iii) credited to ChatGPT review PR250. Distinguish signed class set (token-state quantity) from purely relational unlabelled pair-difference spectrum; TDR-6 PARTIAL and full-dynamics relational invariant undecided. AZ offer attribution, TDR-G ownership, AZ diagnostic runs separate. Historical v2 checker tests census/alphabet, not a separately counted signed-class-set predicate.

Prior findings: A-TDRG-01, A-TDRG-07, A-TDRG-09, A-TDRG-22. UNREVIEWED / UNAPPLIED.

### TDRG-ALG-BIRTH-SPECTRUM-INJECTION — ALG

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L857; existing candidate D5.L2 L1302; RETAIN_MULTI_BIRTH_MULTISET_AND_SUM.

C_next=C⊎{−x_a}. D is an unlabelled unordered-pair multiset with multiplicities, including zero spacings. Injection terms old/new |x_a+y|_c and new/new |x_a−x_b|_c add mM+binom(m,2); preserve repeated equal tokens and distinct selected centres. Applying each single-birth increment against the same pre-tick census would omit cross terms. This multiset identity is not a map of labelled newborn edges: centre's individual differences also change. Token sum shifts −Σx_a mod N; not physical momentum conservation or a gauge artifact. Monotone multiset inclusion is not fixed normalized distribution, and first-birth gcd law remains prior SESSION A-TDRG-09, not a new owner theorem.

Prior findings: A-TDRG-01, A-TDRG-07, A-TDRG-09, A-TDRG-22. UNREVIEWED / UNAPPLIED.

### TDRG-ALG-SPECCONS-N — ALG

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L859; existing candidate D5.L2 L1303; RETAIN_ANY_NODE_COUNT_BIRTH_FREE_TICK.

On any tick without a firing star event the event inventory contains only permutations/identity, so token multiset and pair-spacing multiset conserved for arbitrary node count. A classified but inert multistar does not invalidate this condition. Whole birth-free interval follows tickwise; birth injection elsewhere does not preserve the same multiset cardinality. Three-node LEM-SPECCONS remains its own scoped registered result and old sampled evidence remains distinct. No inference of full-dynamics invariance, no physical continuous bridge.

Prior findings: A-TDRG-01, A-TDRG-07, A-TDRG-09, A-TDRG-22. UNREVIEWED / UNAPPLIED.

### TDRG-ALG-BIRTH-SPECTRUM-NOT-CLOSED — ALG

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L861; existing candidate D5.L2 L1304; RETAIN_FIXED_GEOMETRY_NONCLOSURE_AND_PARTIAL_STATUS.

Retain N=24,k=1, common post-advance geometry (0,11,12,13), centre 0, C=(1,3,4,5), C'=C+1=(2,4,5,6), identical D={1,1,2,2,3,4}, increments {2,4,5,6} versus {4,6,7,8}. Explicit counterexample to D_next being a function of D alone, not to the full token-census injection identity or existence of a coarser invariant. Same phase snapshot is achieved using separate pre-advance phases; common token shift is not full-dynamics gauge. Owner fixture F2 recorded true, original script/output inspected not rerun. OFN source pin v0.12 and statement acceptance distinct from XFER-O08-01 custody. TDR-6 PARTIAL / OPEN-SPECCONS-STAR active; A-TDRG-09 signed alphabet/gcd proposal remains SESSION.

Prior findings: A-TDRG-01, A-TDRG-09, A-TDRG-22, A-TDRG-24. UNREVIEWED / UNAPPLIED.

### TDRG-ALG-PARENT-CHILD-PHASE — ALG

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L863; existing candidate D5.L2 L1305; REFER_ORDER_NOTATION_AND_PRESERVE_PERSISTENCE_CONDITION.

Conditional kinematics only: for j advances using parent −x and child x, separation N/2+2jx. For any window including j=1, all separations stay in {N/2,0} iff 4x≡0; a zero-advance window imposes no condition. The relevant order is ord(2x), equal 1 for x∈{0,N/2}, equal 2 only when 4|N and x∈{N/4,3N/4}. Frozen source and Atlas say 'for N≡2 mod4 no token has order 2'; qualify explicitly as no token with ord(2x)=2, since x=N/2 itself has ord(x)=2 for every even N≥2. Existing A-TDRG-11 owner referral, not owner edit or new result. Opposite-token persistence may fail after further events; not a bond-persistence law, TDR-26 mechanism or AZ intervention-effect proof.

Prior findings: A-TDRG-01, A-TDRG-11, A-TDRG-22. UNREVIEWED / UNAPPLIED.

### TDRG-NUM-TOKEN-LAW-CHECK — NUM

Source `dsn/RTG_DISCRETE_GENESIS_DSN.md` L865; existing candidate D5.L2 L1306; ADD_EXACT_DENOMINATORS_AND_V2_EVIDENCE_SCOPE.

Restore explicit denominators: v18 with reference TDRG-DEF-ORIENT (distinct from unchanged v18 BIND3), six policies × four (N,k) cells ×30 four-node starts, 400 ticks or pre-step cap70, 223651 total ticks =21838 birth +201813 birth-free; 33121 births, max M_post136; 765224 provenance-exact parent-child advances and j=0 at births separately. Zero recorded violations. v2 corrects v1 skipped M_post>70 injection checks and candidate-parent matching. Script wraps engine birth call, tracks successive advances using prescribed tokens and stops on change; no all-time persistence inference. 17466 single-star components in mixed sample, 4648 pure K1,3 +9045 larger pure +1944 nonpure trees +1829 nonpure cyclic =17466; nonpure3773, campaign excludes fixtures. Multistar counts separate, not canonical-scan shares or per-tick birth count. F1/F2 recorded pass; code/output/manifest read, no fresh SHA256 authentication or engine execution. AZ external check reports separate; finite panel not proof or engine-wide certificate.

Prior findings: A-TDRG-01, A-TDRG-05, A-TDRG-07, A-TDRG-08, A-TDRG-11, A-TDRG-22, A-TDRG-24. UNREVIEWED / UNAPPLIED.

## 3. Evidence and limits

- Exact frozen v2 checker, output, manifest, owner disposition and relevant v18 engine sections inspected; identities in JSON. No native run or fresh SHA256 check. The placed v2 evidence uses the reference orientation, distinct from historical BIND3 v18. v1/v2 share run plan but differ in complete injection coverage and parent provenance. No separate signed-class-set counter inferred.
- SG-10/12 and TDR-6 PARTIAL remain. Multiset inclusion, signed class set, coarser post-first-birth gcd proposal and full spectrum closure distinct. Preserve AZ credit and historical consumer pin, OFN accepted statement and separate custody, prior A-TDRG-07/08/09/11/22/24. Parent-child order wording is a proposed owner referral; source and adopted Atlas unchanged. Artifact identity stays in the later artifact batch.

## 4. Executed bounded checks

1. PASS — Six exact publication input blobs
2. PASS — Eight exact source declarations and existing exact-key Atlas node candidates
3. PASS — Exact remaining partition and inherited global counts
4. PASS — Exact source/Atlas order wording referral and census/nonclosure/evidence boundaries
5. PASS — Historical v2 output parses with exact scope denominators and recorded zero violations (not executed)
6. PASS — Printed shape counts reconcile separately from multistar count
7. PASS — Executed finite modular-order guard over all x, even 2≤N≤120; ord(x) versus ord(2x) distinguished
8. PASS — Executed static F2 multiset arithmetic; compared historical recorded fixture output, no engine replay
9. PASS — Executed abstract two-centre multiset injection guard, 14552 ordered triples at N=6,8,24; no geometric realizability assertion
10. PASS — Exact consolidation entry anchors
11. PASS — Separate preceding query in this turn verified 81 unique TDR-G identities and exact disjoint five-shard union of 36; exact residual 45, now 17 DEF +27 claim/local result covered, 37 remaining.
12. PASS — Separate preceding reads verified TDR-G tag/frozen equality, D5, B8b.10, original audit, frozen engine/checker/manifest/owner record and absent output paths at parent.

Static guards: 3660 (N,x) pairs, 0 order mismatches; 30 antipodal examples with ord(x)=2 and ord(2x)=1 for N≡2 mod4. F2 spectrum and distinct increments recomputed arithmetically, not on the engine. 14552 abstract two-centre injections, 0 multiset/cardinality disagreements. No geometric realizability or trajectory claim. Historical v2 counts parsed and reconciled, not newly generated.

## 5. Remaining work

TDR-G 44/81 staged (36+8), exact 17 definitions and 27 claim/local-result IDs; 37 remaining (21 lifecycle, 2 export, 14 artifact). Inherited global 360+8=368/725, 357 remain; original 354 finding dispositions unchanged; zero independently reviewed/applied. Next G3-B9.10d bounded lifecycle reconciliation, then exports and artifacts. G3-B OPEN_PARTIAL; G8 NOT READY. Keep G0/G2/G4/G5/G6/G7 and owner referrals open. No source/adopted Atlas/Method, pipe, governance or scientific status change.
