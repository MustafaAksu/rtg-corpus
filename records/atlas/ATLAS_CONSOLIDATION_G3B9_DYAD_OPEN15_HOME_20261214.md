# G3-B9.11c.15 — DYAD OPEN 15 micro-regime remainders

GPTATLASOWN10 · CLAIM 00329 · DRAFT_UNAPPLIED · parent 20d0dfb2e184bfd37c712c4f8f2738172354b044

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Keep L556 OPEN 15 ACTIVE and optional. The historical program is not specified in full. Record a separate SESSION bound for the canonical second landing. No change to OPEN 11 or identification with a missing historical proof.

### [ALG] SESSION — explicit remainder on 0 < q ≤ 1/20

Start the lifted map at (ρ₀,η₀)=(0,q). Here q is the initial angle. Let Q_n=ρ_n²−ρ_nη_n+η_n². The first two SG-8 exit steps are 4 and 10. Write P(q)=Q₁₀(q) for the second landing, with derivatives in q. The proposed estimate is

    P(q) = q² − 3q³/2 + q⁴/12 + 65q⁵/24 + E(q),
    |E^(j)(q)| ≤ C_j q^(6−j),   j=0,1,2,3,
    (C₀,C₁,C₂,C₃) = (7/2, 21, 106, 417).

In particular P′>1.77q and P″>1.54 on that interval. The cubic and higher terms are essential for interpreting the archived script. The first two derivative terms vanish together at q=4/9 in the sense that their sum is zero there. The script's two-term test alone cannot justify a quantitative positivity interval. The independent calculation below recovers positivity through that endpoint.

### Complex bound and exact finite part

Use the linear map A(r,e)=(r−e,r) and write

    T(r,e) = A(r,e) + (1,1)(e−sin e) + (0,1)(exp r−1−r).

A cycles (0,1) and (1,1) through vectors of sup norm one, with A³=−I. On the complex parameter disk |q|≤R=3/20 set D₀=R and form

    D_{j+1}=D_j + D_j²/[2(1−D_j/3)] + D_j³/[6(1−D_j/4)],

rounding upward to ten decimal places. Unroll the recurrence before bounding. Every earlier forcing vector propagated by a power of A has the same unit norm. The exponential series from degree two and sine tail from degree three are bounded by the two geometric fractions. Induction gives |ρ_j|,|η_j|≤D_j with D₁₀≤0.6525208913<2/3. The holomorphic polynomial extension of Q_j therefore has modulus at most 4/3. Complex conjugation is not used in this extension.

Compute the Taylor coefficients through N=40 by rational series substitution. For a function bounded by H on this disk, the absolute degree-k coefficient is at most H/R^k. Put s=1/20. After retaining terms through degree five, the j-th derivative of the omitted part divided by q^(6−j) is bounded by

    Σ_{k=6}^N |c_k| (k)_j s^(k−6)
      + H (N+1)_j s^(N+1−6) / [R^(N+1)(1−λ_j)],
    λ_j = (s/R)(N+2)/(N+2−j),

where (k)_j is the falling factorial. The ratio is maximal at the first tail step. Apply the same test after the leading monomial for all sign comparisons, replacing 6 by the first omitted degree and using H=8/3 for energy differences. The JSON lists the leading degrees, coefficients and lower margins after dividing by the leading power of q.

### [THM candidate] All primitive steps on the smaller interval

The exact sign tests give ρ₁,ρ₂,ρ₃<0, ρ₄,ρ₅>0, ρ₇,ρ₈,ρ₉<0, ρ₁₀>0. Step 6 may be omitted because step 5 is positive and step 7 is negative. SG-8 is equivalent to ρ_{n−1}<0≤ρ_n by the map equation. Thus P really is the second landing. Also Q₄>Q₁₀.

On 0<q≤1/20 the certificate proves Q₀>Q₁ and Q₁>Q_j for 2≤j≤6. Every one of these first six energies is positive by the nonzero initial state and the local map (alternatively, a zero forces Q₆=0, contrary to PRIM-CTR at the start). Each is below q²≤1/400. Apply DYAD-THM-PRIM-CTR at each of the six starting residues separately. All subsequent terms in each residue class are strictly decreasing, hence

    max_{n≥1} Q_n = Q₁ = sin²q − q sin q + q² < q².

The maximum is unique. This supplies a direct proof on this small interval of the orbit bound mentioned at L241–243 of the archived source. It does not follow from an upper bound on one landing energy alone. No extension of the all-step result to q>1/20 is claimed.

### [ALG via IA] Separate continuation to 4/9

On [1/20,4/9] the program verifies the same exit signs and P‴<0 on an exhaustive interval cover. It propagates first, second and third derivatives by chain rule, using the midpoint orbit plus the first derivative enclosure times the parameter offset to bound the state. In the third derivative the nonlinear extras are cos(η)(η′)³+3 sin(η)η′η″ and exp(ρ)[(ρ′)³+3ρ′ρ″]. The rational cursor checks contiguous coverage. Failed tests force bisection with a fatal depth safeguard. Independent series evaluations at six points cross-check the derivative formulas.

On the smaller interval P‴≤−9+2s+(325/2)s²+417s³<0 by the remainder estimate. Hence P′ is strictly concave on the entire interval, P′(0)=0 and P′(q)/q is strictly decreasing. The sharp uniform coefficient is attained at q=4/9,

    0.57987582 < P′(4/9)/(4/9) < 0.57987583.

Thus P′(q)>0.57987582 q throughout 0<q≤4/9. The unique zero of P″ is enclosed by sign bisection near 0.338018514455716877 and the maximum of P′ is about 0.269331864794830. The endpoint derivative is about 0.257722587396611. Neither a sign change at 4/9 nor global monotonicity across exit changes follows.

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open15_session_check_20261214.py 128` and repeat with 192 using python-flint 0.9.0. One and seven initial subdivisions give 424 and 425 accepted boxes. The rational results agree and the interval outputs overlap. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open15_home_20261214.json`. DRAFT_REFERRAL_NOT_SENT.

58 prior files and 79 distinct DYAD identities verified. The fifteenth lifecycle proposal yields 80/155, leaving 75 artifact identities. Global draft count 485/725 including three UNVERIFIED, 240 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
