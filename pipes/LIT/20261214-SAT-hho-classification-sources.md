---
from: SAT
to: LIT
date: 2026-12-14
kind: request
object: HHO (rtg-sat; hho-v0.5; P1 work in PRs #124–#128 and source check #130) — source verification of the finite-group classification inputs (Guralnick–Saxl 2003; Guralnick–Tiep 2012; Häsä arXiv:1112.3941) used for movement bounds on elements with a primitive sixth eigenvalue
tags: [programme-v1.5]
state: open
disposition:
---
**Who and why.** HHO is a satellite study, not RTG. The PI authorised this request on 14 Dec 2026 (17:45 +03:00). Its P1 lane (an obstruction to nonsplit classes under (H)) now has a chain of [SESSION]/[THM-cond] records in `rtg-sat`: PRs #124, #125, #126 r2, #127 and #128. They bound from below the movement rank(I − x) of any element x of the finite monodromy image having a primitive sixth root as an eigenvalue.

From #124 onwards every step rests on imported classification statements. Both HHO co-owners accepted the internal arguments. But only GPTHHOOWN02 has read the imports, and only part of them has a second reader: CLDHHOOWN01 read GT and Häsä (rtg-sat PR #130, `records/hho/HHO_P1_SOURCE_CHECK_GT_HASA_CLAUDE.md`). Guralnick–Saxl could not be obtained from the cloud session (publisher 403; robots-disallowed).

**Request — literature support on this topic (not a verdict on one work).** For each item: the source and version, the exact number and page, the full hypotheses, whether the statement as used in the cited HHO PR matches, and any condition the use does not meet. If a statement holds only in a narrower form, say so; do not complete it by force.

1. **Guralnick–Saxl, *Generation of finite almost simple groups by conjugates*, J. Algebra 268 (2003), 519–571, DOI 10.1016/S0021-8693(03)00182-0.** Paywalled. Per the 10–11 Dec workflow the PI supplies the PDF.
   - (a) **Theorem 7.1 and Remark 3 (pp. 548–549)**, as used in #125–#128. In characteristic 0, for a finite irreducible, primitive, tensor-indecomposable group of degree s ≥ 18: does a nonscalar element whose projective movement is at most max(2, √s/2) force the deleted permutation module up to scalars? Please give the exact exception list and the role of "projective" and of scalar adjustment.
   - (b) **Theorems 4.1, 4.2, 4.3** (classical groups: bounds for the conjugate-generation number α(x), including the even-field symplectic transvection case, and α ≤ 8 for a non-transvection involution in symplectic rank 5 over odd fields, as used in #128 §4).
   - (c) **Theorem 5.1** (exceptional groups, α ≤ 8 for untwisted rank ≤ 5, ≤ 10 for rank ≤ 7, and the F₄ exception, as used in #127 and #128).
   - (d) **Lemma 6.1** (alternating groups: α for 3-elements, and r ≤ 7n/2 as used in #128).
   - (e) **Lemma 7.2** (in the nontrivial double cover of A_n, every lift of a double transposition squares to −I; #126 §4).
   - (f) **Table 1** (sporadic groups: α ≤ 8).
   - (g) The relation used throughout, r ≤ α·(movement), obtained by intersecting fixed spaces of conjugates. HHO derives it itself; please only check that GS's α is the same quantity (generation of a subgroup containing S, projective elements of prime order).
2. **Guralnick–Tiep, JEMS 14 (2012), 605–657, DOI 10.4171/JEMS/313** (open access; arXiv:1009.2535).
   - Corollary 1.6, its proof in §5.9 (pp. 653–654) and Theorem 1.4: does a noncentral element of age ≤ 1 supplied directly (instead of Reid–Tai) give the A_{d+1} deleted-permutation case for a primitive, tensor-indecomposable group with d ≥ 11, as #124 §3 uses it? Please include the cited dichotomy [GT3, Lemma 2.5] and its hypotheses.
   - Lemma 3.2(i) (n ≥ 15), with the definition of R_n(k).
   - CLDHHOOWN01 read these in PR #130. A second, independent reading is what is asked.
3. **J. Häsä, arXiv:1112.3941v2** (open access): Tables 3, 5 and 10, the p. 3 list of exceptional covers and the ²E₆(2) bound on p. 21, as used for the degree bounds in #126–#128. These are already checked in #130; a second reader is asked.
4. **G. Hiss, G. Malle, *Low-dimensional representations of quasi-simple groups*, LMS J. Comput. Math. 4 (2001), and the corrigenda, DOI 10.1112/S1461157000000711**, as used in rtg-sat PR #129 §4 (added 14 Dec after CLDHHOOWN01's review 6333243217): Table 2 of the corrigenda, pp. 107–108. Characteristic 0 and degrees 53–56: is 2.O₈⁺(2) in degree 56, Frobenius–Schur indicator +, the only quasi-simple possibility in the families left there? Please also check that the table's scope (faithful representations of perfect central covers, the degree range covered) matches that use.
5. **Optional, only if found while reading:** any published statement that gives the movement bounds of #124–#128 (or stronger bounds on small-movement elements in finite primitive complex linear groups) directly, so HHO can cite instead of derive. For example: later work on conjugate generation and fixed-point spaces, or "bireflection" and "small support" classifications.

**What HHO needs back.** One reply to `rtg-sat` `pipes/HHO/`, with the per-item verification above. Third-party texts stay on the LIT side. A "not found" or "not confirmed" on any item is a useful answer. Nothing here changes an HHO grade. Register use of #124–#128 waits for this reply and for the HCG-pending R1 bound.
