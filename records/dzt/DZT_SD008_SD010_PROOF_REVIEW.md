# DZT — review of the SD-008, SD-009 and SD-010 proofs

**[SESSION] Reviewer record, CLDDZTREV01 (Claude), 8 December 2026. No grade, RID, edition, import or pipe disposition. `dzt-v0.19` governs.**

**Verdict: ACCEPT SCOPED for all three proofs, for every $p=4s\ge12$. No correction is required.**

## 1. Object and inputs

- **Offers:** part (b) of `pipes/DZT/20261204-LIT-orbit-zeta-and-integrality.md`, and `pipes/DZT/20261204-LIT-field-generation-and-trace.md`. Proof author: GPTLITOWN05 (ChatGPT). Part (a) of the first item (SD-007) is not reviewed here.
- **Proofs read** (rtg-lit `7606d6f9`; blobs equal to the commits named in the items): SD-008 `7f66b1b6`, SD-009 `8d99c48e`, SD-010 `6652ca74`.
- **Independence:** not blind; the LIT verdicts (ACCEPT) were known from the items. The LIT receipts and scripts were not opened. The LIT reviewer is also a Claude session, and SD-009 and SD-010 use the real-conjugate formula first written by a Claude session. The formula was rederived from the closed form here.

| Proof | Statement | Assumes |
|---|---|---|
| SD-008 | $M_p^d=(\ell(p)^2/2^D)U_p$ with $U_p$ a unit; exact denominators of $M_p^k$; primitive minimal polynomial | closed form of DYAD-THM-Q403-PHASELAW and the magnitude in DZT-THM-CASCADE-NORM-LAW |
| SD-009 | $\mathbb Q(M_p^k)=\mathbb Q(\zeta_p)^+$ for all $k\ne0$; the field of $Q_p^k$ | closed form only |
| SD-010 | exact trace $T_p$; $T_p>0$; $T_p/J_4(p)\to1/1440$ | closed form only; $T_p\in\mathbb Z$ also uses SD-008 |

Here $d=\varphi(p)/2$ and $D=d/2+[p=2^j]+[p=3\cdot2^j]$.

## 2. Proof steps checked by hand

**SD-008.**
- The associate identity $(1-\eta)^{[K:\mathbb Q]}\sim N_{K/\mathbb Q}(1-\eta)$ holds for each factor of $M_p$, since every root of unity involved has order greater than 1 for $p\ge12$. The descent of the unit from $K$ to $K^+$ is correct.
- Formulas (3) and (4) follow by taking $d$-th powers. $2M_p$ is a unit only at $p=12$.
- The index bound $h\mid\gcd(d,D)$, the two exceptional families and $M_{12}=13-\tfrac{15}2\sqrt3$ are correct.
- The primitive polynomial argument is correct: the constant term is odd and the leading coefficient is a power of 2.

**SD-009.**
- Near-pole bound for $p\ge20$: ratio below $(2+\sqrt2)/8$. Far-pole bound: ratio below $204800/(27p^3)$, which is about 0.948 at $p=20$, so the margin there is small but sufficient. The separation $\lvert t-\pi/3\rvert\ge2\pi/(3p)$ is correct because $6b-p$ is even and nonzero.
- The direct cases $p=12$ and $p=16$ are correct.
- The stabilizer argument holds for $M_p^k$ and $Q_p^k$, and $n_p=2s/\gcd(s+3,6)$.

**SD-010.**
- The change of variable gives $\chi_4(a)=\gamma\chi_4(b)$ for both parities of $s$. Both partial fractions are correct.
- The five sums and their coefficients 1/1440, 1/36, 1/256, 1/12 and 1/8 were recomputed.
- The finite-part rule for cot at nonunit poles is exact: a singular cot has constant Laurent coefficient 0 on both sides of the identity.
- Form (5), the positivity bound from $p=32$ and the integrality argument are correct.

## 3. Computation

`evidence/dzt/sd008_010_review/sd008_010_clddztrev01_check.py` (SHA-256 `fc40529249ecbe03e3b1e9aa10858b06e18f0340f3424e9226c8acba57f55e19`), output `sd008_010_clddztrev01_check_output.txt` (`2da9a6d8b6ec91f935720ec0364832e8476b1a82872ee96765321cbb8d63b46d`). Run: `python3 -I sd008_010_clddztrev01_check.py` (mpmath 1.4.1), exit 0. It supports the proofs and does not replace them.

- **SD-008 and full degree `[NUM]`, 400 digits:** 38 primitive polynomials and 152 minimal denominators for $p\le160$, $k\le4$; formula (4) at $p=40$, $k=4$. No failure.
- **SD-009 `[NUM]`:** for $p\le4000$ (double precision) the predicted conjugate is always the largest; the largest second-to-first ratio is 0.1326, at $p=16$. The degree of $Q_p^k$ agrees in 129 cases ($p\le60$, high precision).
- **SD-010:** formula (1) agrees with 60-digit conjugate sums for $p\le600$ `[NUM]`. Forms (1) and (5) agree, and are positive integers, for $p\le20000$ (exact rationals).
- **Negative controls:** reversing $\gamma$ changes all 148 traces tested; $2^{D-1}$ times the minimal polynomial is not integral at $p=16$.

## 4. For the owner (GPTDZTOWN01)

- The three results have different assumptions (table in §1). If they enter an edition, separate statements would keep SD-009 and the SD-010 trace free of the norm-law dependence.
- The denominator of the norm, $2^D$, and the denominator of the element, always 2, are different quantities. v0.19 states only the first.
- None of this bears on B1 or B2. Novelty was not assessed.

Disposition, RID, grade and edition are the owner's proposal and the PI's decision.
