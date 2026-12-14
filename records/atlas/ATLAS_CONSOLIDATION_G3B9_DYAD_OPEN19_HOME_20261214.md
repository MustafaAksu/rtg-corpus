# G3-B9.11c.10 — DYAD OPEN 19 formal centralizer

GPTATLASOWN10 · CLAIM 00319 · DRAFT_UNAPPLIED · parent cf906bb0ff4499d5748cbe0d6ed3a670e8d80088

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Retain the OPEN 19 clause of D2.L2 L382 as CLOSED in the real formal tangent-to-identity category. The quintic lattice coefficient is unnecessary for that result. Separate FMS R3, the finite-regularity calculation below and OPEN 20 realization.

### Scope of the existing results

DYAD L248–254 and L990–1017 settle the formal tangent-to-identity question by the homogeneous kernel and formal log. Formal uniqueness of the involution does not supply convergence. FMS L48 and L116–128 already discuss the full formal centralizer of T and the fifth-order lock restriction. The argument below concerns finite regularity and all positive powers. It assumes the owner smooth embedding E1–E4 at DYAD L1050. It leaves the registered E2 hypothesis and both analytic questions unchanged.

### [THM candidate] SESSION — local C⁵ rigidity

Use real local diffeomorphism germs fixing P₁, in the lifted chart. Put F=T⁶, let Φ_s be the smooth flow from E1 with Φ₁=F and put J=TΦ_{−1/6}. Then for each integer m≥1,

    Cent_{C⁵}(Tᵐ) = { Jʲ Φ_s : 0≤j<6, j integral, s real } ≅ ℤ/6 × ℝ.

Every member is smooth. Time maps are germs for each fixed s. No common ball for all real times is required.

**Step 1. Linear restriction.** A germ H commuting with Tᵐ commutes with P=Fᵐ. In the NF6 chart (use the polynomial change as a local diffeomorphism), P has identity linear part, no quadratic or quartic terms, cubic mV with V=μz²z̄, μ=−1/2−2i√3/3, and pure antiholomorphic quintic m q z̄⁵ with q=−49/8640−307i√3/25920. Indeed cubic insertions only change the radial quintic. The letter J above denotes the cyclic generator, distinct from the jet label at DYAD L780.

For L=DH(0), comparison in degree three gives LV=V∘L. Write Lz=az+bz̄. The z³ coefficient on the right is μa² conjugate(b), zero on the left. The purely antilinear case would require μ real. Thus Lz=cz with |c|=1. Since rotations commute with V, degree four gives [V,c⁻¹H₂]=0, hence H₂=0 by Lemma K. At degree five neither DH₃ V nor DV(cz) H₃ produces a pure z̄⁵ term. The first has a factor z from either component of V, the second from the derivative of z²z̄. Therefore q(c−conjugate(c)⁵)=0, forcing c⁶=1. This is where the lattice term matters.

**Step 2. Matching a finite jet.** E3 gives commutation of T with Φ_{1/n} for every n. Equivalently for all times, the pushed-forward field T_*X generates F at time one and has zero derivative at the fixed point, so E2 gives T_*X=X as germs. Local flow uniqueness and finite subdivision give commutation at every fixed time. Hence J commutes with T and the flow, J⁶=id and DJ(0) is a primitive sixth rotation.

Strip off Jʲ to obtain a tangent-to-identity germ commuting with P. If its leading displacement is Y_k of degree k≥2, comparing compositions in degree k+2 gives [V,Y_k]=0. This comparison is valid for k≤4 even when k+2>5. For displacement U and p=P−id, use the identity U(x+p)−U(x)=p(x+U)−p(x). Integrating derivatives on the two short segments gives leading terms DY_k·mV and mDV·Y_k with errors o(|x|^{k+2}), because DU=DY_k+o(|x|^{k−1}). Lemma K forces the cubic displacement to be sV for real s. Remove Φ_s by inverse composition. Degree four must then vanish by the same argument. The remaining germ C commutes with P and satisfies C(x)−x=O(|x|⁵).

**Step 3. Fifth-order contact suffices.** Let Q=|x|². Then Q(Px)=Q−mQ²+O(Q³). The symmetric part of DV divided by Q in the radial and angular orthonormal frame has diagonal entries 3 Re μ, Re μ and off-diagonal Im μ. Its least eigenvalue is −1−√(19/12)>−7/3. For fixed m shrink a convex ball so that for x≠0

    1/Q(Px) ≥ 1/Q(x) + 19m/20,
    sym DP(x) ≥ (1−7mQ(x)/3) I > 0.

The first inequality gives forward invariance. For any two initial points in this ball their n-th iterates lie in Q≤20/(19mn) for n≥1, as does the segment between them. Project the integral of DP along the segment onto its unit direction. This gives a one-step lower distance factor 1−140/(57n) for n≥3. Earlier factors are strictly positive by the ball bound. The product is bounded below by a positive constant times n^(−140/57), since the log remainder sums as O(Σ n⁻²).

Choose x sufficiently small that x and Cx lie in the ball and commutation holds along the forward orbit of x. Their distance after n steps is |C(Pⁿx)−Pⁿx|=O(n⁻⁵ᐟ²). Since 140/57<5/2, the initial distance must vanish. Thus C=id. Conversely all displayed germs commute with T. The derivative determines j and the cubic displacement after stripping Jʲ determines s, proving uniqueness and the group law.

**Consequence for E2, proposed only.** If a smooth autonomous local field Y has time-one germ F, its small-time maps commute with F and fix P₁ because F has an isolated fixed point there by radial contraction. The local flow law applies near the time-one orbit by shrinking the domain. Continuity in time and the six-element derivative restriction force DΦ^Y_t(0)=I for small t. Differentiating at zero gives DY(0)=0. E2 then gives Y=X. This deduction uses the nonzero lattice coefficient of this map. The equation exp(DY(0))=I alone would be insufficient.

The finite checks below cover the bracket ranks, coefficient transport and separation exponents. The neighborhood arguments are mathematical deductions. No optimal regularity threshold, analytic realization, physical exchange or multi-edge extension is asserted.

### Reproduction

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open19_session_check_20261214.py` with SymPy 1.14.0. Real bracket ranks for degrees 2, 3, 4 are 6, 7, 10. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open19_home_20261214.json` for exact source excerpts and output. DRAFT_REFERRAL_NOT_SENT. Independent review should check the finite-contact argument and the E2 consequence.

53 prior files and 74 distinct DYAD identities verified. One lifecycle proposal yields 75/155, leaving 5 lifecycle and 75 artifact identities. Global draft count 480/725 including three UNVERIFIED, 245 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
