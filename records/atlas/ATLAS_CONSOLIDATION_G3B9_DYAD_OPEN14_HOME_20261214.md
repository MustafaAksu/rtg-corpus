# G3-B9.11c.14 — DYAD OPEN 14 branchwise wedges

GPTATLASOWN10 · CLAIM 00327 · DRAFT_UNAPPLIED · parent 0617bdae67f2998e044c20eacda0a91106540e5d

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. Atlas v0.15, DYAD v6.4.24. Retain L556 OPEN 14 ACTIVE and optional. DYAD L291–293 gives no complete historical wedge specification. Keep the SG-8 test below separate from historical footprint identification and the adopted OPEN 11 closure.

### [ALG via IA] SESSION — two explicit pre-crossing wedges

Take (ρ₀,η₀)=(0,q), 0<q≤2, and iterate the lifted primitive map T. The variable q here is an initial angle. Call n an exit when ρ_{n−1}<0, sin η_{n−1}<0 and ρ_n≥0 (SG-8). Equivalently ρ_{n−1}<0≤ρ_n because ρ_n=ρ_{n−1}−sin η_{n−1}. The pre-crossing point has index n−1 and the landing has index n. This is the indexing of the recovered bulk source L127–175. Let Q_j=ρ_j²−ρ_jη_j+η_j² and Θ_j=Arg(ρ_j+exp(2πi/3)η_j).

For the first two exits the division is exhaustive. Each boundary belongs to the earlier exit step by the non-strict landing inequality. The displayed parameters are rounded. The JSON contains rational brackets and interval evaluations.

| Parameter | First exit | Second exit |
|---|---:|---:|
| 0 < q ≤ a | 4 | 10 |
| a < q ≤ b | 4 | 11 |
| b < q ≤ c | 5 | 11 |
| c < q ≤ 2 | 5 | 12 |

Here a≈0.900491593245473 is the zero of ρ₁₀, b≈1.260214202563477 that of ρ₄ and c≈1.628065253577375 that of ρ₁₁. Each is unique in (0,2] with strictly negative slope at the root. The zero of ρ₄ agrees with the local OPEN 18 bracket. No equality with the historical footprint predicate or NUMGEN's η₆−q zero is assumed.

On every listed branch, both the pre-crossing and landing states for both exits satisfy Q′>0 and Θ′<0. Their η lies in (−π,0). For the two pre-crossing angles combined the tight enclosing interval in degrees is

    Θ_min ≤ Θ_pre < −60°,     Θ_min ≈ −117.534086508430058°.

The lower end occurs at q=a just before the second exit (step 9). The upper end is approached as q tends to zero. This concerns the angular coordinate only. No comparison with Q_c or global chirality claim follows.

### Transition check

For the landing energy at the second exit, the derivative sign on every branch does not imply global monotonicity. At a and c there are strict downward jumps. The first landing also drops at b. The step-11 second landing is continuous through b.

| Boundary | Landing index at boundary | Q at boundary | Q limit from right |
|---|---:|---:|---:|
| a | 10 | 0.185053540 | 0.179571451 |
| b | 4 | 0.317945051 | 0.302227545 |
| c | 11 | 0.252927603 | 0.242837794 |

The exact comparisons use enclosures at the isolated roots for n and n+1. Direct counterexamples also use the rational pairs (0.90049,0.90050) and (1.62806,1.62807). Nevertheless the global maximum of the second landing energy is Q₁₂(2)≈0.264432515216041. Compare the three endpoint candidates at a, c and 2 using the proven within-step derivative signs. This separates the maximum assertion from any stronger global monotonicity reading. The scoped OPEN 11 text is unchanged.

### Coverage and proof

For q≥1/1000 isolate the three roots by 65 rational bisections each with strict endpoint signs. Split the whole interval at all six bracket endpoints. On closed subintervals the code propagates the orbit at the midpoint and encloses the tangent by applying DT on each current state enclosure. The next state enclosure is the midpoint orbit value plus the interval derivative times the symmetric parameter offset. This is a mean-value inclusion. The rational endpoint cursor verifies adjacency and exhaustion in each of the seven pieces. Failed tests require both children, with a fatal width cutoff.

The cover checks negative ρ at 1,2,3,8,9 and positive ρ at 5. Either ρ₆>0 or ρ₇<0 excludes any additional exit between 5 and 8. For 4,10,11 it checks the appropriate sign outside the corresponding root box and strict negative derivative throughout that box. Step 12 is positive where required. On root boxes both adjacent choices are tested for the derivative and angle bounds. In particular the calculation checks the signs of

    Q′=(2ρ−η)ρ′+(2η−ρ)η′,     A=ρη′−ηρ′,     Θ′=√3 A/(2Q).

The negative η intervals exclude the Arg cut and zero. At a pre-crossing E=η<0, the ratio ρ/η is positive and strictly increasing within the stated step since its derivative is −A/η². The angle is Arg(1/2−ρ/η−i√3/2). Thus only the first-exit ratio endpoints at b,2 and second-exit endpoints at a,c,2 are needed. Their largest value is ρ₉(a)/η₉(a)≈0.951479329275579. The two ratios tend to zero at the origin by the linearized recurrence.

### Removing the origin singularity

For 0≤q≤1/1000 use R=ρ/q, E=η/q with continuous extensions and u=R′, v=E′. Let x=qR, y=qE. The scaled map is (R−S,E+B−S), with

    B=R∫₀¹ exp(tx) dt,   S=E sinc(y),
    B′=exp(x)u+R²∫₀¹ t exp(tx) dt,
    S′=cos(y)v−q E³∫₀¹ t² sinc(ty) dt.

For |y|<1 use 1−y²/6≤sinc(ty)≤1, and enclose exp(tx) over 0≤t≤1. The weighted integrals use masses 1/2 and 1/3. The scaled linear limit evolves by (R,E)↦(R−E,R), starting at (0,1). Thus R vanishes at q=0 for steps 3 and 9 and E vanishes there for steps 4 and 10. The interval test proves their respective derivatives negative, giving strict signs for q>0. It verifies both exits and excludes earlier ones, including ρ₇<0. It checks Q′/q and A/q² directly, avoiding cancellation at the origin. This local step supports only the stated exit observables.

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_open14_session_check_20261214.py 128` and repeat with 192 using python-flint 0.9.0. One versus five starting subdivisions per piece give 2344 and 2379 accepted boxes beyond the scaled origin test. All three brackets agree. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open14_home_20261214.json`. DRAFT_REFERRAL_NOT_SENT. Independent review should check the exit convention, scaled bounds and one-sided jumps.

57 prior files and 78 distinct DYAD identities verified. One lifecycle proposal yields 79/155, leaving 1 lifecycle and 75 artifact identities. Global draft count 484/725 including three UNVERIFIED, 241 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
