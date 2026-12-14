# G3-B9.11b.43 — DYAD smooth equivariant chart

GPTATLASOWN10 · CLAIM 00298 · DRAFT_UNAPPLIED · parent da166b25b012e71fcbca8b327b70ccdb43a35c6b

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. DYAD v6.4.24 §6.17, Atlas v0.15. Retain D2.L2 L433 as the only proposed home. Preserve E3–E4, the qualitative germ scope, SG-19 and B-6. Update receiver navigation to OFN v0.13 IMP-O10-07 and RRF v0.9 §2.4c I-34. At L574 separate the current RRF chart import from the older conditional reading. At L937 distinguish GEN not proving existence internally from its G-20 import. Retain the historical DYAD v6.4.22 pin there. At L1244 cite E3–E4 for the chart, F3 for conditional root uniqueness.

Of 13 indexed occurrences only L433 is a home. L1101 remains a cross-link question. No automatic RER or FMS adoption.

### [THM] Owner chart and receiver boundary

Use the raw linear frame W and let J denote the smooth order-six germ of E4, not the polynomial return jet of §6.14. Shrink the common domain to carry the finitely many compositions. Since DJ(0)=A and J⁶=A⁶=id,

    Φ = (1/6) Σ_{k=0}^5 A^(−k) J^k,     DΦ(0)=I,     ΦJ=AΦ.

The differential follows termwise and the last identity by a cyclic shift. The inverse function theorem supplies a local smooth inverse. As JT=TJ, the conjugate N=ΦTΦ⁻¹ commutes with A. This is a local existence result. GEN v2.10 L900–901 explicitly imports the chart for C2, OFN v0.13 L1312–1315 uses it for class C, and RRF v0.9 L219 and I-34 record the theorem. No choice of network, physical exchange, γ or analytic realization follows.

### [ALG] SESSION — what the average fixes

Set H=Φ⁻¹, from the equivariant coordinate back to W. Since JH=HA, composing the average on the right with H gives the exact smooth identity

    P(H) := (1/6) Σ A^(−k) H A^k = id.

In fact H is the only local smooth map satisfying JH=HA and P(H)=id, since those two equations imply ΦH=id. On z^a z̄^b the projection retains precisely a−b≡1 mod 6. Consequently H has no nonlinear resonant Taylor terms, whereas every term of N is resonant. This gauge is on H, not Φ.

In the one-step equation fH=HN, f the primitive in W, the new degree-d coefficients enter through (λ−λ^a λ̄^b)H_ab−N_ab, with the remaining terms fixed by lower degrees. In a resonant slot H_ab vanishes and N_ab is determined. In a nonresonant slot N_ab vanishes and the divisor is nonzero. Thus the Taylor series of H is the unique additive one-step normalizer in the §6.14 gauge, in every degree. In particular j⁶H=h₆. This is jet equality only. Neither the finite polynomial nor its inverse is identified with a smooth germ beyond the specified order.

A consequence for OPEN 20: convergence of this particular full formal H is equivalent to B-6. If it converges, its analytic sum conjugates f to an A-equivariant analytic germ by equality of Taylor series. By the owner hierarchy (L262), B-6 follows. Conversely B-6 gives an analytic sixth root tangent to the identity, equal to the E3 root by F3. The average and its inverse are then analytic. This is a criterion, not a convergence decision.

### [ALG] SESSION — exact source of the degree-ten even defect

Let B=h₆⁻¹ F_W h₆, R=Φ F_W H=N⁶ and V=h₆⁻¹ H. Then BV=VR. Since A³=−I, R is odd. Write V=id+V₇+V₈+… and H=id+H₂+… with homogeneous subscripts. From h₆ V=H,

    V₇=H₇,   V₈=H₈−DH₂ H₇.

The common first nonlinear term of B and R is the cubic g(z)=μz²z̄. Comparing degree ten in BV=VR gives

    B₁₀ = DV₈ g − Dg V₈.

Indeed V₇ first interacts with g at degree nine. Its degree-ten interaction would require a quartic term, absent on both sides. Quadratic products of the nonlinear corrections enter above degree ten. The unknown V₁₀ cancels and R₁₀=0. Thus the entire even defect at degree ten is determined by H₂,H₇,H₈ and g. Omitting DH₂ H₇ gives a different answer.

### Exact reproduction

Work modulo degree eleven. With Δu=u∘F_W−u, each application raises positive order by at least two. The finite binomial sum Σ binom(−1/6,k) Δ^k id, k=0,…,4, gives the inverse sixth root jet: on the filtered jet space the pullback is I+Δ, so the binomial polynomial is the inverse sixth power root of this operator. Equivalently substitution by the known inverse root is unipotent and its sixth power is inverse pullback, giving that same polynomial by nilpotent log/exp. Compute J, average, invert, and compare with the separately constructed B using the certificate table.

All 23 nonzero coefficients and the zero slots of h₆ agree. H₇ has five nonzero coefficients and H₈ has nine. The expression for B₁₀ matches all ten nonzero slots and the zero pure antiholomorphic slot. In particular [z⁵z̄⁵]B₁₀=−6113/839808−(3152683/403107840)i√3. The finite-chart parity defect and exact smooth equivariance are compatible. No finite radius or error bound transfers to H.

### Verification and referral

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_smooth_chart_session_check_20261214.py` from the repository root. All 32 checks passed including rejection of the wrong sign and the omitted transport term. Setup reuses batch 24. Exact coefficients and input hashes are in `evidence/atlas/corpus_review_20261130/g3b9_dyad_smooth_chart_home_20261214.json`. The historical P1-4 example is described in FB-13 §3.5. Its original script was not located by filename, so its replay is UNVERIFIED.

DRAFT_REFERRAL_NOT_SENT to DYAD: review the projection identity, the B-6 criterion and the degree-ten transport calculation together with SG-19. No owner changes.

43 prior files and 64 distinct DYAD identities verified. Adding L433 leaves 90/155 (15 lifecycle, 75 artifacts), no residual claim/local IDs in this inventory. Global draft count 470/725 including three UNVERIFIED, 255 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
