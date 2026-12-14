# G3-B9.11c.08 — DYAD OPEN 9 p-resonance

GPTATLASOWN10 · CLAIM 00315 · DRAFT_UNAPPLIED · parent d778fa10ceee9625a5470d170b3926920a451f9a

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Retain OPEN 9 PARTIAL at D2.L3 L554. L1365 is an AZ ledger reference. Preserve the closed, retracted and active sub-items separately. No transfer of this SESSION calculation to the owner ledger.

### [ALG] SESSION — radial quintic in the one-step homological frame

For integers p≥5 put t=exp(2πi/p), x=K_p=2−t−1/t and W=ρ+(t−1)η/x. Work with the additive tangent-to-identity change h, with every resonant coefficient of h zero. In this convention write f∘h=h∘n, N=nᵖ and R=fᵖ (iteration). DYAD L615–624 labels n₃₂ as (a), R₃₂ as (b) and N as (d). The independently normalized p-step object (c) is outside this calculation.

In descending coefficient order define

    P = [1,−5,−14,−7,−8,25,31,62,29,25,−17,−14,−21,−11,4,1,3]
    H = [6,−130,1132,−4711,6502,21146,−100042,124976,62324,−247904,85836,80336,10816].

Then

    n₂₁ = (t−1)(t⁵−t⁴−t³−2t²+1) / [2(t+1)³(t²+t+1)]
    n₃₂ = (t−1)P(t) / [12t(t+1)⁷(t²+1)(t²+t+1)³]
    A = n₂₁/t, B = n₃₂/t
    N₃₂ = pB + p(p−1)/2 · (2A²+A conjugate(A))
    g = (N₃₂−R₃₂)/p
    G₃₂/K_p = p sqrt(H(x)/[16 x (4−x)⁷ (3−x)⁶]).

The last line takes the positive branch. Both n₃₂ and g are nonzero. Their reduced numerators after division by t−1 are irreducible over Q and noncyclotomic, checked below by the script. Their denominators exclude only zero and roots of unity of orders below five. In fact the nonreciprocal irreducible numerators cannot have a unit-circle root, since conjugation would give a common root with the reciprocal. This also makes the displayed baseline smooth for real p≥5 by interpolation of the formula. The return map statement uses integer p only.

### Derivation

Invert the frame to get η=(1−t)(W−conjugate(W))/(1+t), ρ=(W+t conjugate(W))/(1+t). Thus f=tW+(t−1)(exp(ρ)−1−ρ)−t(sin(η)−η). For d=a+b from 2 to 5 its coefficient is

    [(t−1)tᵇ − t sin(πd/2)(1−t)ᵈ(−1)ᵇ] / [(1+t)ᵈ a! b!].

Take E_d as degree d of f∘h−h∘n using only lower degrees of h and n. At resonance p divides a−b−1, so set n_ab=E_ab and h_ab=0. Otherwise set n_ab=0 and h_ab=E_ab/(t^(a−b)−t). The script implements composition by truncated convolution over Q(t), swapping exponents and sending t to 1/t for conjugation.

Through degree five the resonances are 21 and 32, plus 04 at p=5 and 05 at p=6. A quartic 04 or its conjugate combined with a quadratic can only reach 05,14,41,50. Hence omit 04 for every p before computing 32, avoiding a spurious divisor at p=5. Other quintic slots cannot affect 32. Factoring the resulting equations gives the first two formulas. Since n commutes with t through this order, iterate n/t. Two cubic insertions give 2A²+A conjugate(A) for each ordered choice of earlier and later steps. Quartic and pure quintic resonances contribute nothing to N₃₂.

For the gap, R∘h=h∘N gives R₂=N₂=0 and R₃=N₃=pA W² conjugate(W), where single indices denote homogeneous parts. The quartic difference is Dh₂ N₃−DN₃ h₂. At degree five the common unknown quintic cancels from the difference, and all terms involving N₄ miss 32 by the same support test. Terms quadratic in N₃ inside h start at degree six. The difference is therefore linear in pA and its conjugate. Set U=id+A W² conjugate(W), V=id+U₃ and append [h∘U−V∘h]₄ to V. Then g=−[h∘U−V∘h]₃₂. Exact convolution yields

    g = (t−1)D(t) / [4(t+1)⁷(t²+t+1)³]
    D = [3,−1,−14,−26,−12,50,72,66,5,−21,−16,−4,2].

Multiplying by g(1/t) gives xH(x)/[16(4−x)⁷(3−x)⁶] identically. As x=4 sin²(π/p) and D(1)/(4·2⁷·3³)=13/1728,

    G₃₂ = 13π/864 + O(p⁻²)
    G₃₂/K_p = 13p²/(3456π) + O(1).

Frame dependence matters. Under W=i cot(π/p) Z, the gap in Z is cot⁴(π/p) times the W gap. No claim is made for arbitrary generators, residual gauges, the Lie-gauge return, higher harmonics, missing slots or all-b persistence.

### Reproduction

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open9_session_check_20261214.py` with SymPy 1.14.0. Alongside rational identities it checks n₃₂ against the owner formulas for p=5,6 and n₂₁ for p=6. A direct iteration in (η,ρ) over Q(ζ_p) checks R₃₂ at p=5,6,7,8,12. Both paths share polynomial arithmetic. Output and pins in `evidence/atlas/corpus_review_20261130/g3b9_dyad_open9_home_20261214.json`. DRAFT_REFERRAL_NOT_SENT. Independent DYAD review should check the exceptional slots and gauge before any adoption.

51 prior files and 72 distinct DYAD identities verified. One lifecycle proposal yields 73/155, leaving 7 lifecycle and 75 artifact identities. Global draft count 478/725 including three UNVERIFIED, 247 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
