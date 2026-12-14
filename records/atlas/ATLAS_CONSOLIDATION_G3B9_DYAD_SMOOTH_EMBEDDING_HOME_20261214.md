# G3-B9.11b.42 — DYAD smooth embedding

GPTATLASOWN10 · CLAIM 00296 · DRAFT_UNAPPLIED · parent 208565d7b19884c3811c6d89cb0519bfd41d71af

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. DYAD v6.4.24 §6.17, Atlas v0.15. Keep L432 as sole proposed home. Preserve E2 restricted to DX′(0)=0. Specify E3 uniqueness among identity-tangent roots for each fixed m≥1 and E4 uniqueness among smooth F-commuting involutions fixing zero with derivative −I. Replace OFN no-receipt wording by RECEIVED — used (N14, IMP-O10-06/07). Keep FMS NOT RECORDED. Distinguish GEN direct use from a receipt. Keep the new obstruction out of the adopted node.

Of 13 indexed occurrences, only L432 is a home. DYAD L1165–1167 and OFN L1306–1308 support the receipt correction. RRF L207 and RER L917 retain the restricted E2. GEN L1170 records use. FMS L81–82 predates existence. Preserve the stale diagnostic. No carrier or physical realization follows.

### [THM] Owner result and verification boundary

E1 realizes the formal logarithm by a smooth Borel field. Its time-one map G∞ and F have equal jets by the finite-jet ODE. P2-b controls the domains of the inverse branches of G∞ⁿ along the segments between G∞(Fⁿx) and F(Fⁿx). The successive corrections are summable on a fixed ball. P3-a bounds derivatives by polynomials in n. In P3-b/c the integral for each increment of G∞^(−n)Fⁿ retains a flat factor after differentiation. With α=c₁/a the order-ℓ loss is Eℓ=(8α+1)ℓ+2α. Taking N_k=ceil(2E_k+3) gives decay at least n^(−3/2) for ℓ≤k on that same ball. The resulting smooth conjugacy pulls the Borel field back to X. The other proposed sequence F^(−n)R∞Fⁿ remains unproved.

E2 in the adopted text assumes DY(0)=0 for a competing smooth field. This licenses the formal logarithm argument, followed by Lemma F on a common ball for the relative flow. The linear equality exp(DY(0))=I alone does not suffice. E3 uses E1 and conditional F3 for identity-tangent roots. E4 uses the half and sixth roots, F2 and the lifted domain convention. Neither E3 nor E4 requires the strengthening below.

### [ALG] SESSION — the chosen return forces zero linear part

Claim for review: every real autonomous C³ field Y whose local time-one map is this F equals the adopted X as a germ. First prove the linear obstruction, which suffices with the adopted E2 for smooth fields. The argument is specific to the nonzero lattice coefficient. FMS R3 (L48,128) motivates the test for T. Here the equation uses only its sixth iterate F.

The origin is an isolated fixed point of F by PRIM-CTR. Its short Y-orbit consists of fixed points of F by the flow law, hence Y(0)=0. Transport Y as a vector field to the finite normalizing chart h of DYAD L776–784. In this chart, writing F for the transported return,

    F(z)=z+g(z)+p(z)+O(|z|⁶),
    g=μ z² z̄,   p=a₃₂ z³ z̄² + a₀₅ z̄⁵,
    a₀₅=−49/8640−307i√3/25920 ≠ 0.

The linear derivative of h is I. The raw fifth coefficient cannot be used in place of a₀₅. Write Y=Lz+P₂+P₃+o(|z|³), with real-linear L. Flow invariance is Y(F(z))=DF(z)Y(z). For f=F−id, expand Y(z+f)−Y(z) by integrating DY along the segment. The second-order remainder is O(|f|²)=O(|z|⁶), and the Peano remainder of DY times f is o(|z|⁵). The analytic return gives Df=Dg+Dp+O(|z|⁵). Thus in degrees 3, 4 and 5, writing B(U,V)=DU V−DV U,

    B(L,g)=0,    B(P₂,g)=0,    B(P₃,g)+B(L,p)=0.

For Lz=c z+d z̄, the z³ coefficient of B(L,g) is −μ conjugate(d), forcing d=0. The z²z̄ coefficient then forces Re c=0. Thus Lz=iωz with ω real. Degree four gives P₂=0 by Lemma K. Every term of B(P₃,g) contains a factor z in the complex component, including the conjugate contribution μz² conjugate(P₃). The pure z̄⁵ coefficient of B(L,p) is 6iωa₀₅. Hence ω=0. This rules out the rotation ambiguity for this return without assuming Y commutes with T or any formal logarithm for nonzero linear parts. For smooth Y, E2 now applies.

### [ALG] SESSION — extension to C³ fields

With L=0, Lemma K at degree five gives P₃=sg. The time-one map of a field sg+o(|z|³) has cubic sg by integration along z(t)=z+O(|z|³) uniformly for 0≤t≤1. Therefore s=1. In raw coordinates the difference Z=Y−X is o(|W|³) and satisfies Z(FW)=DF(W)Z(W).

For clarity the derivative argument is given directly, adapting the frame used in batch 40. Let W_n=FⁿW≠0, r_n=|W_n| and E_n the orthonormal radial and positive angular frame. PRIM-CTR implies Σr_n³<∞. Write μ=a+ib. The radial ratio is 1+ar_n²+O(r_n³) and the angle increment is br_n²+O(r_n³). Thus y_n=E_nᵀ Z(W_n)/r_n³ obeys

    y_{n+1}=[I+r_n² M+O(r_n³)]y_n,     M=[[0,0],[2b,1]].

Indeed M=Dg(1,0)−b Rot₉₀−3aI. Conjugation by S=[[1,0],[−2b,1]] gives S⁻¹MS=diag(0,1). The norm of S⁻¹y_n loses at most a factor 1−C r_n³ per step on a sufficiently late tail. Its product stays positive, whereas y_n tends to zero. Hence the tail vanishes, and invertibility of DF near zero gives Z(W)=0. This proves the claimed germ statement subject to review. It does not imply analytic convergence, nor address nonautonomous embeddings.

### Reproduction and follow-up

Seven L1228 record hashes verified. Re-executed dyad_open20_p3a_check.py in scratch. Its eight gates passed, four negative controls failed as intended and output matched L1229 byte for byte. The P3-b/c and integration scripts and JSON outputs were not located as standalone files in the draft parent. Their reruns are UNVERIFIED. L1592 is an owner report.

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_smooth_embedding_session_check_20261214.py` with SymPy. The first three real bracket ranks are 3,6,7. The quintic forcing raises the last rank to 8. Removing the lattice term gives zero obstruction. The separate exponent test covers 455 parameter/order pairs. These checks cover finite algebra only. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_smooth_embedding_home_20261214.json`.

DRAFT_REFERRAL_NOT_SENT to DYAD: review the linear obstruction first, then the C³ extension separately. Keep the adopted E2 scope until owner action. No change to the original review or its valid warning about the exponential map.

42 verified prior files and 63 distinct DYAD identities. Adding L432 leaves 91/155 (1 claim/local, 15 lifecycle, 75 artifacts). Global draft count 469/725 including three UNVERIFIED, 256 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
