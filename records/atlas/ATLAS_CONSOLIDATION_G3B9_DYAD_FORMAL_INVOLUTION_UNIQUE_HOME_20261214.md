# G3-B9.11b.38 — DYAD formal involution uniqueness

GPTATLASOWN10 · CLAIM 00288 · DRAFT_UNAPPLIED · parent 969cf69673c6868d9989166b050f7820b6f623a1

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. DYAD v6.4.24 L1009–1017, Atlas v0.15 L426. Retain D2.L2 L426 as sole proposed home. Require real formal involutions fixing zero with linear part −I commuting with F=T⁶. Commutation with T follows. Specify a normalizer taking a λ-equivariant normal form to T, and the tangent-to-identity branch of the formal square root. Keep convergence OPEN 20.

L382 is a lifecycle summary. L963 (FMS) and L999 (RER) reference the result. RRF L164,190,334,422 import it. These are navigation and use sites. No additional home, automatic transfer of analytic regularity or independent acceptance.

### [THM] Owner result and scope

Write X = log F, F = T⁶. Conjugation by T fixes X, hence R₀ = T³ exp(−X/2) commutes with T, squares to the identity and has derivative −I. For any competing involution R commuting with F, RR₀ has identity derivative and commutes with F. Theorem C gives RR₀ = exp(sX). As R₀ preserves X, squaring R gives exp(2sX) = id. Its cubic term 2sX₃ vanishes only at s = 0. No commutation of R with T was assumed.

If h⁻¹Th is λ-equivariant, λ³ = −1 implies that h(−I)h⁻¹ is such an involution. This identifies its formal series. The tangent-to-identity root exp(X/2) = R₀T³ converges iff R₀ does, by analyticity and local invertibility of T³. Neither convergence nor uniqueness of smooth representatives follows.

### [ALG] SESSION deduction — sharp finite precision

Fix N ≥ 2. Suppose R has linear part −I, squares to id and commutes with F through degree N, both identities read modulo terms of degree N+1. Put k = 2 floor(N/2). Then R agrees with R₀ through degree k−1. This bound is sharp.

Indeed, a first discrepancy P of degree m ≤ N contributes ((−1)^m−1)P to R²−id in degree m, so m must be even. In C = RR₀ the first nonlinear term is then P. The degree m+2 part of CF−FC is DP X₃−DX₃ P, since F starts with id+X₃. If m+2 ≤ N, this vanishes, contradicting Lemma K (DYAD §6.16, real homogeneous kernel zero in even degrees). Thus only m=k is possible.

Conversely, for any real homogeneous vector polynomial P of degree k take H=id+P/2. Then HR₀H⁻¹ is an exact formal involution differing from R₀ by P in degree k. Its commutation defect starts no earlier than k+2>N, and for P nonzero Lemma K makes that order exact. Thus an odd N fixes through N−2 and an even N through N−1. Agreement through degree d is guaranteed once both identities hold through degree 2 floor(d/2)+2 for d ≥ 2 (degree one is prescribed). This finite statement concerns F, with no extra T-commutation constraint.

### Evidence and accounting

The three SHA-256 values match DYAD L1215 and L1217. From upload/corpus-originals-20261123 run `python -B dyad_open19_R0_identity_cert.py N` with N = 6, 8, 12. Seven exact assertions passed at each degree. They test the constructed series, not the general bound. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_formal_involution_unique_home_20261214.json` for inputs, transcripts and locators.

38 prior DYAD files verified against Git blobs. 59 prior distinct IDs plus this one leave 95 of 155 (5 claim/local, 15 lifecycle, 75 artifacts). Inherited global count 465/725 including three UNVERIFIED, 260 left including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
