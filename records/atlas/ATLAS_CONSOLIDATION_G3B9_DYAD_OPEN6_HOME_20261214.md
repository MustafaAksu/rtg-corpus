# G3-B9.11c.07 — DYAD OPEN 6 intermediate regime

GPTATLASOWN10 · CLAIM 00313 · DRAFT_UNAPPLIED · parent b309a2605e91bd70126d9b012196a2796e11ae4a

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Retain L556 OPEN 6 ACTIVE with OBS only. State the initial phase and time horizon for any additional claim. The first-block sheet partition is a SESSION diagnostic, distinct from long-time transport, branch selection, and the critical locus of T.

### Owner boundary

DYAD L176–179 describes a phase-rich intermediate regime as an observation. No unique classification observable is prescribed there. This analysis uses the integer sheet of the lifted angle at each of six primitive steps. It makes no assertion about asymptotic basins, physical phases or the OPEN 4 morphology classifier.

### [ALG via IA] SESSION — one change of the first-block partition

Use q=Q₀ in [1.999,2.001] and t=Θ₀ in radians. Here q is the primitive initial quadratic amplitude, not the normalized chart variable. Initialize η₀=2√(q/3) sin t and ρ₀=√q cos t+η₀/2. Then |η₀|<π. Iterate the lifted T without wrapping. Record k_n by η_n−2πk_n in (−π,π] and form the ordered tuple (k₁,…,k₆). A boundary is a phase where some η_n is an odd multiple of π. A phase arc is a maximal open interval of constant tuple on the circle. Distinct arcs may have the same tuple.

There is a unique transition value q* in this band, enclosed by

    2.000256998531401 < q* < 2.000256998531402.

| Range | Transverse crossings at steps 1 through 6 | Constant phase arcs | Distinct tuples | Final k₆ |
|---|---|---:|---:|---|
| q < q* | 2, 2, 4, 6, 8, 18 | 40 | 27 | 0 through 7 |
| q ≥ q* | 2, 2, 4, 6, 8, 16 | 38 | 26 | 0 through 6 |

At equality there is also one noncrossing touch at η₆=13π. The specified wrap convention assigns that point to k₆=6 like both neighbors. It adds no new tuple. At a transverse crossing only one entry changes, and the boundary takes the value on one of its two sides.

At q=2 the open arc with k₆=7 lies between boundaries at about 0.606623698 and 0.619245267 radians. Its fraction of a uniform angular circle is 0.00200878518, approximately 0.201%. This is angular measure only.

### Verification over the entire band

The code propagates the six exact recurrences in real ball arithmetic, including ∂t, ∂q and ∂tt. In particular the extra terms in the second angular derivative of the second component are exp(ρ)(∂tρ)² + sin(η)(∂tη)². An adaptive closed rectangle cover checks −π<η_n<15π throughout, so only the seven odd levels π through 13π can occur. A failed interval check forces bisection of both children, with the axis alone chosen in floating point. The depth limit is fatal. The binary coverage sum is checked exactly.

Outside the strip 0.595≤t≤0.630 the cover excludes η₆=13π. Each accepted box admits at most one candidate pair (step, level), with ∂tη_n excluding zero at every candidate. Thus no other tangencies or simultaneous crossings are possible. On the compact phase circle the implicit function theorem continues the simple roots locally in q. Compactness excludes extra roots appearing away from these neighborhoods. Their cyclic order and direction cannot change without a collision or tangency. The artificial cut at ±π does not affect the circle count.

Inside the strip all earlier steps avoid seams, and 11π<η₆<15π. Write f(q,t)=η₆−13π. The cover proves f_q<−40 and f_tt<−700. The end slopes have opposite signs (positive on the left) uniformly in q, checked on 256 q intervals. Both end values are negative at q=1.999 and decrease thereafter. Thus the interior maximum is unique and strictly decreasing in q. At the lower q* bracket endpoint, f(q,t₀)>0 with t₀=0.61331198679858. At the upper endpoint, strong concavity gives

    max_t f(q,t) ≤ f(q,t₀)+f_t(q,t₀)²/1400 < 0.

This proves the bracket and the change from two crossings to none. The maximizing angle t* at q* lies within 10^(−10) radians of t₀ by opposite derivative signs at those bounds.

The fixed-q root isolator separately checks q=1.999, 2 and 2.001. It excludes a level or proves strict monotonicity and tests endpoint signs. Every retained root has a disjoint interval narrower than 10^(−11) radians. Starting at −π, the program updates one sheet index at each oriented crossing and checks cyclic closure. The two runs agree on all 118 ordered root labels and directions, with overlapping isolating intervals. These samples anchor the counts. The rectangle argument extends them throughout the band.

### Why the seventh sheet disappears

The two local solutions of f=0 have angular separation

    width(q) = C √(q*−q) + O(q*−q),
    C = 2√(2 f_q/f_tt) at (q*,t*),     0.78673 < C < 0.78674.

Indeed f_q≠0 allows q to be written as a smooth function of t. Its first derivative vanishes and its second derivative is −f_tt/f_q<0. Inverting on the two sides yields the displayed law. At the same point the product of the six primitive Jacobian determinants is in (37.964,37.965). Thus the return is locally invertible. The tangency belongs to the measured angle and the chosen wrap seam. It is not a singularity of T⁶ or evidence of an attractor bifurcation.

### Reproduction and scope

Run from the repository root with Python 3 and python-flint 0.9.0.

```bash
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open6_session_check_20261214.py
python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open6_session_check_20261214.py --alternate
```

The 112-bit run covers the band with 39147 accepted boxes. The 192-bit run uses seven initial subdivisions per strip and 33666 accepted boxes. Both use the same implementation. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open6_home_20261214.json` for enclosure data and source pins. DRAFT_REFERRAL_NOT_SENT to DYAD: verify the full-band transversality and seam convention before considering a first-block classification.

50 prior files and 71 distinct DYAD identities verified. One lifecycle proposal yields 72/155, leaving 8 lifecycle and 75 artifact identities. Global draft count 477/725 including three UNVERIFIED, 248 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
