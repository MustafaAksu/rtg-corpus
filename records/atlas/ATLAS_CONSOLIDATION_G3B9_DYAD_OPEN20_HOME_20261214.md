# G3-B9.11c.11 — DYAD OPEN 20 analytic realization

GPTATLASOWN10 · CLAIM 00321 · DRAFT_UNAPPLIED · parent 5c488bbeaad3b07f480e5d498ba5cfd0c2568c67

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Keep L553 PARTIAL. The smooth embedding and flat uniqueness are closed. B-an and B-6 remain open. A jump for an invariant curve does not settle either root. Keep the sectorial pilot at SESSION scope.

### [ALG] SESSION — one scalar component suffices

Work in the lifted primitive variables at P₁. Put F=T⁶, X=log F formally and H_t=exp(tX)=(P_t,Q_t). These symbols denote components, with Q_t unrelated to the quadratic energy. Since T commutes with F, conjugation preserves its unique formal logarithm. Thus H_t commutes with T. Taking the first component and using the inverse of sine at zero gives

    Q_t = arcsin(P_t − P_t ∘ T).

Consequently H_t is analytic if and only if P_t is analytic. This uses both primitive variables inside P_t. Restricting P_t to one line gives a one-sided obstruction only. In particular, set t=1/2 for B-an and t=1/6 for B-6. For the latter one may instead test 1/2 and 1/3 together, by the owner hierarchy. Differentiating the scalar identity at t=0 also gives X_η=(X_ρ−X_ρ∘T)/cos η.

### [THM candidate] SESSION — exact directional criterion

Write p_n(t,u)=[xⁿ]P_t(x,ux). Its degree in slope u is at most n. Its degree in time t is at most d=⌊(n−1)/2⌋ because X starts in degree three, so each application of its derivation to a coordinate raises degree by at least two. The integer-time values for j=0,…,d come directly from T^(6j). Thus the calculation requires no analytic embedding assumption.

For fixed t each of the following is equivalent to convergence of H_t.

1. P_t(x,ux) converges as a series in x for every real slope u.
2. It converges for slopes on a set of positive logarithmic capacity, allowing radii to depend on the slope.
3. For some finite A≥1, every n≥1 satisfies max_{0≤j≤n}|p_n(t,−1+2j/n)| ≤ Aⁿ.

Here positive capacity means a bounded subset carries a probability measure with finite double integral of log⁺(1/|u−v|). All convergence sets used here are Borel, as exponential bounds are countable unions of closed conditions. Intervals have positive capacity by integration of the logarithm against uniform measure.

**Grid proof.** Convergence gives a uniform exponential bound on the unit slope interval by the bivariate coefficient bound. Conversely interpolate on the n+1 nodes in (3). On |u|≤1 in the complex plane each Lagrange numerator has modulus ≤2ⁿ and the denominator at index j has modulus (2/n)ⁿ j!(n−j)!. The sum of absolute weights is at most (2n)ⁿ/n! ≤ (2e)ⁿ. Cauchy's coefficient inequality now bounds each bivariate coefficient of P_t by (2eA)ⁿ. The scalar identity completes the implication.

**Capacity proof.** Here is an interpolation argument also usable for the time variable. Let polynomials f_n of degree ≤n obey a pointwise exponential bound on a set with such a probability measure ν. Restrict to a compact positive-mass subset K where |f_n|≤Bⁿ for all n and the potential ∫log⁺(1/|u−v|)dν(v) is bounded by M. Such a subset exists by countable exhaustion, finite energy and inner regularity. After restriction and normalization the potential on K is bounded by L=M/ν(K). Choose n+1 points in K maximizing the product of pairwise distances. They are distinct because the measure has no atoms. For each point the product of distances to the other n points is maximal over replacements in K. Averaging its logarithm over replacements gives a lower bound −nL. Thus every Lagrange denominator is at least exp(−nL). On the unit disk each numerator is bounded by (1+max_K |u|)ⁿ. The resulting bound is exponential, as required. Apply this to p_n(t,·) and use Cauchy's inequality as before. If H_t diverges, its exceptional convergent slopes therefore have capacity zero. A single divergent slope would suffice to disprove the corresponding analytic root.

### Consequence for the analytic time subgroup

Let S={t real : H_t converges}, as in the DYAD SESSION scope note §4.1. Either X converges and S=ℝ, or S has logarithmic capacity zero. Indeed if S has positive capacity, apply the same interpolation proof to the individual degree-n coefficients of P_t as polynomials in t. Use a common compact K by requiring the maximum of the n+1 coefficient magnitudes to be bounded by Bⁿ for every n. Cauchy differentiation on |t|=1 gives an exponential coefficient bound for X_ρ. The differentiated identity gives convergence of X_η. Conversely the analytic local flow of a field vanishing to third order exists as a germ at each fixed time, by shrinking the initial ball. This proves the alternative. A countable dense subgroup can have zero capacity. Neither discreteness nor membership of a specific fraction follows from this alternative.

### Uniform upper growth bound

For bounded complex times |t|≤M, every degree-n coefficient of H_t is bounded by C_Mⁿ √(n!). This Gevrey-1/2 upper bound does not imply divergence. In the complex sup norm take δ>0 and B>0 with |F(y)−y|≤B|y|³ for |y|≤2δ and 8Bδ²≤1. Starting at |y|≤r=δ/√n, the first n iterations stay within 2r by induction, since nB(2r)³≤r. Cauchy's estimate bounds each degree-n coefficient of every integer iterate through d by 2r·r^(−n). Interpolate in time at 0,…,d. For d≥1 the sum of absolute weights is ≤[2(M+d)]^d/d! ≤ [2e(1+M)]^d. Absorb constants using n^(n/2)≤e^(n/2)√(n!), treating d=0 separately. The same upper order holds for X by differentiation. This argument concerns fractional maps, separate from the sectorial invariant-curve calculation.

### Decision boundary

A proof of a uniform all-degree bound on the scalar grid would give convergence. A sequence with unbounded n-th roots of grid maxima would give divergence. No finite prefix settles either question. No large coefficient campaign or sectorial certification was run. The historical pilot snapshot at the scientific freeze is retained without a claim about subsequent owner activity.

### Reproduction

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open20_session_check_20261214.py` with python-flint 0.9.0. Exact rational interpolation through degree 13 uses integer times and slopes. At 14 distinct negative slopes the script checks the scalar reconstruction, all three root powers and H_(1/6) ∘ H_(1/3)=H_(1/2). A degree-13 perturbation of the half root must fail. The JSON stores degree-13 coefficients in ascending η exponent for each component. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open20_home_20261214.json`. DRAFT_REFERRAL_NOT_SENT.

54 prior files and 75 distinct DYAD identities verified. One lifecycle proposal yields 76/155, leaving 4 lifecycle and 75 artifact identities. Global draft count 481/725 including three UNVERIFIED, 244 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
