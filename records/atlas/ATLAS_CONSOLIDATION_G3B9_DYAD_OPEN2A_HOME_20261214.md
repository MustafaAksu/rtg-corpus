# G3-B9.11c.01 — DYAD OPEN 2A transport

GPTATLASOWN10 · CLAIM 00301 · DRAFT_UNAPPLIED · parent 252bf96e2507ca1c11dd0a8efd6b5e4a3c901a2f

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. DYAD v6.4.24, Atlas v0.15. Retain OPEN 2A as ACTIVE on D2.L3 L556. Specify mid/high-Q₀ transport, Q₀ ≳ 0.6 as a scope marker. No threshold theorem or all-amplitude law. Preserve all adjoining RIDs. Count OPEN 2B only as an alias of OPEN 5. Keep the 18-step SESSION result outside the owner node pending review.

### Owner boundary

DYAD L131–134 leaves mid/high-amplitude transport ACTIVE. The approximate 0.6 marker is distinct from the critical ISP quantity at L515. The local positive-ray expansion (L533–535) and historical fit (L539–541) give no uniform estimate at this scale. Atlas L556 contains ten distinct identifiers: seven ACTIVE, two PARTIAL and one alias, not ten independent open problems. Only OPEN 2A is dispositioned here.

### [ALG via IA] SESSION proposal — a uniform three-block descent

For the selected primitive map in the lift centered at P₁ let Q=ρ²−ρη+η², with initial η in (−π,π]. Here Q[n] means Q after n primitive steps, not n applications of the six-step return. For every initial phase and 0<Q[0]≤1 the proposed bound is

    0 < Q[18] < Q[0] − Q[0]²/4.

The following subdomains suffice, with q the input value.

1. For 0<q≤1/400, DYAD-THM-PRIM-CTR gives 0<Q[6]≤q−q²/2. This is a cited input.
2. For 1/400≤q≤4/25, the computation below gives 0<Q[6]<q−q²/4.
3. For 4/25≤q≤1, the computation gives 0<Q[18]<q−q²/4.

In cases 1 and 2, the smaller sublevel set is invariant at six-step times. Apply the six-step inequality three times, using the first decrement alone for the bound. The assertion is at sampled times. It does not assert invariance of the unit disk at every primitive step.

### Interval verification

The checked code uses python-flint 0.9.0 Arb balls. Set r=√q and t=Θ. Invert the linear frame by η=2r sin(t)/√3 and ρ=r cos(t)+η/2. The 19 closed radial strips [i/20,(i+1)/20], i=1,…,19, cover [1/20,1]. Each starts with equal angular sectors partitioning [−π,π]. Boundaries overlap. Every rejected rectangle is bisected, both children required. Floating comparisons choose only which axis to split. A depth overflow or a failed coverage test stops the computation.

For each rectangle use parameters u,v in [−1,1] with radius r+dr u and angle t+dt v. Track the central orbit and both columns of the derivative with respect to u,v. If the current first-coordinate derivatives are enclosed by xu,xv, the first coordinate throughout the box is enclosed by the central value plus [−1,1](sup|xu|+sup|xv|), by segment integration. Apply the same rule to the second coordinate. The next columns are enclosed by multiplying by the interval matrix

    DT = [[1, −cos η], [exp ρ, 1−cos η]].

This induction uses the whole rectangle for derivative propagation. The center is propagated by the exact primitive formulas with outward enclosures. Before each step and at the end, boxes must stay strictly inside |η|<π. The final box must exclude the origin in at least one coordinate. The smaller local case uses the lifted primitive theorem directly.

For the specified terminal time n use the scalar test D=Q[n]−r²+r⁴/4. The u derivative is (2ρ_n−η_n)ρ_{n,u}+(2η_n−ρ_n)η_{n,u}+(r³−2r)dr with r ranging over the box. The v derivative has no initial radial term. Accept only if the upper bound on the center value plus the two absolute derivative bounds is strictly negative. Thus a pass covers all points in the box. Per-strip depth counts also satisfy the exact binary coverage sum.

| Precision | Initial sectors per strip | Accepted rectangles |
|---|---:|---:|
| 80 bits | 16 | 571876 |
| 128 bits | 23 | 592873 |

These are two runs of one implementation. Independent review remains outstanding.

### Why the observation interval matters

Take (ρ,η)=(−1/√5,−2/√5), hence q=3/5. Outward bounds from the saved runs imply

    0.69785 < Q[6]  < 0.69786
    0.60611 < Q[12] < 0.60612
    0.42190 < Q[18] < 0.42191.

This one point rules out uniform strict decrease after either one or two six-step blocks on the stated disk. Three is the first positive integer number of blocks with the uniform property. No claim is made for nonsynchronous observation times.

### Entry into the owner regime

At any successful comparison q′≤q−c q² with positive output, 1/q′≥1/q+c. Starting with q≤1, at most 21 groups of 18 steps suffice to reach q≤4/25. From there at most 1575 groups of six steps suffice for q≤1/400. PRIM-CTR then takes at most 450 groups of six steps to reach q≤1/625. Skip any already satisfied stage. The total is at most 2088 six-step blocks or 12528 primitive steps. This is a sufficient bound, not an optimum.

All entries are synchronized to six-step times. Applying the leading decay statement at L519 after the finite shift gives m Q[6m]→1, and continuity of the intermediate maps gives convergence to P₁. The estimate does not identify a transport kernel, phase matching, a fitted offset, the maximal basin, or behavior for q>1. OPEN 2A remains active.

### Reproduction

Run with Python 3 and python-flint 0.9.0 from the repository root.

```bash
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open2a_session_check_20261214.py
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open2a_session_check_20261214.py --alternate
```

Per-strip results, exact file pins, witness enclosures and shared-line boundaries are in `evidence/atlas/corpus_review_20261130/g3b9_dyad_open2a_home_20261214.json`.

DRAFT_REFERRAL_NOT_SENT to DYAD: independently verify the interval chain, phase convention and entry corollary. Keep any disposition separate from the owner transport target.

44 prior files and 65 distinct DYAD identities verified. One shared subrecord added. 89 left (14 lifecycle, 75 artifacts). Global draft count 471/725 including three UNVERIFIED, 254 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
