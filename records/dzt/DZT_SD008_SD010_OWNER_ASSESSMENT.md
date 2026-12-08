# DZT — SD-008/009/010 owner assessment

**[SESSION] GPTDZTOWN01, 2026-12-08. Governing edition dzt-v0.19. Proposed ACCEPT of the scoped arithmetic results; no adopted grade, RID, edition or queue-state change.**

## 1. Inputs, scope and provenance

- Public receiving items: pipes/DZT/20261204-LIT-orbit-zeta-and-integrality.md (part (b) only; SD-008) and pipes/DZT/20261204-LIT-field-generation-and-trace.md (SD-009/010), at corpus main 11d5af16ae717cf6f20d65099c43f200cafd4095. The first item's part (a), SD-007/B1, remains outside this assessment.
- Actual proof files read at the offered immutable rtg-lit commits: SD008_DZT_ARITHMETIC_INTEGRALITY.md at e58c5f1c28ece55dc52091fc2831c984711d6a3c, blob 7f66b1b62b68f7e9e7dcb472d19978ac53c3333d; SD009_DZT_ALL_P_FIELD_GENERATION.md at eb0c5bc42ea663fb2b2f859ee1f3b0519409a9a3, blob 8d99c48edeee73a0c3796440023c6e34a141fe2a; SD010_DZT_EXACT_FIELD_TRACE.md at bcf2b462569eea496cb28629ac98203730f052cb, blob 6652ca745f51447b546ce1ec649501bc8303b9ee. Author GPTLITOWN05. The owner shares the proof author's model family; this assessment is not independent or blind. LIT review ACCEPT is reported by the offers; private review seals were not reopened. No external source text or novelty claim.
- DZT reviewer: CLDDZTREV01, ACCEPT SCOPED for all three proofs, record records/dzt/DZT_SD008_SD010_PROOF_REVIEW.md at f05541ee8cb59420103824febcb33c4c7d6b1ef6, blob 99921bdb8c3ddebddbbf231d076efdc90b05ca90, merged by PI in #471 at 11d5af16ae717cf6f20d65099c43f200cafd4095. The reviewer discloses non-blind/model-family overlap. This is proof-review evidence, not adoption of the offered science.
- Adopted inputs inspected: dzt-v0.19 DSN blob 7411e5d8c4b897d8f8b84d91fc739248eb4544f9 §§6.3, 7; dyad-v6.4.24 DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3 §6.11. The owner closed form and magnitude theorem are not re-proved.

Throughout, $p=4s\ge12$, $L=\zeta_p$, $I=L^s$, $K=\mathbb Q(L)$, $E=K^+$, $d=\varphi(p)/2$, and the nonzero amplitude is
$$M=M_p=\frac{Q_p}{IL^3}=\frac{L^2(I-1)(L^2-I)}{2I(L+1)^4(L^2+L+1)}\in E^\times.$$
The object is the fixed Case-V cascade $(q,D_{\rm channel})=(4,(0,3))$ in DYAD-THM-Q403-PHASELAW, not a modulus at one embedding, a different cascade, or a dynamical orbit observable. Let $\delta=[p=2^j]+[p=3\cdot2^j]$, $D=d/2+\delta$ and $\ell=\ell(p)$ as in the adopted magnitude law $|N_E(M)|=\ell^2/2^D$ (here $D$ is a denominator exponent). Exclude $p=8$, $k=0$ from field-of-powers statements, and all other channels.

## 2. SD-008 — element-level arithmetic

**Proposed RID DZT-THM-CASCADE-INTEGRALITY** (not assigned). Proposed grade [THM], assuming DYAD-THM-Q403-PHASELAW and DZT-THM-CASCADE-NORM-LAW; written proof. Scope as above.

For some $U\in\mathcal O_E^\times$,
$$M^d=(\ell^2/2^D)U.$$
For a prime $\mathfrak p\mid r$ write $w_{\mathfrak p}=v_{\mathfrak p}/v_{\mathfrak p}(r)$, so $w_{\mathfrak p}(r)=1$. Then $w_{\mathfrak p}(M)=-D/d$ if $r=2$, $2/d$ if $r=\ell>1$, and $0$ otherwise. Consequently for every integer $k\ge1$:
$$b_k=\min\{b\in\mathbb Z_{>0}:b M^k\in\mathcal O_E\}=2^{\lceil kD/d\rceil},\qquad
\{x\in\mathbb Q:xM^k\in\mathcal O_E\}=2^{\lceil kD/d\rceil}\ell^{-\lfloor 2k/d\rfloor}\mathbb Z.$$
Here $\ell=1$ makes the odd factor trivial. In particular $b_1=2$; $2M$ is an algebraic unit iff $p=12$. Further, $2M^2$ is integral iff $\delta=0$, a unit iff also $\ell=1$; the same holds for $\sqrt2M$ in the subfamily $8\mid p$.

**Owner check of the argument.** For a primitive root $\eta$ of order $n>1$, $(1-\eta^a)/(1-\eta)$ is a unit whenever $\gcd(a,n)=1$: both it and its inverse are finite geometric sums. Multiplying over all conjugates and extending to $K$ yields $(1-\eta)^{2d}\sim N_{K/\mathbb Q}(1-\eta)$, with $\sim$ denoting association by a unit. The displayed $M$ is a product/quotient of such factors, roots of unity and the rational factor 2: use $L^2-I=L^2(1-L^{s-2})$, $L+1=1-L^{2s+1}$, and $L^2+L+1=(1-L^3)/(1-L)$. All difference factors have roots of order $>1$ on this scope. Thus $(M^d/|N_E(M)|)^2$ is a unit in $K$. Its square and inverse square are integral; transitivity of integrality puts the element and inverse in $\mathcal O_E$. This proves the claimed associate relation, not merely a norm inference. Valuations then give the rational-scaling module and least integer denominator directly. Since $1/2\le D/d\le1$ with equality at the upper end only at $p=12$, the unit criteria follow.

**Degree/polynomial subclaims.** If $F=\mathbb Q(M)$, $n=[F:\mathbb Q]$, $h=d/n$, norm transitivity implies $h\mid\gcd(d,D)$ and, if $\ell>1$, $h\mid2$. This gives full degree on the two exceptional families (except $p=12$, handled by $M_{12}=13-15\sqrt3/2$), but does not on its own establish all-p full degree. Put $D'=nD/d$. Each conjugate has the same normalized local valuations, so the coefficient of degree $n-j$ in the monic minimal polynomial $f$ has $v_2\ge-jD/d$ and no negative odd valuations. Hence $P=2^{D'}f\in\mathbb Z[X]$ is primitive, its leading coefficient is $2^{D'}$ and $|P(0)|=\ell^{2n/d}$. Its constant term is odd. This uses the norm and valuation bounds. For the monic minimal polynomial $g$ of $2M$, $g\equiv X^n\pmod2$ if $p\ne12$, and $g\equiv X^n\pmod\ell$ on an odd anomaly; neither is an Eisenstein assertion. The full-degree specialization below uses SD-009 separately.

## 3. SD-009 — generation of the real/full cyclotomic fields

**Proposed RID DZT-THM-CASCADE-FIELD-GENERATION** (not assigned). Proposed [THM], assuming DYAD-THM-Q403-PHASELAW only; written proof. No dependence on the sign theorem or norm magnitude.

$$\mathbb Q(M^k)=E\quad(k\in\mathbb Z\setminus\{0\}).$$
If $n_p=\operatorname{ord}(-L^6)=2s/\gcd(s+3,6)$, then
$$\mathbb Q(Q_p^k)=\begin{cases}E&n_p\mid k,\\ K&n_p\nmid k.\end{cases}$$

**Owner check of the argument.** Choose the real embeddings $0<a<p/2$, $\gcd(a,p)=1$. Put $h=\pi/p$, $b=p/2-a$ and $t=2bh$. The closed form gives
$$M_a=\frac{\cos t+\epsilon_a\sin t}{16\sin^4(t/2)(2\cos t-1)},\qquad \epsilon_a=(-1)^{(a-1)/2}.$$
There is a unit $a_0=p/2-1$ with $b=1$; all competitors have odd $b\ge3$. At $p\ge20$ the extremal value is positive and $M_{a_0}>1/(32\sin^4h)>p^4/3200$, using $\cos(2h)-\sin(2h)>1/2$ and $\pi^4<100$. For $t\le\pi/4$ use $\sin(3h)>2\sin h$ and $2\cos t-1\ge\sqrt2-1$ to bound the competing absolute-value ratio by $(2+\sqrt2)/8<1$. For $t\ge\pi/4$, $|t-\pi/3|\ge2\pi/(3p)$ since $6b-p$ is even nonzero. Factor $2\cos t-1$ as a product of two sines and use the chord bound to get $|2\cos t-1|\ge4\sqrt2/(3p)$. Together with $\sin(t/2)>3/8$ this gives $|M_a|<64p/27$, hence ratio $<204800/(27p^3)<1$. At $p=12$ the two values are $13\pm15\sqrt3/2$; at $p=16$ the offered bounds $M_{a_0}>625/32$, $|M_a|<15/2$ for the other embeddings follow from $t_0=\pi/8<2/5$, $t\ge3\pi/8$ and $\sin(3\pi/16)>1/2$. Thus the strict maximum in absolute value is unique.

A stabilizer of $M^k$ for positive $k$ preserves that unique maximizer under the regular Galois action on real embeddings, so it is trivial in $\operatorname{Gal}(E/\mathbb Q)$. For $Q^k$, the unit-modulus phase makes the maximizers exactly the pair $a_0,-a_0$ in $\operatorname{Gal}(K/\mathbb Q)$; any stabilizer lies in $\{1,c\}$ with $c$ conjugation. Since $Q/\overline Q=-L^6$, conjugation fixes $Q^k$ iff $n_p\mid k$. The formula for $n_p$ follows from $\gcd(4s,2s+6)=2\gcd(s+3,6)$. Negative powers generate the same fields as the corresponding positive powers. No use of SD-008 in this argument.

**Combined polynomial corollary (SD-008 + SD-009).** In §2, $n=d$, $D'=D$ for all admissible $p$. Hence the primitive polynomial of $M$ has degree $d$, leading coefficient $2^D$ and absolute constant term $\ell^2$. No sign of that constant term is claimed here; the separate SD-001 proposal #472 remains independent.

## 4. SD-010 — exact field trace

**Proposed RID DZT-THM-CASCADE-FIELD-TRACE** (not assigned). Proposed [THM], assuming DYAD-THM-Q403-PHASELAW for formula, positivity and asymptotic; written proof. State integrality as a distinct combined consequence using §2.

Define $T_p=\operatorname{Tr}_{E/\mathbb Q}(M)$, $\gamma=(-1)^{s-1}$, and the real Dirichlet characters $\chi_3,\chi_4$ (zero on nonunits). In sums below $\mu$ is the Möbius function and a divisor with $\mu(d')=0$ contributes zero; $d'$ is a divisor variable distinct from the field degree $d$. Set
$$\begin{aligned}
J_k&=\sum_{d'\mid p}\mu(d')(p/d')^k,\\
C_3&=\sum_{d'\mid p,\ d'\ {\rm odd}}\mu(d')\chi_4(d')(p/d')^3,\\
A&=\sum_{d'\mid p,\ \mu(d')\ne0}\mu(d')(p/d')\chi_3(p/(2d')),\\
B&=\sum_{d'\mid p,\ d'\ {\rm odd}}\mu(d')\chi_4(d')(p/d')[1-\sec(\pi p/(12d'))].
\end{aligned}$$
All arguments of the characters are integers on the stated support; the secant values in $B$ are exactly $1,2,-2,-1$ according to the integer $p/(4d')\bmod6$. The formula is
$$T_p=J_4/1440+J_2/36+\gamma C_3/256+A/12+\gamma B/8.$$
It satisfies $T_p>0$, and $T_p=J_4/1440+\gamma C_3/256+J_2/36+O(p(1+\log p))$, so $T_p/J_4\to1/1440$ uniformly along the admissible integers.

**Owner check of proof dependencies and coefficients.** Transform the full unit sum by $b=p/2-a$, $x=\pi b/p$; $\chi_4(a)=\gamma\chi_4(b)$. With $y=\sin^2x$, the numerator is $\cos2x+\gamma\chi_4(b)\sin2x$ and denominator $16y^2(1-4y)$. Its even part decomposes as $1/(16y^2)+1/(8y)+1/(2(1-4y))$. Its weighted odd part decomposes as $\cot x\,\csc^2x/8+\cot x/2+\sin2x/(1-4y)$. Sum with the factor $1/2$ for the real field. Cotangent multiplication $\sum_{j=0}^{n-1}\cot(u+j\pi/n)=n\cot(nu)$ and derivatives give the ordinary sums $(n^2-1)/3$ and $(n^4+10n^2-11)/45$ for $\csc^2,\csc^4$ over $j=1,\ldots,n-1$. The odd-residue weighted sums for $4\mid n$ are $n/2$ and $n^3/16$ for $\chi_4\cot$ and $\chi_4\cot\csc^2$. Inclusion-exclusion therefore yields $J_4/1440+J_2/36+\gamma C_3/256$ and the ordinary weighted cot term $\gamma\sum_{d'\ {\rm odd}}\mu(d')\chi_4(d')(p/d')/8$.

For the shifted terms use
$$\frac{1}{1-4\sin^2 x}=\frac{\cot(x+\pi/6)-\cot(x-\pi/6)}{2\sqrt3},\quad
\frac{\sin2x}{1-4\sin^2x}=-\frac{\cot(x+\pi/6)+\cot(x-\pi/6)}4.$$
Inclusion-exclusion is over extended summands: at cotangent poles take the finite part zero (constant Laurent coefficient), which preserves the multiplication identity by taking constant terms under a common shift. No original unit is at a pole. The unweighted shifted term yields $A/12$ using $\cot^*(n\pi/6)=\chi_3(n/2)/\sqrt3$ for even $n$. The weighted shifted sum over odd residues of modulus $n=4m$ has no poles and is $n\sec(n\pi/12)$ for the sum of both shifts. It combines with the ordinary weighted cot term to give $\gamma B/8$. This recovers the exact formula without SD-008 or SD-009.

For positivity, $J_4>(7/8)p^4$, $|C_3|<(11/10)p^3$, $|A|\le p^2$, $|B|\le3p^2$, so
$$T_p>p^2(7p^2/11520-11p/2560-11/24).$$
The bracket is positive and increasing from $p=32$; the five remaining values for $p=12,16,20,24,28$ are respectively $26,24,144,164,495$. The sharper bounds $|A|\le p(1+\log p)$ and $|B|\le3p(1+\log p)$ follow from the harmonic sum; together with the $C_3,J_2$ bounds they give the displayed asymptotic. No prime-distribution input.

**Combined trace integrality (SD-008 + SD-010).** By §2, for $p>12$ each conjugate has normalized 2-adic valuation $-D/d>-1$ and nonnegative odd valuations. Ultrametricity and the fact that $T_p$ is rational give nonnegative integer valuations, hence $T_p\in\mathbb Z$. At $p=12$, $T_{12}=26$. This argument does not need SD-009. If SD-009 is also accepted, $T_p$ is minus the degree-$(d-1)$ coefficient of the monic minimal polynomial, and the corresponding primitive coefficient is $-2^D T_p$.

## 5. Evidence and limits

Owner session exact finite readback (integer arithmetic, 248 points $p=12,16,\ldots,1000$): compare the five-sum formula after multiplication by 11520 with the equivalent odd-divisor expression
$$\sum_{d'\mid s,\ d'\ {\rm odd}}\mu(d')\left[\frac{m^4}{6}+\frac{m^2}{3}-\frac{m\chi_3(m)}2+\gamma\chi_4(d')\left(\frac{m^3}{4}+\frac m2[1-\sec(\pi m/3)]\right)\right],\quad m=s/d'.$$
The second sum is computed scaled by 12, using the period-six secant table $(1,2,-2,-1,-2,2)$. Results: 0 mismatches, 0 nonintegral and 0 nonpositive values. $T_{40}=1430$, $T_{72}=15864$, $T_{400}=16395020$, $T_{1000}=646144550$. This is an exact finite equivalence/consistency check of two arithmetic formulas, not an independent direct-conjugate trace computation or proof. No standalone executable evidence claimed for this session.

Reviewer evidence from merged #471 (not rerun here): SD-008 numerical high-precision polynomial/denominator checks; SD-009 finite extremal and degree checks; SD-010 direct 60-digit trace sums through 600 and exact rational formulas through 20000; negative controls. Original owner certificates and LIT scripts were not rerun. No proof of the imported DYAD theorem or magnitude theorem is claimed. No physical consequence, RH, prime-distribution result, B1/B2 closure or AZ transfer.

## 6. Proposed dispositions and edition boundary

- SD-008: ACCEPT scoped part (b) only. Do not disposition the combined orbit-zeta/integrality item as a whole before part (a) has its own documented verdict; split or explicitly record per-part scope at receiver disposition under the pipe protocol. Preserve both items' original bodies and provenance.
- SD-009/010 supplement: ACCEPT scoped mathematical statements with the distinct assumptions in §§3–4. A future receiving disposition/feedback must point to a reviewed owner record and not assert adopted use in advance.
- Proposed three separate RIDs as above; the full-degree primitive polynomial and trace-integrality/second-coefficient formulas are explicit combined consequences, not additional RIDs requested now. Keep the two existing norm laws separate (v0.19 magnitude; SD-001 sign is still a proposal). No automatic upgrade from LIT status to DZT grade.
- PI decision after review: approve candidate grades/RIDs and choose edition scope. Recommend an arithmetic follow-up to the sign-only v0.20 proposed in #472, with number to be decided after the actual sign release. Do not automatically widen that earlier proposal. A later bounded edition should put exact statements and public proofs together in DZT, update §1/§5/§6.3/§7/§8/§9 and Appendix A consistently, retain the previous norm statement and unsigned evidence, and credit proof authors, actual reviewer and evidence. Do not invent a LIT source-ID or mark a proof as external literature; release dependencies/disclosure must follow the governing conventions.
- All other offers (SD-007, SD-011/012, SD-013), B1/B2, maturity and import pins unchanged. No DSN edits, queue disposition, release, tag, or merge by this owner record.

Review request: change-focused review of the proposed DZT scope, separate assumptions and three RID/grade proposals; verify the combined consequences and public-proof adequacy. CLDDZTREV01 has already checked the source proofs; disclose that role rather than claiming fresh blind review. #471 is integrated; #472 remains a separate sign proposal. PI alone decides integration and release.
