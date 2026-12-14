# G3-B9.11b.40 — DYAD Lemma F

GPTATLASOWN10 · CLAIM 00292 · DRAFT_UNAPPLIED · parent 614b7a56c898cebbade36b61be7d02f60e24b839

Scientific freeze 41f14723bd7dab301a1e2f541476e76eadadfa99. DYAD v6.4.24 §6.17, Atlas v0.15. Keep L430 as sole proposed home, THM per L37 and L1037. Specify Q=|W|², B_s={Q≤s}, s₀,r>0 and forward invariance from PRIM-CTR. Keep the DF bound and all-order value contact. Restrict the upper separation estimate to a=C(x), b=x. No existence inference. Keep the SESSION refinement outside the owner node.

L999 is a reference in RER. OFN IMP-O10-04 and RRF I-32 preserve the scope. F1–F3 and the embedding have separate identities. Proof record v0.3 SHA-256 2e6c5c59a1fdfe6baa1702df8873b0d89664796d4f317313f239969b406a8ece matches L1035 and L1219. The earlier moving-frame argument is recorded in `evidence/atlas/corpus_review_20261130/g3b9_dyad_analytic_clock_bridge_home_20261214.json`.

### [THM] Owner result and scope audit

In raw coordinates let F=T⁶, Q(W)=|W|² and B_s={Q≤s}. Keep D1–D3: F analytic near B_{s₀}, 0<s₀≤1/400, ‖DF−I‖≤KQ there, 0<4r≤s₀ and 4rK≤1/2. PRIM-CTR makes B_r and B_{4r} forward invariant. The map C:B_r→B_{4r} commutes with F on B_r. No differentiability or continuity is assumed.

For any pair in B_{4r}, the segment estimate at step k gives a lower distance multiplier 1−Kq_k, with q_k the larger squared radius. Summing log(1−Kq_k)≥−2Kq_k using q₀≤4r and q_k≤2/k for k≥1 gives a lower multiplier c n^(−4K) through n steps. For the special pair C(x), x, commutation and all-order contact give the upper distance c_N(2/n)^(N/2). One N>8K suffices. This proves the adopted statement. The archival proof's candidate label predates adoption.

### [ALG] SESSION refinement — sharp cubic contact on the same ball

Keep D1–D3 and the selected analytic return with raw cubic g(z)=μ|z|²z, μ=a+ib, a=−1/2, b=−2√3/3 (L990). Replace all-order contact by C(z)−z=o(|z|³) as z→0. Then C=id on B_r. This uses the cubic structure beyond the radial estimate. It adapts the moving frame of batch 35 (analytic clock bridge, §2 of its SESSION argument) to the raw return, an arbitrary commuting map and the full D1–D3 ball.

At zero commutation forces C(0)=0 by strict contraction away from zero. Fix nonzero x∈B_r. Put x_n=Fⁿx, ρ_n=|x_n|, d_n=C(x_n)−x_n. By PRIM-CTR, ρ_n>0, ρ_n→0 and Σρ_n³<∞ since ρ_n²≤2/n for n≥1. Also d_n=o(ρ_n³). By commutation d_{n+1}=F(x_n+d_n)−F(x_n). Integrate DF along this segment. Analyticity gives DF=I+Dg+O(ρ³), and Dg varies by O(ρ_n|d_n|+|d_n|²) along it. Thus

    d_{n+1} = [I+Dg(x_n)+O(ρ_n³)] d_n.

Let E_n have columns x_n/ρ_n and its positive quarter turn. Write L for the quarter-turn matrix. The radial ratio is 1+aρ_n²+O(ρ_n³), and E_{n+1}ᵀE_n=I−bρ_n²L+O(ρ_n³). Rotation equivariance gives E_nᵀDg(x_n)E_n=ρ_n²Dg(1,0). For y_n=E_nᵀd_n/ρ_n³ this yields

    y_{n+1} = [I+ρ_n²M+O(ρ_n³)] y_n,
    M = Dg(1,0)−bL−3aI = [[0,0],[2b,1]].

With S=[[1,0],[−2b,1]], S⁻¹MS=diag(0,1). Hence v_n=S⁻¹y_n satisfies |v_{n+1}|≥(1−Aρ_n³)|v_n| for some A and all sufficiently large n. The tail product is positive by summability. Since v_n→0, d_n must vanish on the tail. The D2 lower multiplier ≥1/2 gives injectivity on B_{4r}, so d₀=0. This last step extends the local estimate back to each original x.

Sharpness: C=F satisfies the same domain and commutation requirements and has |F(z)−z|/|z|³→|μ|=√(19/12)>0. Big-O cubic contact alone therefore fails.

### [ALG] SESSION consequence — identity-tangent C³ centralizer as germs

Using also Lemma K (L992–994) and the smooth embedding E1 (L1050), every real C³ germ U fixing zero with DU(0)=I and UF=FU is a unique time map φ_X^s of that embedding. This argument uses the adopted smooth existence theorem, so it cannot serve as a proof of that theorem.

Write U=id+u, F=id+f. First take m=2 and then, after eliminating the quadratic, m=3. If u=P_m+o(ρ^m), Taylor's theorem for Du gives Du=DP_m+o(ρ^(m−1)). The commutation equation is

    u(x+f(x))−u(x) = f(x+u(x))−f(x).

Integrating the two derivatives gives DP_m g−Dg P_m=0 in degree m+2: the respective segments shift x by O(ρ³) and O(ρ^m), both o(ρ). This avoids assuming a fifth derivative of U. Lemma K forces P₂=0 and P₃=sg for a unique real s. E1 gives φ_X^(−s)=id−sg+O(ρ⁴), commuting with F. The composite φ_X^(−s)∘U therefore has little-o cubic contact and commutes with F. Shrink to a D1–D3 ball on which all germ identities hold and the composite takes B_r into B_{4r}, possible by tangency. The preceding argument gives U=φ_X^s. Conversely every fixed real time defines such a germ because X vanishes at zero and has zero linear part. No assertion about general linear parts, analytic convergence or a classification below C³ follows.

### Reproduction and follow-up

Run `python -B evidence/atlas/corpus_review_20261130/g3b9_dyad_flat_centralizer_session_check_20261214.py` with SymPy. Eight exact algebra checks passed, including bracket ranks 6/6 and 7/8 in degrees two and three. The analytic estimates require separate review. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_flat_centralizer_home_20261214.json` for pins and output.

DRAFT_REFERRAL_NOT_SENT to DYAD: check the summable raw-frame remainder, the injectivity extension and the derivative-level commutator before considering a scoped refinement of L1561. No modification of the adopted node, no general finite-regularity closure.

40 verified prior DYAD files and 61 prior distinct identities. Adding L430 leaves 93/155 (3 claim/local, 15 lifecycle, 75 artifacts). Global draft count 467/725 including three UNVERIFIED, 258 remaining including RECOG165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY.
