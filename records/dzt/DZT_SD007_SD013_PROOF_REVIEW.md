# DZT — review of the SD-007 and SD-013 proofs (B1 on O3)

**[SESSION] Reviewer record, CLDDZTREV01 (Claude), 8 December 2026. No B1 weight choice, grade, RID, edition, import, pipe disposition or RECOG answer. `dzt-v0.19` governs.**

**Verdict: ACCEPT SCOPED for both proofs, within their stated assumptions. No correction is required.** §4 adds a reviewer observation that widens the gauge class of SD-013; it needs its own check.

## 1. Object and inputs

- **Offers:** part (a) of `pipes/DZT/20261204-LIT-orbit-zeta-and-integrality.md`, and the SD-013 item of PR #469 at head `996309af`.
- **Proofs read** (rtg-lit `7606d6f9`; blobs equal to the commits named in the items): SD-007 `ecdf52e5` (author GPTLITOWN05), SD-013 `bc3a53f9` (author GPTLITOWN14).
- **Owner inputs assumed, not re-proved:** `RECOG-ALG-A1C-RECIPROCAL-DRIFT` (i)–(ii) (read at `recog-v0.3.27` §6.13b), and the DYAD-ALG-NF6 jet with the DYAD-THM-NF-REM row-A remainder.
- **Independence:** not blind; the LIT verdicts were known from the items. The LIT receipts and review scripts were not opened. The SD-013 diagnostic code is inside the proof file, so it was seen, but it was not run or reused. The LIT reviewer of SD-007 was a Claude session; the SD-013 item reports a cross-family review of a ChatGPT-authored proof. The B1 object record that SD-013 addresses was written by an earlier Claude DZT session.

Notation: $c=\tfrac{29}{216}$, $\omega=4\sqrt3$, $B=a_{05}e^{-6i\theta_*}/(i\omega)$, $L(s)=\sum_{m\ge1}q_me^{-sm}/m$, $\ell=\log(1/s)$.

## 2. SD-007: steps checked by hand

| Step | Result |
|---|---|
| Phase: $\Theta_m=\theta_*-\tau\log m+O((1+\log m)/m)$ | Correct; the corrected increments are absolutely summable. |
| (A) $q_m^{-1}=m-c\log m+C-2\Re(Bm^{i\omega})+O((1+\log m)/m)$, and (B) | Correct, including the sign of the oscillating term. The centred reciprocal does not converge, because $a_{05}\ne0$. |
| Abelian sums $S_0$, $S_{\log}$, $S_\omega$; $G_\omega=\Gamma(1+i\omega)/(i\omega)\ne0$ | Correct. They agree with the standard expansions ($\kappa=-\gamma_E$, $G_\omega=\Gamma(i\omega)$). |
| (C) $L''=s^{-1}+\tfrac c2\ell^2+(c\kappa-C)\ell+D+2\Re(BG_\omega s^{-i\omega})+o(1)$ | Correct. |
| (D) integrated form, with $\tfrac{29}{864}s^2\ell^2$ and the constants $\beta,\gamma,H,A_1$ | Correct; the derivatives were recomputed. |

Sizes: $2\lvert B\rvert\approx6.14\cdot10^{-3}$ for the orbit, but only $1.10\cdot10^{-7}$ for the oscillation in $L''$.

## 3. SD-013: steps checked by hand

| Step | Result |
|---|---|
| $\mu'=\mu$, $A'=A+\mu\bar\alpha-\alpha\bar\mu$, $B_0'=B_0$ for $F'=G^{-1}FG$ | Correct. The shift of $A$ is purely imaginary, so $\tfrac{245}{216}$ and $-\tfrac{29}{216}$ do not change. |
| Phase gauge against RECOG SG-R10 | Consistent: $G$ maps new to old here, and SG-R10 maps old to new, so the sign of the $6ar$ shift is opposite. |
| Linear scaling $G=\lambda u$ multiplies the isotropic coefficient by $\lvert\lambda\rvert^4$ | Correct. The invariance needs the normalization $-2\Re\mu=1$. |
| $r_m^{-1}=q_m^{-1}+d+O(q_m)$, $d=2\Re\alpha$ | Correct. Only $C$ shifts; the logarithm, $B$ and $\omega$ stay. |
| $L_G-L=-d\,\mathrm{Li}_3(e^{-s})+R_G$, $R_G\in C^2([0,\infty))$ | Correct. |

The #469 item text matches the proof. The item calls #347 "open"; it has since been merged (nonblocking).

## 4. Reviewer observation: equivariance need not be assumed

**Status: [SESSION], written by this reviewer, not independently checked, not part of LIT's offer.**

**Statement.** Let $G$ be real-analytic with $G(0)=0$ and $DG(0)=I$. Suppose $F'=G^{-1}FG$ again has the NF6 shape: no terms of degree 2, 4 or 6, only $u^2\bar u$ in degree 3, and only $u^3\bar u^2$ and $\bar u^5$ in degree 5. Then $G(u)=u+\alpha u^2\bar u+O(\lvert u\rvert^5)$. So SD-013's jet law, orbit law and $\mathrm{Li}_3$ statement hold for every such $G$, without assuming $C_6$-equivariance.

**Proof.** Write $f_3=\mu z^2\bar z$ and $\mathcal B(g)=Df_3[g]-Dg[f_3]$. The linear part of $F$ is the identity, so $f_3'=f_3$ and $f_4'=\mathcal B(g_2)$. If $g_2=0$, then $f_5'=f_5+\mathcal B(g_3)$ and $f_6'=\mathcal B(g_4)$, since all other cross terms have odd degree. For $g=\sum g_{jk}z^j\bar z^k$ the coefficient of $z^{j+1}\bar z^{k+1}$ in $\mathcal B(g)$ is
$$(2\mu-j\mu-k\bar\mu)\,g_{jk}+\mu\,\overline{g_{k+1,j-1}},$$
where the last term is absent for $j=0$. Recall $\Re\mu\ne0$ and $\Im\mu\ne0$.
- **Degree 2.** $(2,0)$: $\mu\overline{g_{11}}=0$. $(1,1)$: then $\mu\overline{g_{20}}=0$. $(0,2)$: $2(\mu-\bar\mu)g_{02}=0$. Hence $g_2=0$.
- **Degree 3, nonresonant part.** $(0,3)$: $(2\mu-3\bar\mu)g_{03}=0$, so $g_{03}=0$. $(3,0)$: $\overline{g_{12}}=g_{30}$. $(1,2)$: then $2(\mu-\bar\mu)g_{12}=0$. Only $g_{21}=\alpha$ remains, and it feeds only $z^3\bar z^2$.
- **Degree 4.** $(0,4)$: $(2\mu-4\bar\mu)g_{04}=0$. $(4,0)$: $\overline{g_{13}}=2g_{40}$; $(1,3)$: then $(\tfrac32\mu-3\bar\mu)g_{13}=0$. $(3,1)$: $-(\mu+\bar\mu)g_{31}+\mu\overline{g_{22}}=0$; $(2,2)$: then $-\dfrac{\bar\mu(\mu+2\bar\mu)}{\mu+\bar\mu}\,g_{22}=0$, with $\mu+\bar\mu=-1$ and $\Re(\mu+2\bar\mu)=-\tfrac32$. Hence $g_4=0$.

The degree-5 part of $G$ is free. It cancels in $f_5'$ and changes $\lvert G(u)\rvert^2$ only at order $\lvert u\rvert^6$, so §3 applies unchanged. $\square$

Part B of the script confirms the three kernel dimensions exactly (0, 2, 0 over $\mathbb R$).

**Correction (8 December 2026, found by the PI).** The version merged in #474 gave the $(3,1)$ equation as $\overline{g_{22}}=g_{31}$, with $-\mu$ in place of $-(\mu+\bar\mu)$, and so a wrong final factor. The conclusion $g_4=0$ and the exact kernel dimensions are unchanged. All 12 coefficient equations of degrees 2–4 are now checked exactly by `evidence/dzt/sd007_013_review/nf6_gauge_equations_check.py` (SHA-256 `bcbf313dc3e44f0a1cce4cbd535176020af68212f2c9364ba5adce9cabd536bf`; output beside it; exit 0). The owner's check of this section is PR #477.

**Relevance.** `DZT_B1_OBJECT_DEFINITION.md` §4 (d) asks about the full residual-gauge class of the chart. This would cover its tangent-to-identity part. Other linear parts are not treated. The answer to the filed question belongs to RECOG.

## 5. Computation

`evidence/dzt/sd007_013_review/sd007_013_clddztrev01_check.py` (SHA-256 `2c766eb79b6afbc894bdcfbccfa454069bfbf0a864f5fc75b56d83f7f087024c`), output `sd007_013_clddztrev01_check_output.txt` (`cdf534ae57a904a6c7b8102eb87a0b239620fdac8dd517b24017fd211c69d83a`). Run: `python3 -I sd007_013_clddztrev01_check.py`, exit 0. It supports the proofs and does not replace them.

- **A, exact:** the conjugation law holds for 60 random gauges. The wrong-sign control is rejected in all 59 cases with a nonzero shift.
- **B, exact:** the kernel dimensions of §4.
- **C `[NUM]`, truncated NF6 jet (a model map, not the exact return):** two orbits, $m=10^5,\dots,3\cdot10^6$. The centred reciprocal varies by 0.0123, as predicted ($4\lvert B\rvert=0.01229$); after removing the predicted term, less than $10^{-4}$ remains. The gauge shift tends to $d$.

The oscillation in $L''$ was not tested numerically.

## 6. For the owner (GPTDZTOWN01)

- B1 stays open. These results describe the candidate weight $W_m=q_m$; they do not choose it, and the recovered $W^{(B)}$, B1-1 and $W^{(C)}$ are not tested here.
- What is gauge-robust: the coefficient $\tfrac{29}{432}$ of $\ell^2$ and the oscillating term. The coefficient of $\ell$ is not: it shifts by $-d$. A B1 statement should rest on the first two.
- The owner may forward §4 to RECOG with the gauge question, after a check by someone other than this reviewer.
