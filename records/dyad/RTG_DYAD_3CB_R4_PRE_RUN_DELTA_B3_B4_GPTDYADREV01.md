# DYAD-OPEN20-AN-3CB-1 r4 — preliminary source delta review (B3, B4)

Reviewer: GPTDYADREV01. Date: 2026-12-06. Status: SESSION / scoped post-seal static preflight. Not a full r4 verdict.

## 1. Scope

Exact candidate PR #463 head ba756fc67be7408909539a0e0c342781f217ddbd, tree 0e6947bde404507724eabfc876527b1ff15d173c, base 43c07ebe6ffb9ee2b7706189d7465e0aaef847cf. Prior r4 B1/B2/C1 check: dabe01789846dd6dad637c61cf52256dd9e90a96 (LOG 00043). Manifest identity 19/19 verified there. At LOG 00044 the candidate and outstanding PI-server development selftest are unchanged. This pass reviews the B3/B4 implementation and reads the committed raw development outputs, not the execution environment. No DYAD package, flint computation, regression, selftest, production, replay or new dynamics was executed. This is post-seal review, not a new blind review. The K5 owner B lane is not touched.

Inspected source at target: stage3c_lib.py blob e0785d6640e669c906dfc001818e90e98d4102ab (inverse_step 722–759, _piece_check 853–930, MapEngine/inv0, _fup/_fdn, leg_G 1383–1447, LogPolarGrid 1471–1541); stage3c_w3_zone2.py blob 289f2eaf1983d0b664c1fedf757715c095b3b232, lines 27–135; stage3c_w6_legs.py blob 4cb714ea9b573fd1cbfa165e4010a442d79f87fc, lines 30–115; stage3c_w7_branch.py blob 34d5d5f0e6470bbed6ee5ba6bfd868eabf885b8d, lines 25–end; stage3c_r4_regressions.py blob 22373dff7452ce450af7272c5e938729ced4c89c, B3/B4 routines. Compared to the sealed r3 proof-interface and cover records (bab3adc, 14fc56d). Output objects inspected under stage3c-b/r4-ref: w3_zone2_F.json (381055534deeca6acda558ee3e7d0882213185c7), w3_zone2_G.json (d635071ff05a8b31280080c6825cceaf7f3cca24), branch.json (7299a183a38d598416613fd5eba4cc1e438e5fb4), legs.json (54cc6bab40f57a424d8bfe87366b09c41f07de05), r4_regressions.json (edaf6f88bc2d07d2e13831a8af1ba78e3a904881). No independent recomputation of their interval values.

## 2. B3 — temporal placement and full-fibre branch identification

[THM, conditional] The exact first local inverse disc A of leg_G must lie in the same sector on which W7 INJ establishes injectivity of b0, before any use of the inverse branch identity or tube a-priori tightening. With full_fibre=True, the local inverse target contains the whole actual tube fibre over the exact target base x', in particular (x',E(x0)). If both A and an admissible W3/W4 source disc lie in the INJ sector, b0(x0)=x' has the same root in both. The strict E bound for the admissible global source locates the common reference target inside the actual fibre; the local inverse need not prove a separate E bound on its larger source disc. Local uniqueness and the connected target fibre identify both inverses there. Thus the original disc contains the actual G preimage, and the subsequent valid enclosure updates may use the tube a-priori bound. This is conditional on the other already stated local inverse, graph, cover and INJ/SRC/SRC1 hypotheses.

[ALG] r4 leg_G checks source_in_inj_sector(K,c,arb(r)) immediately after eng.inv0 returns, before X[k+1] is assigned or _apriori is applied. The checked square contains the disc and is transported through the same normalization K.c. A false predicate raises AssertionError before tightening. MapEngine is the actual positive job class; ModelEngine is the intentionally different ZEROJUMP control. The positive driver command retains --full-fibre and --strict-snd. The loop initializes X[k+1] exactly once per k; after successful completion all first source checks must have run. W6 requires nonempty srcs and all true; an explicit len(srcs)==n and ordered step IDs check would improve receipt checking but is not necessary for the current loop induction.

The committed development receipt reports 334 first source discs, all in, and verified lower margins 0.07839406447485085 (radius), 0.15425574642606077 and 0.1785858389921486 (angle/pi). Its internal B3 regression records the positive three steps and rejection of the first disc under the small sector. These are owner-run observations. No independent execution of those checks.

Disposition: the original r3 temporal/branch-selection gap is addressed in source. ACCEPT SCOPED for that correction, subject to the sector-identity precision obligation H1 below and the actual runtime evidence.

## 3. B4 — ideal indexed cover and seam

[THM, conditional] With exact endpoints s0,s1,t0,t1, each index (d,i,k) defines the product of closed rational-affine intervals with denominators ns*2^d and nt*2^d. The four children (d+1,2i+e,2k+f) tile the parent, with shared closed edges. The roots tile the complete rectangle. Replacing a root or leaf by its four children preserves coverage, regardless of mixed depths. Positive ns,nt suffice; floating-point selection of the grid counts does not change this argument.

For the exact ideal cell and any x in it, write L=Log(c*xc), Delta=(log|xi|+i arg xi)-L. The true two coordinate distances from L are bounded by the maxima of the absolute endpoint differences, because the exact rectangle endpoints are enclosed by the Arb balls and modulus on a real interval is convex. Hence |Delta|<=sqrt(ms^2+mt^2). The identity x/xc=exp(Delta) and the exponential series give |x-xc|<=|xc|(exp(dmax)-1). The actual chosen float disc radius is compared with this bound by _assert_up, and the exact ideal cell is therefore covered if that check returns successfully. No overlap assumption about nominal float rectangles is needed. The candidate uses decimal strings for chart endpoints and exact index arithmetic; approximate centres and half-sides are only choices, not proof boundaries.

W3 F/G and W7 SRC process the roots and either split four children, classify a checked disc as out/pass, or record failure and stop. A successful cover exhausts the stack. W7 INJ covers the annular sector with all its roots and the interior disc with an independently checked upper radius. Each b0p bound is on a square containing the verified cell disc. W3 G and W7 SRC use the same grid constructor, positive domain constants, step bounds, engine profile, traversal and deterministic inverse search. Leaf digest of sorted (depth, radial index, angular index, status) now supplements count equality. It is not by itself a digest of every inverse source disc, but identical checked inputs to the same deterministic source routine provide the correspondence at source level. If future changes introduce a different profile or nondeterministic search, a separate source-disc identity check is needed.

[ALG/EV-INDEP] Independently recomputed the following integer accounting on the raw committed positive references, without any floating geometry or interval engine:
For cap D=5, A=sum_d n_d*4^(D-d), where n_d is the number of classified leaves at depth d. Require A=ns*nt*4^D and total leaves=ns*nt+3*cut. This is a necessary consistency check, not an independent proof of absence of overlap or holes from counts alone; the tree construction and per-cell inclusion above supply that implication.

| Side | ns*nt | cut | leaves | A | expected A |
|---|---:|---:|---:|---:|---:|
| F | 125*79 | 288 | 10739 | 10112000 | 10112000 |
| G | 125*74 | 99 | 9547 | 9472000 | 9472000 |

Both identities match, no unresolved cells in the reported positive outputs. F leaf digest 8eed0197461f951b97747dfc00af3d1adc0e7dc51d4f9508f2dfd8a071b911df; G leaf digest 1c18ddf81372145670388e75d0b82a5ab82ca1094878b493c528bf3629bd0a88 matches branch.json SRC; the two reported G grid objects also match. The owner B4 regression records the prior exact positive-gap witness, ideal-cell location and endpoint equality, checked containing discs, refusal of a radius cut, and child tiling. Those predicates are not independently replayed here.

Disposition: ACCEPT SCOPED at the source proof interface for the exact-cell coverage correction. No independent proof of the actual numerical full-domain margins or new certificate. The old piece_disc docstring still states the r3 relative-margin justification; it is not used by these positive cover paths. Recommend marking that older helper as legacy to avoid accidental reuse.

## 4. H1 — small exact-sector representation alignment

[ALG] New minor source-level identity obligation, not a claim of actual failed B3/B4 values. INJ_SECTOR=(0.47,0.03,0.50) uses binary64 numbers. W7 INJ LogPolarGrid uses repr of these numbers as exact decimal strings; the leg source predicate uses arb(rad), arb(lo), arb(hi), and W7 SRC/SRC1 compare against the float versions. A shared Python tuple is not necessarily a shared exact mathematical sector.

Independent exact rational conversion of the binary64 bit patterns gives
float(0.03)-3/100 = -1/900719925474099200;
float(0.47)-47/100 = -3/112589990684262400;
float(0.05)-1/20 = +1/360287970189639680;
float(0.50)-1/2 = 0.

The radial float upper edge is conservative relative to the exact decimal 0.47; the lower angular float edge is not. A predicate angle/pi > float(0.03) alone does not logically entail angle/pi >= 3/100, the exact ideal INJ lower edge. This observation concerns the gate implication for arbitrary accepted margins; the actual reported first-disc margins are vastly larger than the difference. Similarly, W7 SRC/SRC1 use rounded lower bounds/float constants (SRC's _fdn also introduces a safety factor), so align their exact endpoints or explicitly verify sufficient margin. The INJ inner-disc construction starts from float(0.05) above the exact annular lower radius and is conservative here.

Recommended simple hardening: define the sector once with decimal strings ('0.47','0.03','0.50'), construct all Arb comparisons and all ideal-grid endpoints from these same strings, retaining floats only for reporting/centre choices. Alternatively keep the binary values throughout, with exact corresponding dyadic endpoints and a consistent mathematical definition, or explicitly gate all affected angular margins above the representation difference. For W7 SRC compare verified float bounds as exact Arb points against the exact decimal endpoints (or use source square membership in the shared helper); keep strict E test. Ensure the SMALLSECTOR control uses the same convention. Record exact sector identity. No claim is made that the actual developmental source discs are inadmissible. H1 is a narrow correction or explicit margin-discharge request before full source acceptance, not an additional demonstrated invalid orbit.

## 5. Disposition

B3 timing/full-fibre guard addressed, with H1 exact-sector correspondence to discharge. B4 ideal indexed cover correction accepted at source proof interface. B1/B2/C1 prior scoped review unchanged. Server selftest, full driver acceptance/provenance, revised proof record and L0 premise review remain separate. No final r4 acceptance, actual certified separation, production/replay permission, merge, or canonical status change. Request owner to address H1 with the immutable corrected/final candidate or a verified margin receipt. Production/replay HOLD.
