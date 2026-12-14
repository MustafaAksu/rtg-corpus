# G3-B9.11b.39 — DYAD formal cyclic generator

GPTATLASOWN10 · CLAIM 00290 · DRAFT_UNAPPLIED · parent 82b186771255f017b85113c80fd1f413a3e7cabc

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. DYAD v6.4.24 §6.16, Atlas v0.15. Keep L427 as sole proposed home. State uniqueness among real formal germs fixing zero with DJ=A, J⁶=id and JF=FJ. For G require DG=A², G³=id and GF=FG. Keep the tangent-to-identity root convention. Do not detach uniqueness from F-commutation in the summary at DYAD L420.

Atlas L278 fixes notation and L876 refers to the owner result. OFN L484 separates the formal import IMP-O10-03 (L1289–1291) from smooth existence. RRF L211 and I-30 at L541 retain the formal scope. No additional home or historical edition verdict.

### [THM] Owner result and dependency check

Let F = T⁶ and X = log F. Conjugation by T preserves X. Thus J = T exp(−X/6) commutes with T and satisfies J⁶ = id, J³ = R₀ and J² = G = T² exp(−X/3). The primitive multiplier λ of A gives exact orders six and three for J and G.

Take (B,q) = (J,6) or (G,3). For any competitor U with DU(0) = DB(0), U^q = id and UF = FU, the quotient UB⁻¹ is tangent to the identity and commutes with F. Theorem C gives UB⁻¹ = exp(sX). Since B preserves X, U^q = exp(qsX) and its cubic term qsX₃ forces s = 0. No classification of the full centralizer of T enters this proof. The summary at DYAD L420 must be read with L1019. Conjugating B by a nonlinear tangent-to-identity map can preserve order and derivative while losing F-commutation.

### [ALG] Analytic boundary

For the tangent-to-identity root K = F^(1/6), J = TK⁻¹ and K = J⁻¹T. The identities K³ = F^(1/2), K² = F^(1/3) and K = K³(K²)⁻¹ give B-6 ⇔ B-an ∧ B-3. B-an alone remains insufficient as a documented inference. This is a reduction. No convergence or physical action is established.

### [ALG] SESSION deduction — sharp finite precision for both orders

For N ≥ 3 assume the derivative as above and both U^q = id and UF = FU through degree N. Then U equals B through degree N−2, and this is optimal for each N.

Suppose C = UB⁻¹ first differs from id by homogeneous P of degree m ≤ N−2. The degree m+2 defect of CF−FC is DP X₃−DX₃ P. Lemma K at DYAD L992–994 forces m=3 and P=sX₃. But (CB)^q is the product of q conjugates of C by powers of B. Their leading terms all equal sX₃ since B preserves X. Thus its cubic term is qsX₃, impossible for a nonzero discrepancy. For N=3 the fixed linear part already gives the bound.

For sharpness let m=N−1 and H=id+P in complex coordinates, with conjugate second component. Use P=z^m unless m ≡ 1 mod 3, then use P=z̄^m. For either multiplier α=λ or λ² the discrepancy of HBH⁻¹ from B at m is P(αz)−αP(z) ≠ 0, by reduction modulo three. This conjugate has exact period q. Its quotient by B is tangent to identity with leading term of degree m, so its F-commutation defect vanishes through N. The first defect is exactly at N+1 by Lemma K: even at m=3 the quotient's leading monomial is z³ up to a nonzero factor, outside the real span of z²z̄. The N-jet discrepancy therefore cannot be repaired by higher coefficients. This tests commutation with F only. The order-two parity improvement from batch 38 does not extend to either generator.

### Reproduction and accounting

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_formal_z6_session_check_20261214.py` from the repository root. The script constructs K recursively over ℚ(i√3), checks the raw cubic, root and generator identities, and tests both conjugacy obstructions at precision N+1. For N = 3, 4, 5, 6, 8, 9 all 84 checks passed. These finite checks support the calculation. The all-order argument is separate. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_formal_z6_generator_home_20261214.json` for pins and transcripts.

39 verified prior DYAD files, 60 prior distinct identities. Adding L427 leaves 94/155 (4 claim/local, 15 lifecycle, 75 artifacts). Global draft count 466/725 including three UNVERIFIED, 259 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
