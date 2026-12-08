# Atlas consolidation — G3-B8b.16 METH/PROG/Atlas Method residual routing

**[SESSION] / NONCANONICAL / DRAFT — UNAPPLIED.** 8 December 2026; GPTATLASOWN04; LOG CLAIM00106. Parent `a91aa7e5e7e70879e6a3f3dab1ba9736a31ee05f`; scientific freeze `41f14723bd7dab301a1e2f541476e76eadadfa99`.

## 1. Scope and authority

Frozen Methodology v1.4 `8a8866fee9304788ef548d09cf500092bd680efa`, Programme v1.5 `08bf37c38ef162f4e5b57d2654bf6b47d11d61ec`, Atlas Method v0.3 `3de0961c09de0f4689e6fff826c1255b3401ced9`, Atlas v0.15 `76755bc1f9f29d38277dd8bcc8d0ceb48b7b96cb`; first three separately checked tag blobs match. B2 `bc4bbbcbcdd6debcc843e9efedce7793c0b3accd`. Methodology and Programme release-record headers inspected at freeze, blobs `1152d9d3c272969fea9480ab669acaba25d95fd3` and `665d02958126050c35af7f241cba29451538460a`; no fresh SHA-256. Atlas Method is the accepted noncanonical build discipline, not a scientific input or a twentieth Programme home. Preserve B2's five coordination OPENs, four guards, 38 IF rows, 19 Programme homes/18 Atlas input rows, and dated source movements. No recount. Existing A-METH-01–12/A-PROG-01–16 and Method clarification proposals remain unapplied; Programme's separate lane not acted on. The frozen Atlas point-of-use locators were inspected before the interrupted write, not reparsed in this recovery step.

## 2. Normative and reference routes

### METH namespace (14)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 381 | `DYAD` | NAMESPACE_METADATA | L0 line 41 |
| 382 | `TRIAD` | NAMESPACE_METADATA | L0 line 41 |
| 383 | `GEN` | NAMESPACE_METADATA | L0 line 41 |
| 384 | `TDRG` | NAMESPACE_METADATA | L0 line 41 |
| 385 | `RECOG` | NAMESPACE_METADATA | L0 line 41 |
| 386 | `DZT` | NAMESPACE_METADATA | L0 line 41 |
| 387 | `AZ` | NAMESPACE_METADATA | L0 line 41 |
| 388 | `UVM` | NAMESPACE_METADATA | L0 line 41 |
| 389 | `NUMGEN` | NAMESPACE_METADATA | L0 line 41 |
| 390 | `RTG` | NAMESPACE_METADATA | L0 line 41 |
| 391 | `RTG-OFN` | NAMESPACE_METADATA | L0 line 41 |
| 392 | `PL` | NAMESPACE_METADATA | L0 line 41 |
| 393 | `L0L1`, `L2` | NAMESPACE_METADATA | L0 line 41 |
| 394 | `RRF` | NAMESPACE_METADATA | L0 line 41 |

### METH category (8)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 400 | `THM`, `ALG` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |
| 401 | `DEF` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |
| 402 | `NUM`, `OBS` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |
| 403 | `HYP`, `CAND` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |
| 404 | `RESULT` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |
| 405 | `OPEN` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |
| 406 | `ART`, `ENG` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |
| 407 | `FAIL` | IDENTITY_TYPE_NOT_GRADE | L0 lines 28/41 |

### METH grade (16)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 571 | `[DEF]` | NORMATIVE_GRADE | L0.M line 35 |
| 572 | `[THM]` | NORMATIVE_GRADE | L0.M line 35 |
| 573 | `[THM-ALG via IA]` | NORMATIVE_GRADE | L0.M line 35 |
| 574 | `[ALG]` | NORMATIVE_GRADE | L0.M line 35 |
| 575 | `[ALG via IA]` | NORMATIVE_GRADE | L0.M line 35 |
| 576 | `[ALG candidate]` | NORMATIVE_GRADE | L0.M line 35 |
| 577 | `[ALG structure]` | NORMATIVE_GRADE | L0.M line 35 |
| 578 | `[ENG]` | NORMATIVE_GRADE | L0.M line 35 |
| 579 | `[NUM]` | NORMATIVE_GRADE | L0.M line 35 |
| 580 | `[NUM strong]` | NORMATIVE_GRADE | L0.M line 35 |
| 581 | `[OBS]` | NORMATIVE_GRADE | L0.M line 35 |
| 582 | `[HEUR]` | NORMATIVE_GRADE | L0.M line 35 |
| 583 | `[HEUR strong]` | NORMATIVE_GRADE | L0.M line 35 |
| 584 | `[HYP]` | NORMATIVE_GRADE | L0.M line 35 |
| 585 | `[OPEN]` | NORMATIVE_GRADE | L0.M line 35 |
| 586 | `[FAIL]` | NORMATIVE_GRADE | L0.M line 35 |

### METH workflow (5)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 600 | `[RESULT]` | WORKFLOW_NOT_TRUTH_GRADE | L0.M line 36 |
| 601 | `[COR]` | WORKFLOW_NOT_TRUTH_GRADE | L0.M line 36 |
| 602 | `[RETRACTED]` | WORKFLOW_NOT_TRUTH_GRADE | L0.M line 36 |
| 603 | `[SUPERSEDED]` | WORKFLOW_NOT_TRUTH_GRADE | L0.M line 36 |
| 604 | `[ARCHIVE-READY]` | WORKFLOW_NOT_TRUTH_GRADE | L0.M line 36 |

### METH alias (5)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 615 | `[ALG conditional]` | CANONICAL_EXPANSION | L0.M lines 35–37 |
| 616 | `[ALG diagnostic]` | CANONICAL_EXPANSION | L0.M lines 35–37 |
| 617 | `[NUM diagnostic]` | CANONICAL_EXPANSION | L0.M lines 35–37 |
| 618 | `[MATH]` | CANONICAL_EXPANSION | L0.M lines 35–37 |
| 619 | `[INTERP]` | CANONICAL_EXPANSION | L0.M lines 35–37 |

### METH promotion (12)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 638 | `[OBS]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 639 | `[NUM]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 640 | `[NUM strong]` or `[HEUR strong]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 641 | `[ALG candidate]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 642 | `[ALG structure]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 643 | `[ALG]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 644 | `[ALG via IA]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 645 | Convention-fixed result | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 646 | Finite-horizon exact result | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 647 | `[HEUR]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 648 | `[HYP]` | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |
| 649 | Any scientific claim | CONDITIONAL_PROMOTION_RULE | L0.M line 38 |

### METH demotion (6)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 657 | Complete exact result | SCOPED_REASSESSMENT | L0.M line 38 |
| 658 | Universal result | SCOPED_REASSESSMENT | L0.M line 38 |
| 659 | `[NUM strong]` | SCOPED_REASSESSMENT | L0.M line 38 |
| 660 | Interpretive conclusion | SCOPED_REASSESSMENT | L0.M line 38 |
| 661 | Any reported result | SCOPED_REASSESSMENT | L0.M line 38 |
| 662 | Rejected proposition | SCOPED_REASSESSMENT | L0.M line 38 |

### METH anti-pattern (26)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 730 | Scientific assertion without a claim tag | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 731 | Using a theorem tag to imply physical selection | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 732 | Treating convention-fixed proof as necessarily incomplete | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 733 | Calling a chosen canonical gauge “gauge-independent” | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 734 | Promoting high precision, guessed relations, or a finite sweep to exact general proof | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 735 | Using an observable fit as a primitive-map identity | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 736 | Reusing a number in two differently normalized models | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 737 | Loading a long changelog before current state | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 738 | Keeping closed proofs in the active OPEN registry | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 739 | A bare `[RESULT]` or a slash-combined truth label | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 740 | Local alias overriding a canonical tag | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 741 | Choosing the newest-looking source to resolve a contradiction | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 742 | Cross-branch physical import without a named bridge | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 743 | Assigning a module RID to an unnamed theorem | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 744 | Silently renaming IDs after promotion or moving sections | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 745 | Treating `PASS`, a hash, or a manifest as mathematical sufficiency | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 746 | Saying an unavailable certificate failed | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 747 | Copying a reviewer deduction into an owner as already approved | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 748 | Treating file split/merger as scientific reconciliation | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 749 | Claiming the entire corpus was synchronized after editing one file | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 750 | Keeping superseded text in live sections as “history” | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 751 | Revision chains in header fields | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 752 | Draft-round records in Appendix A | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 753 | The same status restated in several sections | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 754 | Versioned copies of files in the repository (`*_v1_2.md`, `*_DRAFT_r2.md`) | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |
| 755 | Treating a compaction checker PASS as proof that meaning is preserved | NORMATIVE_REVIEW_CHECK | Methodology reference; no L2 node |

### METH evidence fields (10)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 769 | Identity | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 770 | Custody | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 771 | Target | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 772 | Inputs | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 773 | Arithmetic | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 774 | Execution | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 775 | Acceptance | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 776 | Outputs | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 777 | Independence | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |
| 778 | Limitations | EVIDENCE_CONTRACT_FIELD | L0.M line 39; typed evidence pointer |

### METH evidence states (9)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 790 | `EV-SRC-READ` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 791 | `EV-SRC-REPORTED` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 792 | `EV-BYTES` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 793 | `EV-HASH` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 794 | `EV-CODE` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 795 | `EV-RUN` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 796 | `EV-NOT-RERUN` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 797 | `EV-INDEP` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |
| 798 | `EV-COVER` | EVIDENCE_STATE_NOT_GRADE | L0.M line 39 |

### METH historical corrections (16)

| Source L | Key | Label | Role | Boundary |
| --- | --- | --- | --- | --- |
| 949 | M13-C01 | Single-file scope | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 951 | M13-C02 | Universal fixed architecture | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 953 | M13-C03 | Convention-independent theorem requirement | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 955 | M13-C04 | Unqualified weakest-premise rule | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 957 | M13-C05 | Numerical reproducibility conflict | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 959 | M13-C06 | Exactness at declared precision | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 961 | M13-C07 | Anchor and heading grammar | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 963 | M13-C08 | Consumer fields and closure | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 965 | M13-C09 | Irreversible rejection interpretation | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 967 | M13-C10 | Competing qualifier tables and alias mixtures | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 969 | M13-C11 | Automatic freshness and context sufficiency | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 971 | M13-C12 | Archival finality and historical compression | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 973 | M14-C01 | Location of provenance | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 975 | M14-C02 | Appendix A content | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 977 | M14-C03 | Orientation-core line budget | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |
| 979 | M14-C04 | Versioned outputs | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Preserve operative successor rule; history reference, not science RID |

### METH residual clauses (24)

| Source L | Label | Route | Boundary |
| --- | --- | --- | --- |
| 63 | Independent status axes | L0.M | Grade, class, evidence, selection and adoption separate. |
| 208 | Live-file rule | L0.M / G6 | Remove pure chronology only; retain operative facts and identity. |
| 287 | Imported claims | L0 line 41 | Exact claim and version; temporary locator exception, no module RID substitution. |
| 312 | RESULT pairing | L0.M line 36 | Exactly one source status; complete conditional proof keeps grade; assumption not asserted. |
| 351 | Corrections/retractions | L0.M/L4/L5 | Withdrawal is not necessarily refutation; preserve successor and history. |
| 425 | Three kinds of use | L0 line 41 / G4 | Reference, load-bearing import, locally proved consequence distinct. |
| 431 | Owner identity | L0 line 41 | Only designated owner registers/reassigns. |
| 433 | Same vs successor RID | L0 line 41 | Editorial/same proposition repair distinct from changed proposition. |
| 443 | Optional internal / required external RID | METH.M2 / A-METH-04 | Internal minor claims optional; export, externally used DEF, OPEN and certificate mandatory subject to §3.3. |
| 454 | OPEN template | L3 schema | STUDY-OPEN-TARGET is placeholder, not actual module. |
| 481 | Module/result distinction | L3/L2 | Module closure never impersonates imported result identity. |
| 485 | Closure outcomes | L3 | Scope/grade/outcome independent of physical selection. |
| 493 | Missing identity vs closure | L3/L5 | Do not reopen proved result solely for missing ID; archive inventory not revalidation. |
| 497 | Partial/active/blocked | L3 | Scheduling and scientific status distinct; no quiet narrowing. |
| 503 | Alternative route dependencies | L3/G4 | Prerequisites scoped to each route; circular summaries not proofs. |
| 551 | Missing evidence | L0.M | Not supplied, lost, never existed, failed validation distinct. |
| 555 | Rejected statements | L4 | Retain scoped negative and explicit correction of mistaken rejection. |
| 800 | Execution semantics | G5 | Exit code only implemented tests; nonzero may be valid falsifier. |
| 802 | Exact/finite/IA | L0.M/G5 | All-parameter result requires general proof or justified exhaustive reduction. |
| 808 | Recovered evidence | G5 | Pending inspection; reconstruction not original replay. |
| 814 | Validation boundary | G0/G3/G6 | Syntax/parser not mathematical sufficiency. |
| 854 | Release checks | G7 | Release integrity distinct from proof/adoption. |
| 866 | Compaction | G6 | Move-only changes distinct from scientific changes. |
| 912 | Knowledge synchronization | G7 | Governing tag and release record, not mirror authority. |

### Programme provisional heads (10)

| Atlas L | Key | Source L | Role | Boundary |
| --- | --- | --- | --- | --- |
| 184 | *PROG:IF-register | 424–461 | NAVIGATION_ONLY | No actual-use edge from mere appearance; IF09/19 requests, IF17 retired transfer proposal, IF25 blocked, IF30 scope split in G4. |
| 185 | *PROG:firewall | 104–109,367–417,476–487 | OPERATIVE_CONSTRAINT | No indirect physical transfer via shared home or reference. |
| 186 | *PROG:custody | 297–310,465 | CUSTODY_NAVIGATION | GEN/UVM roles, no physical deficit or source selection. |
| 187 | *PROG:TDRG-launch-gate | 311–321,544 | COORDINATION_GATE | A→B→C before TDR-T/T0; D/F mechanism scope and separate export. |
| 188 | *PROG:provenance | 74–79,615 | UNRESOLVED_HISTORICAL_ATTRIBUTION | Current T/Q/zero-origin handoff neither established nor refuted. |
| 189 | *PROG:replacements | 611–635 | OPERATIVE_CONSTRAINTS_AND_HISTORY | Split current normative boundaries from historical correction lineage. |
| 190 | *PROG:maintenance-sequence | 532–554 | DATED_COORDINATION_REFERENCE | PREL outstanding at freeze; not a proof dependency. |
| 191 | *PROG:proposed | 337–349 | PROPOSALS_NOT_HOMES | No active study, authority, maturity or alias inferred. |
| 192 | *PROG:restructuring | 350–363 | PROPOSALS_AND_EXECUTED_HISTORY | AZ reduction executed; remaining proposals not enacted. |
| 230 | *PROG:high-risk-readings | 488–500 | OPERATIVE_NONCLAIMS | Preserve nine separate non-enlargement rules. |

### Programme metadata heads (4)

| Atlas L | Key | Source L | Role | Boundary |
| --- | --- | --- | --- | --- |
| 84 | PROG-BRANCHES | 87–115 | BRANCH_METADATA | Separate model and physical transfer |
| 85 | PROG-TIERS | 249–275 | NAVIGATION_METADATA | Placement not authority |
| 86 | PROG-MATURITY | 117–149 | MODEL_SCOPE_METADATA | No grade propagation |
| 87 | PROG-INTERFACE-TYPES | 367–461 | INTERFACE_TYPE_METADATA | Actual consumer pin needed in G4 |

### Programme proposed documents (6)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 343 | `RTG_DISCRETE_BIRTH_DSN` / TDR-T | PROPOSAL_OR_HISTORICAL_REMIT | Atlas L191 |
| 344 | `RTG_DISCRETE_CONTINUOUS_BRIDGE` | PROPOSAL_OR_HISTORICAL_REMIT | Atlas L191 |
| 345 | `RTG_GENERATOR_SELECTION` | PROPOSAL_OR_HISTORICAL_REMIT | Atlas L191 |
| 346 | `RTG_REGGE_BRIDGE` | PROPOSAL_OR_HISTORICAL_REMIT | Atlas L191 |
| 347 | `RTG_PRIMITIVE_ONTOLOGY` | PROPOSAL_OR_HISTORICAL_REMIT | Atlas L191 |
| 348 | `RTG_PROVENANCE_L0_L1_L2` | PROPOSAL_OR_HISTORICAL_REMIT | Atlas L191 |

### Programme high risk (9)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 492 | A source is in the inventory | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 493 | A source reports a closure | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 494 | A local bridge exists | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 495 | Number Genesis realizes labels/structures | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 496 | A diagnostic null explains a pattern | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 497 | A seed or representation ratio is known | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 498 | A historical result is preserved | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 499 | A source-RID assignment is open | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |
| 500 | A split is recommended | OPERATIVE_NON_ENLARGEMENT | Atlas L230/L4 |

### Programme symbol table (12)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 508 | κ (class-C coupling) | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 509 | κ (birth coefficient), child ratio $i\kappa Q_s$ | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 510 | CN-05 (planar metric convention) | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 511 | κ_recoil | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 512 | κ_f | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 513 | κ_phys | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 514 | κ_RTG = 𝒢_e/J_e | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 515 | κ_bb, κ_fit | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 516 | κ (shear family $g_\kappa$), κ (cusp order 2), κ (fold scalar) | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 517 | κ₃ | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 518 | κ = 2πc, κ_grav, κ_top, κ′, κ_B | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |
| 519 | κ (3-field basis ρ·σ·κ) | OWNER_QUALIFIED_NAVIGATION | Applicable domain symbol guards; no identity from typography |

### Programme maintenance (13)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 540 | OFN | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 541 | Legacy | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 542 | Pre-Legacy | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 543 | Dyadic | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 544 | TDR-G | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 545 | Number Genesis | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 546 | DZT | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 547 | Genesis | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 548 | Triadic | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 549 | OPEN M | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 550 | RECOG | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 551 | AZ | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |
| 552 | Methodology | DATED_ADMINISTRATIVE_STATE | Atlas L190/G7; science separate |

### Programme restructuring (5)

| Source L | Subject | Role | Boundary |
| --- | --- | --- | --- |
| 352 | Genesis | PROPOSAL_OR_RETAIN_SEPARATE_HOME | Atlas L192; no scientific ownership transfer |
| 354 | Number Genesis | PROPOSAL_OR_RETAIN_SEPARATE_HOME | Atlas L192; no scientific ownership transfer |
| 356 | AZ | EXECUTED_SCOPE_REDUCTION_NO_MERGER | Atlas L192; no scientific ownership transfer |
| 358 | Triadic | PROPOSAL_OR_RETAIN_SEPARATE_HOME | Atlas L192; no scientific ownership transfer |
| 360 | Historical/governance homes | PROPOSAL_OR_RETAIN_SEPARATE_HOME | Atlas L192; no scientific ownership transfer |

### Programme historical corrections (12)

| Source L | Key | Label | Role | Boundary |
| --- | --- | --- | --- | --- |
| 613 | PROG12-C01 | Authority and default tag | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 615 | PROG12-C02 | Historical handoff | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 617 | PROG12-C03 | Branch comparison | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 619 | PROG12-C04 | Maturity scope | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 621 | PROG12-C05 | P0 outcomes and dependency | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 623 | PROG12-C06 | P1 test specificity | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 625 | PROG12-C07 | P2 reduction and ontology | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 627 | PROG12-C08 | P3 custody and coupling | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 629 | PROG12-C09 | Inventory and planned entries | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 631 | PROG12-C10 | Discrete launch | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 633 | PROG12-C11 | Dependency graph and tier firewall | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |
| 635 | PROG12-C12 | Naming and current-state maintenance | ADMINISTRATIVE_REPLACEMENT_REFERENCE | Atlas L189; keep operative successor constraint; not owner correction |

### Programme residual clauses (7)

| Source L | Label | Route | Boundary |
| --- | --- | --- | --- |
| 465 | Normative import/source reports | G4 | METH section identities; GEN/UVM custody and TDRG gate reports; no theorem coefficient import |
| 467 | Receiving record | G4/G7 | CN-05 no action; source-reported receiving items; not actual adoption |
| 504 | Symbol table authority | L4 | Owner definition and actual context govern |
| 554 | PREL maintenance and separate queues | G7 | Frozen maintenance item, not mathematical dependency or new Programme action |
| 558 | Administrative evidence | G5/G7 | No physics certificate; checker not completeness |
| 560 | Historical missing v1.2 records | G5 | Source-reported missing, no reconstruction |
| 611 | Replacement authority | G6 | Programme replacements not technical owner corrections |

### Atlas Method rules (12)

| Source L | Rule | Role | Boundary |
| --- | --- | --- | --- |
| 37 | 1 | CURRENT_STATE_HISTORY_EXCLUSION | Operative method rule; no scientific node |
| 45 | 2 | EVIDENCE_LIMITS | Operative method rule; no scientific node |
| 46 | 3 | SCOPED_NEGATIVES | Operative method rule; no scientific node |
| 47 | 4 | ONE_TYPED_HOME | Operative method rule; no scientific node |
| 48 | 5 | TOPIC_NOT_STREAM_PARTITION | Operative method rule; no scientific node |
| 49 | 6 | NO_SIZE_BASED_DELETION | Operative method rule; no scientific node |
| 50 | 7 | PROOF_DETAIL_NOT_STATEMENT | Operative method rule; no scientific node |
| 51 | 8 | D_WRONG_WITH_REASON | Operative method rule; no scientific node |
| 52 | 9 | DERIVED_LINK_UNVERIFIED | Operative method rule; no scientific node |
| 53 | 10 | CONSUMER_ACTUAL_PIN | Operative method rule; no scientific node |
| 54 | 11 | DISTINCT_IDENTITY_TYPES | Operative method rule; no scientific node |
| 60 | 12 | LANGUAGE_WARNING_ONLY | Operative method rule; no scientific node |

### Atlas Method output layers (6)

| Source L | Layer | Source text | Role |
| --- | --- | --- | --- |
| 65 | L0 | L0 KEY        grades, qualifiers, record syntax, edge operators, global scope rules | METHOD_OUTPUT_SCHEMA |
| 66 | L1 | L1 OBJECTS    every mathematical object defined once; aliases (≡); symbol collisions (⊥) | METHOD_OUTPUT_SCHEMA |
| 67 | L2 | L2 CLAIMS     one record per claim, grouped by topic (not by stream) | METHOD_OUTPUT_SCHEMA |
| 68 | L3 | L3 FRONTIER   OPEN items in dependency order: what each blocks and is blocked by | METHOD_OUTPUT_SCHEMA |
| 69 | L4 | L4 CONSTRAINTS scope guards and firewalls as rules; exportability; required bridges | METHOD_OUTPUT_SCHEMA |
| 70 | L5 | L5 DIAGNOSTICS current inconsistencies, gaps, collisions, pin mismatches, unnoticed links | METHOD_OUTPUT_SCHEMA |

### Atlas Method diagnostic classes (10)

| Source L | Label | Role | Route |
| --- | --- | --- | --- |
| 93 | D-RID | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 94 | D-PROOF | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 95 | D-GRADE | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 96 | D-CONV | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 97 | D-SYM | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 98 | D-PIN | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 99 | D-STALE | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 100 | D-SCOPE | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 101 | D-LINK | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |
| 102 | D-WRONG | DIAGNOSTIC_CLASS_NOT_FINDING | L0 line 32; actual L5 items separate |

### Atlas Method check types (6)

| Source L | Label | Role | Boundary |
| --- | --- | --- | --- |
| 123 | sources: | REPORT_ONLY_TYPED_CHECK | No PASS without edition-specific execution and assessed coverage |
| 124 | typed coverage: | REPORT_ONLY_TYPED_CHECK | No PASS without edition-specific execution and assessed coverage |
| 125 | owner-resolved links: | REPORT_ONLY_TYPED_CHECK | No PASS without edition-specific execution and assessed coverage |
| 126 | qualifiers: | REPORT_ONLY_TYPED_CHECK | No PASS without edition-specific execution and assessed coverage |
| 127 | diagnostic keys: | REPORT_ONLY_TYPED_CHECK | No PASS without edition-specific execution and assessed coverage |
| 128 | process residue: | REPORT_ONLY_TYPED_CHECK | No PASS without edition-specific execution and assessed coverage |

### Atlas Method residual clauses (22)

| Source L | Label | Route | Boundary |
| --- | --- | --- | --- |
| 22 | Authority | L0 | Noncanonical map, owner wins, PI final |
| 29 | Inputs | G0/G7 | Tagged corpus inputs; SAT/LIT only through adopted imports; METH grade/ID semantics to L0 |
| 30 | Frozen manifest | G0/G7 | Identity/authority metadata, no mid-build repin |
| 33 | Equality | G7 | Equal bytes, otherwise unverified |
| 44 | History vs identity | G6 | Pure chronology to records; actual edition/pin and acceptance metadata retained |
| 47 | Shared home | G3/G6 | One object/claim, typed reference with actual use |
| 81 | Slug/required RID tension | A-METH-04/METH.M2 | Refer blanket D-RID wording vs METH §4.5; no change to method or required external debt |
| 82 | Grade shorthand | A-METH-01/03/05 | Canonical meanings; ALG structure distinct from structural scope |
| 87 | Stable diagnostics | G2/G6 | Retired key never reused |
| 95 | Conditional proof | A-METH-01 | Explicit conditional proof valid at proof grade |
| 98 | Older consumer pin | G4/G7 | Age alone not D-PIN |
| 104 | Evidence record | G5 | Exact/numerical/source check context, not a claim |
| 110 | Anchored build | G6 | Assert unique old text/input hash, replay logs |
| 117 | Refresh replay boundary | G5/G7 | No normal scientific certificate rerun |
| 118 | Cleaning | G6 | Span-only deletion with rule; correction separate |
| 120 | No source movement edition | G6 | Manifest unchanged, mechanical PASS not semantic equivalence |
| 122 | Edition-specific checks | G0/G3/G6 | Manifest, coverage map, retired keys; PASS/FAIL/UNVERIFIED separate |
| 124 | Typed home/exclusion | G3 | Node, reviewed shared home, cert reference for artifacts only, justified exclusion; mere mention not home |
| 125 | Owner-resolved link | G3/G4 | Owner-denied/historical strings unresolved, unrecognized syntax UNVERIFIED |
| 130 | Coverage uncertainty | G3/G8 | Unparsed or unchecked not PASS |
| 132 | Owner advisories | G7 | Owner disposition and release separate |
| 139 | Acceptance | G8 | PI after review, no owner-science adoption |

## 3. Interpretation and remaining boundaries

Methodology is the governing rule source, not a claim-node ledger. Its 111 table occurrences and administrative replacement keys are row locators. The Method §5 slug statement is a genuine clarification referral against METH §4.5; do not treat every local identifier as mandatory RID debt and do not erase actual external-use debt. Rule 4.3/4.8 negatives, withdrawal versus refutation, and out-of-scope exclusion must be individually justified. Programme replacements retain operative constraints while administrative chronology stays in versioned records. IF rows are navigation, not proof of claim-level use; G4 must check actual consumer pin and same-claim/scope. P2A/P2B and OFN modules remain distinct. All routes are proposed, not applied typed coverage or governance amendments.

16 bounded structural/locator assertions passed: three exact frozen source identities; exact parent entry; all 10 METH normative table ranges; 16 distinct METH replacement keys; METH local anchors and explicit RID/alternative-route rules; prior Programme five OPEN/four guard locators; 38 unchanged IF source keys; Programme restructuring anchors; 12 distinct Programme replacement keys; Programme residual clause anchors; 12 Atlas Method rule anchors; six output layers; ten diagnostic classes; six Atlas Method check types; Method local anchors and coverage/slug boundary; unique entry insertion anchors. No native checker or scientific replay. Overlapping locator counts do not add to 354 findings/725 identities. RER 18+2 preserved. G3-B OPEN_PARTIAL, G8 NOT READY. Next: bounded typed-home/exclusion reconciliation, beginning with registered identity and shared-home proposals; retain unresolved source/archive/alternative syntax cases rather than marking coverage PASS. G4 actual use, G5 evidence, G6 anchored operations, G7 divergence, corrected G0 native replay and G2 semantic reconciliation remain separate. JSON: `evidence/atlas/corpus_review_20261130/g3b_meth_prog_method_local_routing_20261208.json`.
