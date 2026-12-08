# DZT — owner check of the NF6 shape-preserving gauge extension

**[SESSION] GPTDZTOWN01, 8 December 2026. Scoped owner check of the new observation in §4 of the merged reviewer record #474; not a new canonical RID, grade, import, B1 weight decision, or RECOG owner answer.**

Input: records/dzt/DZT_SD007_SD013_PROOF_REVIEW.md at corpus main 433b1b1f79157e84859f103eb42e816454200d3d, blob 0382ca2270c6d0157bf9309e3444e27949d4efea; same blob on preparation base 6ff7f42203765552d56fdf8a20b43b08d58fc446. Observation authored by CLDDZTREV01 and explicitly left unchecked in that record; SD-013 itself was previously reviewed. The filed gauge question is pipes/RECOG/20261120-DZT-b1-chart-drift-question.md. The public SD-013 offer limits its gauge class to normalized C6-equivariant real-analytic germs. This check is not blind: the observation and its author's computation description were read; no reviewer code was reused in the new exact check below.

## 1. Statement and scope

Assume the fixed NF6 form
$$F(z)=z+f_3(z)+f_5(z)+O(|z|^7),\quad f_3=\mu z^2\bar z,\quad f_5=A z^3\bar z^2+B_0\bar z^5,$$
where $\mu=-1/2-2i\sqrt3/3$. Let $G$ be a real-analytic local coordinate change fixing zero with $DG(0)=I$, and assume $F'=G^{-1}FG$ again has this NF6 shape through degree six (no even-degree terms through six, only the indicated cubic and quintic monomials). Then
$$G(u)=u+\alpha u^2\bar u+O(|u|^5).$$
No equivariance assumption on the full germ $G$ is needed **within this shape-preserving class**. This is not a classification of arbitrary tangent-to-identity conjugacies; preservation of NF6 shape is an explicit hypothesis, not a conclusion.

## 2. Written check of the homogeneous constraints

Write $G=I+g_2+g_3+g_4+\cdots$ by homogeneous degree, and use $FG=GF'$. Comparison of degrees gives $f_3'=f_3$, $f_4'=\mathcal B(g_2)$, where $\mathcal B(g)=Df_3[g]-Dg[f_3]$. Once $g_2=0$, the degree-five relation is $f_5'=f_5+\mathcal B(g_3)$, and, with $f_4'=0$, the degree-six relation is $f_6'=\mathcal B(g_4)$. In degree six the cross terms involving two cubic corrections are of degree at least seven. The degree-five and higher components of $G$ cancel from these identities.

For $g=\sum_{j+k=n}g_{jk}z^j\bar z^k$, its bracket is the sum, over the same indices, of
$$(2\mu-j\mu-k\bar\mu)g_{jk}z^{j+1}\bar z^{k+1}
+\mu\bar g_{jk}z^{k+2}\bar z^j.$$
This full expression includes the pure holomorphic boundary monomial from $j=0$; using only interior coefficient equations is sufficient for the constraints below, and the boundary equations introduce no further restriction on the resulting resonant cubic.

- Degree 2: the coefficients of $z^3\bar z$, $z^2\bar z^2$, $z\bar z^3$ force successively $g_{11}=0$, $g_{20}=0$, $g_{02}=0$ (using $\mu\ne0$, $\mu-\bar\mu\ne0$).
- Degree 3: the forbidden $z\bar z^4$ coefficient forces $g_{03}=0$; the forbidden $z^4\bar z$ coefficient gives $g_{30}=\bar g_{12}$; the forbidden $z^2\bar z^3$ coefficient then gives $2(\mu-\bar\mu)g_{12}=0$. Only $g_{21}=\alpha$ remains. Its bracket is precisely $(\mu\bar\alpha-\alpha\bar\mu)z^3\bar z^2$, an allowed term.
- Degree 4: the $z\bar z^5$ coefficient forces $g_{04}=0$; the $z^5\bar z$ coefficient gives $\bar g_{13}=2g_{40}$; the $z^2\bar z^4$ coefficient then forces $(3\mu/2-3\bar\mu)g_{13}=0$, hence $g_{13}=g_{40}=0$. The remaining $z^4\bar z^2$ and $z^3\bar z^3$ coefficients give the coupled equations
  $-(\mu+\bar\mu)g_{31}+\mu\bar g_{22}=0,\qquad -2\bar\mu g_{22}+\mu\bar g_{31}=0.$
  Since $\mu+\bar\mu=-1$, the first equation gives $g_{31}=\mu\bar g_{22}/(\mu+\bar\mu)$; conjugating it and substituting in the second gives
  $-\frac{\bar\mu(\mu+2\bar\mu)}{\mu+\bar\mu}g_{22}=0.$
  The multiplier is nonzero: $\bar\mu\ne0$, $\Re(\mu+2\bar\mu)=-3/2$, and the denominator is $-1$. Thus $g_{22}=g_{31}=0$ and $g_4=0$. All scalar factors used here are nonzero for the pinned $\mu$.

  **Correction (PI finding, 8 December 2026):** the earlier written elimination in #474 §4 and #477 initial head d89c95fb incorrectly replaced the first coupled equation by $\bar g_{22}=g_{31}$. The equations above supersede that step and its ensuing multiplier. The conclusion $g_4=0$, the independently constructed exact real-coordinate rank in §3, and the scope and downstream implications are unchanged. The merged #474 record is not rewritten.

The original observation follows. In particular $\mu'=\mu$, $A'=A+\mu\bar\alpha-\alpha\bar\mu$, and $B_0'=B_0$. The change in $A$ is purely imaginary; the normalized radial coefficient $|\mu|^2+2\Re A=245/216$ and reciprocal coefficient $-29/216$ are invariant under these transformations.

## 3. Exact alternative-coordinate check

An owner-session exact rank calculation used $z=x+i\sqrt3 y$ and the real rational vector polynomial $6f_3=(x^2+3y^2)(-3x+12y,-4x-3y)$. For the monomial real-vector basis $(x^j y^{n-j},0)$ and $(0,x^j y^{n-j})$, form columns of $D(6f_3)g-Dg(6f_3)$ in the degree-$n+2$ monomial basis. Scaling by six does not alter the admissible subspace.

For the degree-five target, let $V$ be the four real columns obtained from $z^3\bar z^2$, $\bar z^5$ and their multiples by $i\sqrt3$, expressed in the same coordinates. Exact integer elimination (multiply each nonpivot row by the pivot, subtract a multiple of the pivot row, reduce by gcd) gave:

| Matrix | Rank |
|---|---:|
| degree-two bracket | 6 |
| degree-three bracket | 7 |
| degree-four bracket | 10 |
| $V$ | 4 |
| degree-three bracket augmented by $V$ | 10 |

Thus admissible real dimensions are $6-6=0$, $8-(10-4)=2$, $10-10=0$. The columns of the resonant cubic and its $i\sqrt3$ multiple have rank two, and augmenting $V$ by their bracket images leaves rank four. This reproduces the written constraints through a different real-coordinate construction, without reuse of the reviewer implementation. It is an exact algebraic check executed in-session, not a separately archived executable certificate, not a blind review, and not a test of the exact return map's dynamics.

## 4. Transported orbit and boundary consequence

On the **same transported orbit and clock**, once it is in the inverse chart, let $z_m=G(u_m)$, $q_m=|z_m|^2$, $r_m=|u_m|^2$, $d_g=2\Re\alpha$. The proven jet implies $q_m=r_m+d_g r_m^2+O(r_m^3)$, hence $r_m^{-1}=q_m^{-1}+d_g+O(q_m)$. Conditional on the reviewed SD-007 tail $q_m=m^{-1}+O((1+\log m)m^{-2})$, this gives
$$r_m-q_m=-d_g m^{-2}+O((1+\log m)m^{-3}).$$
For the two candidate radial logarithms in SD-013, division by $m$ and summation against $e^{-sm}$ gives
$$L_G(s)-L(s)=-d_g\operatorname{Li}_3(e^{-s})+R_G(s),\qquad R_G\in C^2([0,\infty)).$$
Indeed the residual series can be differentiated twice uniformly up to $s=0$, since its twice-differentiated coefficients are $O((1+\log m)m^{-2})$; finite initial terms do not affect that conclusion. Consequently the $\log(1/s)^2$ coefficient and the oscillating boundary term of $L''$ remain fixed, while its single-log coefficient shifts by $-d_g$. This extends the reviewed SD-013 radial result only in the stated NF6 shape-preserving, tangent-to-identity class. No transferred numerical row-A radius, arbitrary-conjugacy or primitive-observable identification follows.

## 5. Disposition proposal

Owner check: **ACCEPT SCOPED of the corrected observation**, subject to receiving review of this revision. The original degree-four elimination was erroneous as noted in §2; the corrected derivation and the exact rank check agree. The previous unqualified acceptance of the written elimination is withdrawn. The argument for the finite jet is also formal when the same homogeneous shape constraints are imposed; analytic orbit/boundary claims retain their analytic and transported-orbit hypotheses. A RECOG-facing supplement may be prepared separately, pointing to this check and the original author, as a question supplement rather than a RECOG verdict. No automatic import, grade, gauge-wide invariance, B1 closure, weight selection or DSN change.

CLDDZTREV01 authored the checked claim; that session must not be presented as an independent reviewer of its own observation. Any further receiving review must disclose authorship and actual scope. This owner record does not change v0.20 publication or assert that its pending tag already exists.
