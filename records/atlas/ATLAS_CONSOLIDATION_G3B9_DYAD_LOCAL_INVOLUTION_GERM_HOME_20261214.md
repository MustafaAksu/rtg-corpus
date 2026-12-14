# G3-B9.11b.34 — DYAD-THM-LOCAL-INVOLUTION-GERM

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00275  
Parent eb90b6ea9bfcd61b81ec9aecd2d77267d3bbd25d · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L423 with the owner thresholds C¹ for T and C³ for T⁶. State the common composition domain and specify that DR(0)=−I identifies a derivative, not the raw sign map. Qualify the FMS L969 shorthand by clock. Keep the lower-regularity proof separate pending review.

[THM] DYAD v6.4.24 §6.15 L945–970. The selected primitive map is T(ρ,η)=(ρ−sin η, η+exp(ρ)−1−sin η) in the lifted plane. Write F=T⁶. For Φ=T or F take an open neighborhood V of 0, R:V→V with R²=id, V_Φ=V∩Φ⁻¹(V), D_Φ=V_Φ∩R⁻¹(V_Φ). Require 0 in the interior of D_Φ and RΦ=ΦR there. This is a local hypothesis on both compositions.

## Adopted statement

| Clock | Regularity | Domain restriction | Conclusion |
|---|---|---|---|
| T | C¹ | V inside the open strip abs(η)<π | R(0)=0 and DR(0)=±I |
| T⁶ | C³ | V contained in U_T∪{0} | R(0)=0 and DR(0)=±I |

Commutation at zero first places R(0) in the fixed set of Φ. The lifted fixed points of T have ρ=0, η∈πℤ. Only the origin belongs to the strip. A nonzero fixed point of F would be periodic under T with period dividing six, excluded by PRIM-CTR on the tube. Thus L=DR(0) satisfies L²=I. The domain assumption cannot be replaced by an implicit use of R(0)=0.

For T, in the W frame the linear map is rotation by π/3. Its real commutant consists of complex multiplications. Only ±I square to I. For F, the adopted proof compares cubic Taylor terms with a little-o remainder for C³. Both clocks give the local dichotomy below.

## SESSION regularity refinement

[THM] [SESSION] Under precisely the same six-step domain assumptions, C¹ suffices for the full dichotomy. More generally, an invertible derivative of a commuting germ fixing zero must be a rotation in the W frame.

Write W=X+iY, J(X,Y)=(−Y,X), B=−I/2−(2√3/3)J and G(v)=|v|²Bv. The exact return has F(v)=v+G(v)+O(|v|⁴). The script derives this cubic directly by iterating the lifted map six times through degree three.

### Short proof for C¹

Let d=F(v)−v. For small v the entire segment v+td, 0≤t≤1, lies in V and tends uniformly to 0. Hence

R(F(v))−R(v)=∫₀¹ DR(v+td)[d] dt=LG(v)+o(|v|³).

Continuity of DR at zero controls the error by sup ‖DR(v+td)−L‖ times |d|. On the other side,

F(R(v))−R(v)=G(R(v))+O(|R(v)|⁴)=G(Lv)+o(|v|³).

Commutation and homogeneity give LG(v)=G(Lv) for every v. No second or third derivative of R is used.

### Linear classification

For invertible L, the cubic equation implies (BL)⁻¹LB v=(|Lv|²/|v|²)v for all nonzero v. A linear map preserving every real line is scalar, as comparison on a basis and its sum shows. The scalar is positive. Its square is 1 by determinants, hence it equals 1. Thus L preserves the norm and commutes with B. The nonzero coefficient of J forces L to be a rotation. Involutivity then leaves only I and −I. With a real cubic coefficient instead, orthogonal reflections would pass this test.

### Germ dichotomy

On an R-invariant neighborhood obtained by shrinking a neighborhood B₀ to B₀∩R⁻¹(B₀), define Θ=(id+R)/2 for L=I and Ψ=(id−R)/2 for L=−I. In the first case DΘ(0)=I and Θ∘R=Θ. Local injectivity gives R=id near zero. In the second case DΨ(0)=I and Ψ∘R=−Ψ. The inverse function theorem gives local C¹ conjugacy to −I, retaining Cᵏ regularity if supplied.

### Derivative-only variant

[ALG] [SESSION] The equation LG=G∘L needs only differentiability of R at zero. Keep commutation on a neighborhood and R(0)=0. For fixed v and t>0 put n=⌊t/ε²⌋. The rescaled map F(εy)/ε=y+ε²G(y)+O(ε³) uniformly on bounded sets. Its first n iterates converge after rescaling to the flow φ_t of y′=G(y), also for starting points tending to v.

For detail, choose a closed ball containing the trajectories from v and Lv up to time t in its interior. Their norms decrease since d|y|²/dt=−|y|⁴. On this ball the one-step error versus the flow is O(ε³), since the Euler error is O(ε⁴). With Lipschitz constant H for G, the error satisfies e_{k+1}≤(1+Hε²)e_k+Cε³. Iteration gives e_k≤exp(Ht)(e₀+Ctε), which tends to zero and prevents a first exit. The floor in n costs O(ε²) in time. Thus the original points remain in the common domain for small ε.

Apply R Fⁿ=Fⁿ R at εv, divide by ε and pass to the limit. Differentiability at zero gives Lφ_t(v)=φ_t(Lv). The right derivative at t=0 yields LG(v)=G(Lv). For an involution the chain rule gives invertibility. Only the derivative conclusion is claimed at this regularity. The local inverse-function argument above uses C¹.

## Scope and receivers

Raw −I fails exact primitive commutation because T(−x)+T(x)=(0,2(cosh ρ−1)). The finite chart involution S_h=h₆(−I)h₆⁻¹ has derivative −I and finite-order commutation. The fixed-chart degree-ten witness rules out exact sign symmetry of its delivered return. Formal uniqueness, analytic clock transfer and the smooth existence result E4 are separate owner results. This proof neither constructs a new commuting involution nor identifies the factor contracts EF=TE and EF=T⁶E. No physical exchange follows.

RRF v0.9 L422/563 preserves the historical DYAD v6.4.12 reference and C³ six-step statement. FMS v0.6.4 L92 abbreviates the regularity gate. Atlas L969 should distinguish the clocks when reporting the adopted result. Its historical existence line must be read with the later smooth E4 result. The proposed C¹ extension does not promote the FMS rank-two conclusions. The current DYAD domain and proof are the scientific basis. Direct .12/.18 tag reads were unavailable. The .22/.23 counterparts of L953–963 match .24.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_local_involution_germ_session_check_20261214.py` with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_local_involution_germ_home_20261214.json` for exact coefficients, source excerpts and 24 checks.

The 24 exact checks cover the jet and algebraic identities. The limit, domain and regularity proofs are analytic. No independent receiving verdict or historical review replay. C¹ refinement and derivative-only variant DRAFT_REFERRAL_NOT_SENT. No new RID, formal or analytic disposition, adoption, owner edit, source repin or original-finding closure.

[OPEN] DYAD 56/155 draft dispositions, 99 remaining (9 claim/local, 15 lifecycle, 75 artifacts). Inherited 460 + 1 = 461/725 including three UNVERIFIED cases. Remaining 264 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-THM-ANALYTIC-CLOCK-BRIDGE.
