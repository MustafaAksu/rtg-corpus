# G3-B9.11b.35 — DYAD-THM-ANALYTIC-CLOCK-BRIDGE

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00277  
Parent 1e4c558a91573f85228b988663ae54189606697e · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L429. State involutivity and the §6.15 common domain explicitly. Keep the analytic proof separate from smooth F1 and from the proposed finite-regularity results below.

## Adopted bridge and evidence

[THM] DYAD v6.4.24 §6.15 L972–978. Let R be a real-analytic involution germ fixing 0 with DR(0)=−I and RF=FR for F=T⁶. All compositions are on a common neighborhood as in §6.15. Corollary U identifies the formal Taylor series of R with the unique formal involution R₀ commuting with F and having linear part −I. Since R₀ commutes formally with T, every Taylor coefficient of RT−TR vanishes. Analyticity gives equality near 0. For smooth germs that argument alone gives flatness. The owner smooth proof F1 uses Lemma F.

The archived OPEN19 v1.2 proof record matches SHA-256 6749df1126b36453f1f860dd797a872f291fcc7926412225f839acfb2e60e1c6. The .22 and .23 theorem and proof match .24. The historical .12 tag is UNVERIFIED. RRF v0.9 I-54 retains that pin. FMS and RER are references. No analytic existence, convergence of R₀, equivalence of factor contracts, or physical realization follows.

## SESSION proposition — C³ suffices

[THM] [SESSION] For the same selected T and local germ hypotheses, replace real analyticity by C³. Then RT=TR. The following proof uses the NF6 chart and contraction, without the smooth embedding.

### 1. Contact through degree three

Conjugate both maps into the analytic NF6 chart, reusing T,F for the conjugates. Write J for positive quarter-turn, τ=2√3/3, B=−I/2−τJ. The return is

F(x)=x+G(x)+O(|x|⁵),   G(x)=|x|²Bx.

In particular the quartic term vanishes here. The fixed finite chart need not make F odd at all orders. For any C³ involution U with DU(0)=−I commuting with F, write U(x)=−x+P₂(x)+P₃(x)+o(|x|³). To compare degree four, subtract U(x) on both sides. By segment integration with bounded second derivative,

U(Fx)−U(x)=−G(x)+DP₂(x)G(x)+O(|x|⁵),

F(Ux)−U(x)=−G(x)+DG(x)P₂(x)+O(|x|⁵).

These are expansions of increments. No fourth derivative of U is required. The equation DP₂ G−DG P₂=0 has trivial quadratic kernel. In the two component bases (x²,xy,y²), with quartic coefficients ordered by descending x power in each output component, the first six rows of the 10×6 matrix have determinant 6859/432. Hence P₂=0. Now U²(x)=x−2P₃(x)+o(|x|³) gives P₃=0.

### 2. Cubic contact implies equality

Let U,V be two such involutions. On a sufficiently small forward-invariant disk all germ identities hold and all images used below lie in the chart. Set x_n=Fⁿx, r_n=|x_n|>0, d_n=U(x_n)−V(x_n)=o(r_n³). By NF-REM, r_n→0 and Σ r_n⁴<∞. Each segment between the two images is within o(r_n³) of −x_n. Integrating DF there gives

d_{n+1}=[I+DG(x_n)+O(r_n⁴)]d_n.

Indeed DG is even and quadratic, and the analytic return remainder has derivative O(r_n⁴). In the orthonormal frame E_n with first column x_n/r_n and second column Jx_n/r_n, the angular step is −τr_n²+O(r_n⁴), and r_{n+1}/r_n=1−r_n²/2+O(r_n⁴). Consequently y_n=E_nᵀd_n/r_n³ obeys

y_{n+1}=[I+r_n² M+O(r_n⁴)]y_n,   M=[[0,0],[−2τ,1]].

The fixed matrix S=[[1,0],[2τ,1]] gives S⁻¹MS=diag(0,1). For v_n=S⁻¹y_n the smallest singular value of the unperturbed step is 1, so |v_{n+1}|≥(1−C r_n⁴)|v_n|. Shrink the disk so every factor exceeds 1/2. Their product is positive since Σ r_n⁴ converges. Yet v_n→0 by cubic contact. Therefore d₀=0 for every sufficiently small x.

### 3. Clock transfer

Take U=R and V=TRT⁻¹. The local inverse exists, T commutes with its sixth iterate and both involutions have derivative −I. Step 2 gives U=V, hence RT=TR as germs.

## SESSION counterexample — C² with locally Lipschitz second derivative

[THM] [SESSION] This direction uses DYAD-THM-SMOOTH-EMBEDDING E1–E4. Let φᵗ be its local flow in raw W coordinates, F=φ¹, and Rₛ=T³φ^(−1/2). By E2 the pushforward T_*X equals X: it has zero linear part and time-one map TFT⁻¹=F. Thus T and Rₛ commute with the local flow. Work on small neighborhoods where all bounded times below are defined.

### 1. Orbit label

The smooth field is X(x)=G(x)+O(|x|⁴). In polar coordinates its equations are

dr/dt=r³(−1/2+r a),   dθ/dt=r²(−τ+r b),

with smooth bounded a,b on the closed polar collar after shrinking. The radial speed is strictly negative. Hence

dθ/dr=2τ/r+H(r,θ),   H=(b−2τa)/(−1/2+ra).

Define α(x) modulo 2π as the limit of θ−2τ log r along the forward flow. It exists since H is bounded. It is constant along that flow and α=θ−2τ log r+O(r). As T is tangent to rotation by π/3, evaluating the difference of labels along the common forward flow gives α(Tx)=α(x)+π/3 modulo 2π exactly. Similarly α(Rₛx)=α(x)+π.

For clarity, derivatives of the label on the punctured disk satisfy Dʲα=O(r^(−j)) for j=1,2,3 in local lifts. To see this, integrate to radius ρ=ru, 0<u≤1. Write θ(ru)=θ+2τ log u+v(u). Then

v(u)=r∫₁ᵘ H(rs,θ+2τ log s+v(s)) ds.

The integral operator on continuous v on [0,1] is a contraction for small r. Its parameter and v derivatives through order three are bounded by differentiation under the integral, since the oscillatory log s is independent of r,θ and all H derivatives are uniformly bounded. The fixed point therefore has bounded parameter derivatives by the implicit function theorem. Use α=θ−2τ log r+v(0) and the polar chain rule.

### 2. Involution and noncommutation

Put b₀(x)=cos α(x), R(x)=φ^{b₀(x)}(Rₛx) for x≠0 and R(0)=0. Flow invariance gives b₀(Fx)=b₀(x) and b₀(Rx)=−b₀(x). Thus R²=id and RF=FR. On the other hand RTx and TRx are flow shifts of the same point RₛTx by cos(α+π/3) and cos α. The shifts differ arbitrarily close to zero, for instance along a ray where α approaches 0 modulo 2π on a subsequence. Strict radial decrease makes the resulting points distinct. Shrinking to B₀∩R⁻¹(B₀) gives the involution domain convention.

### 3. Regularity

For fixed |t|≤1 the displacement φᵗ(y)−y vanishes to spatial order three, uniformly with its time derivatives. This follows by smoothness and the identical spatial jets through order two for all t. Its mixed derivatives with j≤3 spatial derivatives are O(|y|^(3−j)). Composing with Rₛx and b₀(x), whose derivatives of order j are O(r^(−j)), yields Dʲ(R−Rₛ)=O(r^(3−j)) for 0≤j≤3 off zero. The first two derivatives extend continuously with zero difference at zero. The third is bounded on the punctured ball, hence the second is locally Lipschitz by segment integration, splitting segments that cross zero.

The difference along x=ru, |u|=1, divided by r³ equals −cos(α(ru))G(u)+O(r). Since α(ru)=arg u−2τ log r+O(r) and G(u)≠0, this has distinct subsequential limits. Thus R is C^{2,1} with DR(0)=−I but lacks a cubic Taylor jet. This counterexample is for the selected return, conditional on its adopted embedding. It does not challenge the analytic or smooth theorems.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_analytic_clock_bridge_session_check_20261214.py` with SymPy. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_analytic_clock_bridge_home_20261214.json` for exact matrix data, source excerpts and 23 checks.

The 23 symbolic checks verify algebraic components only. The estimates, domain restrictions and flow construction require independent mathematical review. Both SESSION results DRAFT_REFERRAL_NOT_SENT. No new RID, formal-centralizer disposition, owner edit, repin, adoption or original-finding closure.

[OPEN] DYAD 57/155 draft dispositions, 98 remaining (8 claim/local, 15 lifecycle, 75 artifacts). Inherited 461 + 1 = 462/725 including three UNVERIFIED cases. Remaining 263 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-ALG-CENT-KERNEL.
