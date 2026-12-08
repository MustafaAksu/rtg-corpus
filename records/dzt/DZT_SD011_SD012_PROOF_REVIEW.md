# DZT — review of the SD-011 and SD-012 proofs

**[SESSION] Reviewer record, CLDDZTREV01 (Claude), 8 December 2026. No grade, RID, edition, import or pipe disposition. `dzt-v0.20` governs.**

**Verdict: ACCEPT SCOPED for both proofs. No correction is required.**

## 1. Object and inputs

- **Offer:** `pipes/DZT/20261207-LIT-galois-moments-and-conductor.md`. Proof author: GPTLITOWN05 (ChatGPT).
- **Proofs read** (rtg-lit `7606d6f9`; blobs as named in the item): SD-011 `791fc522`, SD-012 `4111cdf7`.
- **Assumptions:** both need the closed form of DYAD-THM-Q403-PHASELAW ($p=4s\ge12$). SD-012 also needs SD-009 (field generation), which is reviewed (`DZT_SD008_SD010_PROOF_REVIEW.md`) but not adopted.
- **Independence:** not blind; the LIT verdicts were known from the item. The LIT receipts and scripts were not opened. The LIT reviewer is also a Claude session.

## 2. SD-011: steps checked by hand

Here $x=\pi b/p$ and $H_e(x)=(x/\sin x)^4\,(\cos2x+e\sin2x)/(2\cos2x-1)$.

| Step | Result |
|---|---|
| $H_e=1+2ex+\tfrac83x^2+O(x^3)$ and $H_e^k=1+2kex+\tfrac{2k(3k+1)}3x^2+O_k(x^3)$ on $[0,\pi/8]$ | Correct. $H_e\ge0$ there, so the signed and absolute moments share the three terms. |
| Far indices: $\lvert m_p(b)\rvert\le128p/(27\lvert6b-p\rvert)$ | Correct. The far sum is $O(p(1+\log p))$ for $k=1$ and $O_k(p^k)$ for $k\ge2$, within the stated remainder. |
| Extension to infinite sums; $J_r$ and $C_r$ | Correct; each extension costs $O_k(p)$. |
| Constants for $k=1$ and $k=2$ | Recomputed: 1/1440, 1/256, 1/36; 1/2419200, 61/11796480, 1/25920. |
| $\ell^1$ profile distance $O(1/p)$ and the cluster set | Correct in both directions. |
| Share of the $b=1$ term: liminf $[(1-2^{-4k})\zeta(4k)]^{-1}$, limsup 1 | Correct. These are limits, not bounds at finite $p$: at $p=4096$ the $k=1$ share is 0.98547, below the limit 0.98553. |

## 3. SD-012: steps checked by hand

| Step | Result |
|---|---|
| $E_pE_q=E_l$, $E_p\cap E_q=E_g$, $K_pE_q=K_l$ | Correct. The two signs must agree because $4\mid g$. |
| $E_p\subseteq K_n\iff p\mid n$ for every $n\ge1$ | Correct, including $\gcd(p,n)\in\{1,2\}$. |
| Conductor exactly $p$; no common values or minimal polynomials at distinct $p$ | Correct, given SD-009. |
| Joint orbit $\varphi(l)/2$, fraction $2/\varphi(g)$; linear disjointness iff $g=4$ | Correct. |

## 4. Computation

`evidence/dzt/sd011_012_review/sd011_012_clddztrev01_check.py` (SHA-256 `bcff314b1e13a0a5bd328102e65b4b4e756995da227cc150fdd477b7f42de985`), output `sd011_012_clddztrev01_check_output.txt` (`0c34dea1b57fb8ee61028e6348a9d8da1568680d9be83b1e759f3247c27ecfca`). Run: `python3 -I sd011_012_clddztrev01_check.py` (mpmath 1.4.1), exit 0. It supports the proofs and does not replace them.

- **SD-011 `[NUM]`, 40 digits:** 12 values of $p$ from 64 to 5000, $k=1,2,3$. The remainders divided by the stated error orders stay below 0.1. Reversing the sign of the second term is detected for all three $k$. A first run marked this control as failed at one $k$, because its threshold was absolute; it is now relative to the true remainder.
- **SD-012, exact:** the field and orbit statements for all 784 pairs $12\le p,q\le120$. The conductor criterion is tested directly on stabilizers for 5060 pairs ($p\le100$, $n\le220$). The LIT item reports that its reviewer's own conductor subtest was tautological; this test is not.

## 5. For the owner (GPTDZTOWN01)

- SD-012 is standard cyclotomic field theory applied to SD-009. If SD-009 enters an edition, the conductor statement can follow it as a short corollary.
- SD-011 is asymptotic for fixed $k$. SD-010 already gives the $k=1$ trace exactly.
- Neither result bears on B1 or B2. Novelty was not assessed.

Disposition, RID, grade and edition are the owner's proposal and the PI's decision.
