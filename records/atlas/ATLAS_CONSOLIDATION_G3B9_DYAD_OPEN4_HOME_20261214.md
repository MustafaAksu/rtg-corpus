# G3-B9.11c.04 — DYAD OPEN 4 morphology

GPTATLASOWN10 · CLAIM 00307 · DRAFT_UNAPPLIED · parent 8f72b9f02a188679f8dc62a3703bc17438a3b925

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Retain OPEN 4 ACTIVE at L556. Attribute the Q₀=4 first-block split to the DYAD L158 ALG report. The lifecycle entry supplies no explicit branch classifier. Keep mechanism OPEN, separate from the low-Q window problem and the step-indexed OPEN 18 result. Do not equate sheet labels with owner morphology.

### Owner boundary

DYAD L155–158 records a first-block split at Q₀=4 as ALG while keeping branch selection open. Three archived DSN copies (v6.4.12, .13 and .18) carry the same sentence. These entries do not specify a phase pair, a branch statistic or a classifier. Their precise historical interpretation is UNVERIFIED. The experiment below uses explicit observables. It does not reconstruct the historical split or settle OPEN 4. OPEN 4b and the step-indexed OPEN 18 concern different questions.

### [ALG via IA] SESSION — an obstruction to selection from block amplitudes

Use the lifted DYAD map T. Write η_n=2πk_n+z_n with −π<z_n≤π and Q_n=ρ_n²−ρ_n z_n+z_n². Here n counts primitive steps. The integer k_n is a sheet index, not a rotation number. Take Q₀=4 and angle t in radians, with η₀=4 sin(t)/√3 and ρ₀=2 cos(t)+η₀/2. All such initial points have k₀=0.

For **every u in [4.43,4.57]** there is one start in each of the following two arcs with Q₆=u, unique within its arc. Both have k₁,…,k₇=(0,0,0,0,1,1,1). Yet they have different next-block amplitudes and sheet labels.

| Quantity | Arc A | Arc B |
|---|---:|---:|
| t | [−2.174,−2.169] | [−1.594,−1.592] |
| Q₆ at left endpoint | (4.571,4.572) | (4.379,4.380) |
| Q₆ at right endpoint | (4.415,4.417) | (4.576,4.577) |
| dQ₆/dt | <−25 | >90 |
| z₆ | <−1 | >2 |
| ρ₇ | >2 | <0 |
| k₈ through k₁₈ | 2 | 1 |
| Q₁₂ | >1.5 | <0.7 |
| Q₁₈ | (0,1) | (0,1) |

The enclosed derivatives and strict seam margins give continuity and monotonicity on each arc. The endpoint bounds give the common image interval by the intermediate value theorem. Thus equality of Q₆ is exact, not a tolerance test. The opposite signs of z₆ distinguish this pair of arcs, without giving a global rule.

For each u, any deterministic scalar predictor of Q₁₂ based only on (Q₀,Q₆,k₀,…,k₇) returns the same value for both starts. Since the outcomes differ by more than 4/5, its worst absolute error on the pair exceeds 2/5. This is a finite-time statement independent of OPEN 2A. It does not rule out using the full state, intermediate amplitudes, or other history.

### Exact one-step test for the observed separation

On sheet 1 at step seven, the next lift crosses the upper seam 3π iff

    ρ₇ > log(1+π−z₇+sin z₇).

This follows directly by substituting the primitive update. The logarithm argument is positive since z−sin z is nondecreasing and at most π on the principal interval. Interval evaluation proves the strict upper-side inequality on A and the reverse on B. The explicit bounds on k₈ exclude any extra crossings at that endpoint. This threshold classifies this seam event only.

### Conditional long-time consequence

Invoking the separate OPEN 2A SESSION bound (batch 11c.01), translated by 2πk₁₈, the two lifted orbits approach (0,4π) and (0,2π), respectively. Indeed T commutes with these translations. For 0<Q₁₈<1 the verified descent and no-seam bounds in that calculation apply until entry into Q≤1/400 in the translated frame. DYAD-THM-PRIM-CTR then yields convergence at six-step times, and continuity at the fixed point gives convergence at every intermediate offset. Both limits represent the same P₁ on the wrapped cylinder. No distinct physical attractors are inferred.

### Enclosure method

At a leaf t=c+h v with |v|≤1, propagate the center orbit and interval derivatives (a,b) with respect to t. Enclose each lifted point by its center plus [−h,h] times the corresponding derivative. At each step propagate derivatives using

    (a,b) ↦ (a−cos(η)b, exp(ρ)a+(1−cos(η))b).

The Jacobian is evaluated over the entire input box. Segment integration justifies recentering at each step. The strict test |η_n−2πk_n|<π fixes the sheet, so dQ₆/dt=(2ρ₆−z₆)a+(2z₆−ρ₆)b. Rejected intervals split into both children. Any depth failure aborts. The exact binary coverage sum is checked on each arc. Separate endpoint runs enclose the image bounds.

The 96-bit run covered A/B in 16/5 leaves. At 160 bits, starting with seven subintervals per arc, 15/7 leaves passed. Each run also accepted two interior point witnesses and rejected their swapped labels. These are two runs of one implementation. The 80-bit OPEN 2A rerun matched its earlier 571876-leaf result exactly.

### Reproduction

Run from the repository root with Python 3 and python-flint 0.9.0. The third command is needed only for the conditional long-time inference.

```bash
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open4_session_check_20261214.py
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open4_session_check_20261214.py --alternate
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open2a_session_check_20261214.py
```

See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open4_home_20261214.json` for exact enclosures, file hashes and historical locators. DRAFT_REFERRAL_NOT_SENT to DYAD: review the paired arcs against the intended branch statistic before assigning any scientific scope.

47 prior files and 68 distinct DYAD identities verified. One lifecycle proposal yields 69/155, leaving 11 lifecycle and 75 artifact identities. Global draft count 474/725 including three UNVERIFIED, 251 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
