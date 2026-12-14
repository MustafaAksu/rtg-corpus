# G3-B9.11c.09 — DYAD OPEN 12 saddle geometry

GPTATLASOWN10 · CLAIM 00317 · DRAFT_UNAPPLIED · parent 658b557f46ecb7085f104aa8ff4d5cdd238c187b

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24, RECOG v0.3.27. Retain OPEN 12 PARTIAL at D2.L3 L556. Preserve RECOG ownership of the imported negative branch and first encounter. Separate existence of later encounters from their global classification. The stable set and general large-amplitude dynamics remain open.

### [ALG via IA] SESSION — 115 later encounters on a finite outward arc

Assume the primitive map T of DYAD L438–440. Write D=det DT and C₀={D=0}. On the positive unstable branch of P₂, from P₂ up to and including T⁴³γ(10⁻¹⁵) in the outward parametrisation below, there are exactly **116** encounters with C₀. They have disjoint ρ enclosures, hence remain distinct on the cylinder. Every crossing is transverse and every source point is a Whitney fold of T.

| Fundamental segment k | 0–36 | 37 | 38 | 39 | 40 | 41 | 42 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Crossings of D=0 | 0 | 2 | 2 | 4 | 4 | 26 | 78 |

The first enclosure lies inside RECOG-THM-P2-C0-FIRST's B*. The next crossing is isolated by

    1.52809391858 < ρ₂ < 1.52809391862
    10.7148457971 < η₂ (lifted) < 10.7148457973.

D goes from positive to negative at the first encounter and back to positive at the second. Directions alternate throughout. The 116 fold scalars have 61 negative and 55 positive signs, distinct from the crossing-direction test. These counts concern a continuum of initial points along a branch. They do not count successive hits by one orbit.

### Local graph and outward order

Set a=η−π, φ=(1+√5)/2 and (ρ,a)=s(1,φ)+w(1,−1/φ). The lifted map in these translated coordinates is (ρ+sin a, a+sin a+exp ρ−1). The derivative at zero is invertible with eigenvalues φ² and φ⁻². The local unstable manifold theorem supplies a C¹ graph w=w(s) through zero with w′(0)=0. Denote the corresponding lifted point by γ(s).

Let ε=10⁻¹⁵, c=10⁻¹⁴. On |s|,|w|≤3ε the certificate checks D>0 and for every tangent (1,m), |m|≤c, its image (U,V) in eigen-coordinates satisfies

    2.618 < U < 2.619,    |V| < c U.

Indeed for the transported physical vector (u,v), U=(v+u/φ)/(φ+1/φ) and V=(φu−v)/(φ+1/φ). Start with a sufficiently short positive graph inside this cone. Its image is a graph by U>0, agrees with the old one as a germ and extends it by local invariance (start inside the backward-invariant local arc). Each nested forward image extends the horizontal range by a factor at least 2.618 until truncated at 3ε. No vertical exit is possible before truncation since |w|≤cs by integration. This establishes the required graph size without assuming a numerical local manifold radius.

Write Tγ(ε)=γ(b). Integration gives 2.618ε<b<2.619ε. The initial arc to γ(ε) is regular. Follow it by the segments Tᵏγ([ε,b]), k=0,…,42. Endpoints agree by construction. This defines outward continuation without any global injectivity assumption. The program covers each k≥1 on the larger interval [ε,2.619ε], with every root strictly below 2.618ε and above ε. The initial arc and k=0 lie entirely in the local box.

### Exhaustion and fold checks

Use z=s/ε. Each integer pair lo,hi in the certificate brackets z after division by 10¹⁵. Enclose w by ±cs and w′ by ±c, transport both state and tangent by the exact recurrence using Arb. For a tangent (u,v) with respect to s, the derivative of D with respect to z is ε[(exp ρ−1)sin(a)v−exp(ρ)cos(a)u].

The adaptive subdivision verifies consecutive closed intervals by an integer cursor. Exclude intervals where D avoids zero. Group consecutive candidates and require opposite endpoint signs and a strict common derivative sign on each whole group. This proves existence and uniqueness there, and excludes tangencies and endpoint ambiguity. Unresolved tests abort. At each root DT has rank one with kernel direction (cos η,1). The separate scalar dD(kernel)=exp(ρ)cos²η−(exp(ρ)−1)sin η excludes zero, the planar fold criterion used at RECOG L964–973. All pairs of radial enclosures are checked for separation.

### Scope

The calculation starts from the primitive equations. The imported negative-branch proof and original RECOG certificate were not rerun. No claim concerns the continuation past the stated endpoint, infinite recurrence, the global stable manifold, or a classification of large-amplitude trajectories.

### Reproduction

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open12_session_check_20261214.py 128` and repeat with 192 using python-flint 0.9.0. The two runs use one and seven starting subdivisions below 2.618, respectively. They checked 45815 and 45717 terminal boxes. All 116 parameter brackets and corresponding coordinate, slope and fold enclosures overlap across runs. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open12_home_20261214.json`. DRAFT_REFERRAL_NOT_SENT. Independent review should verify the graph extension and outward ordering.

52 prior files and 73 distinct DYAD identities verified. One lifecycle proposal yields 74/155, leaving 6 lifecycle and 75 artifact identities. Global draft count 479/725 including three UNVERIFIED, 246 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
