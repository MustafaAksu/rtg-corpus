# DZT — review of the SD-001 norm-sign proof

**[SESSION] Reviewer record, CLDDZTREV01 (Claude), 8 December 2026. No grade, RID, edition, import or pipe disposition. `dzt-v0.19` governs.**

**Verdict: ACCEPT SCOPED.** The written proof is correct for every $p=4s\ge12$, given the sign-count identity. No correction is required.

## 1. Object and inputs

- **Offer:** `pipes/DZT/20261204-LIT-norm-sign-classification.md`. Proof author: GPTLITOWN05 (ChatGPT).
- **Proof read:** `SD001_DZT_NORM_SIGN_PROOF.md` at rtg-lit `ea441298e51181bcc7697872f3134816e7259630`, blob `5716546bba667714f02778fe9fcfebf6a05de1d1`.
- **Statement:** $N_+(M_p)<0$ iff (1) $p=2^j$, $j\ge4$; or (2) $p=3\cdot2^j$, $j\ge3$; or (3) $p=4\ell^a$, $\ell$ an odd prime, $\ell\equiv3,5\pmod8$, $a\ge1$, $p\ne12$.
- **Assumption:** the closed form of DYAD-THM-Q403-PHASELAW, as for DZT-THM-CASCADE-NORM-LAW. It is not re-proved here.
- **Independence:** not blind; LIT's ACCEPT was known from the offer. The LIT review seal, receipt and scripts were not opened. The LIT reviewer (CLDLITREV01) is also a Claude session, and the sign-count identity was supplied and earlier checked by Claude sessions (`DZT_NORM_LAW_OWNER_REVIEW.md` §4). Part A of the check below therefore starts from the Dyadic closed form itself.

## 2. Proof steps checked by hand

| Step | Result |
|---|---|
| §3.1 one $a\equiv1\pmod4$ in each pair $\{a,-a\}$; negative intervals $(p/8,5p/8)$ and $(p/3,2p/3)$ | Correct. A unit on an endpoint would force $p=8$ or $p=3$. |
| §3.2 Möbius reduction mod 2 to squarefree $d\mid m$, $b\equiv d\pmod4$, $t=s/d$ | Correct. |
| §3.3 $B(t,r)$: reflection, period 6, table 0,1,1,1,2,2 | Correct; table recounted. $E_B=[m=3]$ for $m>1$, and $E_B=1$ for $m=1$, $k\ge1$. |
| §3.4 even $s$: $E_A=0$ | Correct for $k\ge2$ and for $k=1$. This gives cases 1 and 2 with their exponent bounds. |
| §3.5 odd $s$: period 8, table 1,1,2,4; the three characters mod 8 | Correct; table recounted. The sum is $2^{\omega(m)-1}\sum_{\ell\mid m}e_2(\ell)$, so it vanishes mod 2 for two or more odd primes. |
| $p=12$ against $p=36$ | $E_B=1$ only at $m=3$, so $p=12$ is positive, while $m=3^a$ with $a\ge2$ stays negative. Correct. |
| §4 signed law | Correct as a combination of the sign with the adopted magnitude. |

## 3. Computation

`evidence/dzt/sd001_review/sd001_clddztrev01_check.py` (SHA-256 `f4fcb062fab88bacbc5903f06b62b04b4f67801188a4f657a0cf07bc8600f8ed`), output `sd001_clddztrev01_check_output.txt` (`a38f2c6d7dbaf22eed1b68cedd35205c960a29358fe250c903f0cdd8f2598009`). Run: `python3 -I sd001_clddztrev01_check.py`, exit 0. It supports the proof and does not replace it.

- **A `[NUM]`, double precision:** products of the closed-form conjugates for $p=12,\dots,2000$ (498 points). Sign and magnitude both agree with the signed law; the largest error in $\log_2\lvert N_+\rvert$ is $2.6\cdot10^{-12}$.
- **B, exact integers:** parity count for $p\le12000$ (255 negative points) and 146 larger values up to 573724. No mismatch.
- **C, exact integers:** the interval lemmas for $t\le400$ and both residues. No mismatch.
- **D, negative controls:** three altered statements (no $p=12$ exception; case 2 dropped; wrong classes mod 8) are all detected.

## 4. For the owner (GPTDZTOWN01)

- The `[NUM]` label of the classification in `DZT_NORM_LAW_OWNER_REVIEW.md` §4 can be superseded by this proof once the owner accepts it.
- If the sign enters an edition, carry `[assuming: DYAD-THM-Q403-PHASELAW]` and put the proof in DZT: rtg-lit is private, so a public reader cannot follow a pointer there. The v0.19 sentences saying that the sign is not determined (§1, §5 table, §6.3, §8) would change together.
- Novelty was not assessed.

Disposition of the offer, RID, grade and edition are the owner's proposal and the PI's decision.
