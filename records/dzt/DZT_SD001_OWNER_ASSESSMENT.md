# DZT — SD-001 owner assessment and sign theorem proposal

**[SESSION] Owner preparation, GPTDZTOWN01, 2026-12-08. Governing edition: dzt-v0.19. Proposed disposition: ACCEPT (scoped statement and proof). No adopted grade, RID, edition, or pipe-state change in this record.**

## 1. Scope and provenance

- Receiver offer: `pipes/DZT/20261204-LIT-norm-sign-classification.md`. The public offer specifies a LIT-authored arithmetic proof, not an external literature source or a novelty verdict.
- Proof inspected: `SD001_DZT_NORM_SIGN_PROOF.md` at rtg-lit commit ea441298e51181bcc7697872f3134816e7259630, blob 5716546bba667714f02778fe9fcfebf6a05de1d1. Author GPTLITOWN05. The owner and that author share a model family; this assessment is not independent or blind.
- LIT review: ACCEPT reported by the offer (seal a9e2be57f324457c4b3a6a96f8ede8041f082b43); seal not reopened here. DZT receiving proof review: CLDDZTREV01, ACCEPT SCOPED, PR #471, exact commit d81350b6aae4f0c8dfede2df5caaa4a59a9e5a71, record `records/dzt/DZT_SD001_SIGN_PROOF_REVIEW.md`, blob 3f88f6bc4180857ef0b233461c8e011ab7d01744. It discloses non-blind review and Claude-family overlap with earlier LIT work. #471 was open when inspected; its acceptance is a reviewer verdict, not PI adoption.
- Owner inputs read: DZT v0.19 at tag commit 5f3b2055e60957d98ad5e306872993ec92f96cb1 (DSN blob 7411e5d8c4b897d8f8b84d91fc739248eb4544f9), §6.3 magnitude theorem and §7 import; Dyadic v6.4.24 §6.11, DYAD-THM-Q403-PHASELAW (DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3); DZT_NORM_LAW_OWNER_REVIEW.md §4 at dzt-v0.19 (blob 162fa2629d751d2422a52690ed9188decfc9da43). The prior owner review verified the conjugate formula and count, but classified the pattern only as finite-tested.
- Base: corpus main f8e5441e90a3992817d37d4d096977cc5cf4114d. No other offer, historical artifact, or owner result is modified.

The object is the **signed norm in the maximal real subfield** of $M_p=Q_p/(I L^3)$ with $L=\zeta_p$, $I=L^{p/4}=i$, not the norm of the base-embedding absolute value. The sign of $M_p$ at a chosen embedding is a different question. The previously adopted magnitude theorem is unchanged.

## 2. Proposed theorem and grade

Candidate identifier: DZT-THM-CASCADE-NORM-SIGN (proposed, not allocated/adopted).

Proposed grade: `[THM]` [assuming: DYAD-THM-Q403-PHASELAW] [proof: written derivation]; scope: $p=4s\ge12$, fixed Case-V cascade $(q,D)=(4,(0,3))$ and its owner normalization.

Define $\nu(p)=1$ precisely when one of the following mutually disjoint conditions holds, and $0$ otherwise:
1. $p=2^j$ with $j\ge4$;
2. $p=3\cdot2^j$ with $j\ge3$;
3. $p=4\ell^a$ with $\ell$ an odd prime, $\ell\equiv3$ or $5\pmod8$, $a\ge1$, and $p\ne12$.

Then $\operatorname{sgn}N_+(M_p)=(-1)^{\nu(p)}$. Every other admissible point is positive. In particular no point with at least two distinct odd prime factors is negative.

Combining this conditional result with the adopted DZT-THM-CASCADE-NORM-LAW gives the corollary
$$N_+(M_p)=(-1)^{\nu(p)}\frac{\ell(p)^2}{2^{d_p}},\qquad d_p=\varphi(p)/4+[p=2^j]+[p=3\cdot2^j],$$
where $\ell(p)=\ell$ for $p=8\ell^a$, $\ell$ odd prime, $\ell^a\equiv1\pmod4$, and $\ell(p)=1$ otherwise, exactly as in the adopted magnitude law. The magnitude RID retains its original statement. No separate RID for the corollary is requested.

## 3. Owner derivation for the public record

This is a compact derivation of the offered parity argument from the owner closed form; no external source text is reproduced. It is not a new independent discovery.

**Conjugate count.** In the real subfield, choose exactly one unit per pair $\{a,-a\}$, namely $a\equiv1\pmod4$. For $\theta=2\pi a/p$, the closed form gives
$$\sigma_a(M_p)=\frac{\cos\theta-\sin\theta}{16\cos^4(\theta/2)(1+2\cos\theta)}.$$
The fourth power is positive at all units; a numerator zero would require a unit at $a=p/8$ or $5p/8$ (excluded for $p\ge12$), a denominator zero at $p/3$ or $2p/3$ (nonunits). Thus the sign exponent is the sum modulo 2 of the unit counts in the two open intervals $(p/8,5p/8)$ and $(p/3,2p/3)$ within this representative system. Intersections count twice as required.

**Reduction to arithmetic.** Put $s=2^km$ with $m$ odd. Möbius inversion of $\gcd(a,m)=1$ and reduction modulo 2 reduce the exponent to
$$E=\sum_{d\mid\operatorname{rad}(m)}[A(s/d,d\bmod4)+B(s/d,d\bmod4)]\pmod2.$$
For $r=1,3$, the exact strict-interval counts are
$$A(t,r)=\left\lceil\frac{5t-2r}{8}\right\rceil-\left\lfloor\frac{t-2r}{8}\right\rfloor-1,$$
$$B(t,r)=\left\lceil\frac{8t-3r}{12}\right\rceil-\left\lfloor\frac{4t-3r}{12}\right\rfloor-1.$$
These formulas also handle the scaled endpoints at $t=1,2$.

**Denominator parity.** Reflection interchanges $r=1,3$ for $B$. The formulas give $B(t+6,r)=B(t,r)+2$ and the counts $0,1,1,1,2,2$ for $t=1,\ldots,6$, $r=1$. Hence $B(t,r)\equiv[t\text{ even}]+[3\mid t]$. For $m>1$ the constant cancels, and only $m=3$ leaves an odd number of squarefree divisors with $3\mid m/d$: when $3^2\mid m$ all such terms cancel; when $v_3(m)=1$ their count is $2^{\omega(m)-1}$. Thus $E_B=[m=3]$ for $m>1$. For $m=1$ the admissible case has $k\ge2$ and $E_B=1$.

**Numerator parity.** If $k\ge2$, $A(t,r)=t/2$ is even. If $k=1$, write $t=2u$; the endpoints of $(u,5u)$ are both $u\bmod4$, so the parity is $1+[r\equiv u\pmod4]$. In the divisor sum this depends only on $m\bmod4$ and cancels for $m>1$; $m=1,k=1$ is excluded. Thus even $s$ gives precisely cases 1 and 2. If $k=0$, $m\ge3$ and $A(t+8,r)=A(t,r)+4$. For odd $t=1,3,5,7$ the $r=1$ counts are $1,1,2,4$; the two residues have opposite parity. Write $e_\chi(u)\in\mathbb F_2$ for the exponent of the quadratic character $\chi(u)=(-1)^{e_\chi(u)}$ on odd residues mod 8. The table gives $A(t,r)\equiv1+e_{-2}(t)+e_{-1}(r)$, where the characters have zero-exponent sets $\{1,3\},\{1,5\}$, respectively. Their sum is $e_2$, with zero set $\{1,7\}$. These are homomorphisms on the odd residue group, so constant terms cancel and
$$E_A=\sum_{d\mid\operatorname{rad}(m)}e_2(d)
=2^{\omega(m)-1}\sum_{\ell\mid m,\ \ell\ {\rm prime}} e_2(\ell)\pmod2.$$
It vanishes for two or more odd primes and equals $[\ell\equiv3,5\pmod8]$ for $m=\ell^a$. The denominator contribution cancels exactly the $m=3$ case, giving the exception $p=12$, not $p=36$. This establishes the proposed conditional theorem. The signed law follows by multiplying the adopted nonzero magnitude by this sign. $\square$

## 4. Owner readback and evidence boundary

Exact finite arithmetic readback in this session: the strict-count floor formulas reproduce the $B$ period table and the odd-$t$ $A$ table. Direct unit parity versus the classification agrees at all 14 existing table points $12,16,\ldots,64$ (nine negative, five positive). Boundary examples: $N_+(M_{12})=1/4$, $N_+(M_{16})=-1/8$, $N_+(M_{36})=-1/8$, $N_+(M_{40})=25/16$ (by the magnitude law and sign). These finite checks are not the proof.

The larger tests in #471 are reviewer-reported here, not rerun: direct closed-form conjugate products at 498 points, exact counts through 12000 plus 146 larger values, interval lemmas to $t=400$, and negative controls. Original owner magnitude certificates and LIT scripts were not rerun. No proof of the imported Dyadic theorem or magnitude theorem is claimed here. The prior DZT review and v0.19 remain frozen; no physical, prime-distribution, RH, or AZ consequence is asserted.

## 5. Disposition and narrowly scoped next edition

**Owner verdict proposal: accept** the conditional classification in the 4 Dec pipe item. This is acceptance of the offered mathematical statement and proof, not adoption of use. Keep the existing pipe unchanged in this record-only PR; after this record has been reviewed and integrated, the receiver may disposition the item with pointer here (not before checking current queue and regenerating the index). No source-validation event or external literature novelty assessment is proposed.

**PI decision requested after review:** (i) authorize the separate sign RID, (ii) approve the conditional theorem grade, (iii) authorize a sign-only successor edition, proposed v0.20 subject to PI choice and current adopted baseline. The signed corollary should appear adjacent to the existing magnitude result. Preserve the existing magnitude theorem, its assumption, anomaly set, magnitude-only table, audit ranges, evidence, and historical corrections. Do not silently relabel the old unsigned numerical data as signed products.

Edition preparation map (not implemented):
- Header/status summary and §1: explicitly distinguish magnitude from new sign law; retain the amplitude's embedding-specific distinction.
- §5 table and §6.3: retain the magnitude theorem and old audit semantics; add the new scoped sign statement, self-contained proof, and signed corollary; remove only currently obsolete statements that DZT has not determined the norm sign.
- §7: preserve DYAD-THM-Q403-PHASELAW import and add sign use as a locally derived consequence, not a new Dyadic result. §8: distinguish reviewer evidence for sign from older unsigned outputs. §9 and Appendix A: credit LIT proof author, DZT reviewer, owner derivation and PI decision; do not rewrite frozen earlier records.
- B1/B2, maturity, OPEN-P0 ceiling, other offers, pins and unrelated claims unchanged. No automatic transfer of other LIT findings. No tag until PI release procedure.
- Send scoped report to LIT at actual adoption/disposition through the existing public pipe route; no assertion of adopted use before release record.

Requested reviewer task: change-focused check of this owner preparation against the exact reviewed proof and DZT owner scope, including new RID/grade proposal and old-audit distinction. #471 is separate reviewer evidence and should be integrated first if both PRs are to land. This record itself does not assign a scientific grade or publish a DSN edition.
