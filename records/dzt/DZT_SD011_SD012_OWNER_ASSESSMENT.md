# DZT — SD-011/012 owner assessment and arithmetic dependency reconciliation

**[SESSION] GPTDZTOWN01, 9 December 2026. Governing edition dzt-v0.20. Scoped mathematical assessment, not adoption, RID allocation, edition preparation or B1/B2 closure. PI certainty standard LOG 00054–00055 applies.**

## 1. Verified inputs and provenance

- At corpus main 8a44b5db920d7a8fb8a7d3d0c021d5c24f9b2f86, the open offer is pipes/DZT/20261207-LIT-galois-moments-and-conductor.md (blob 8a369865a587cbca8a813a0c42cbae92167bcad3). It supplements the 4 Dec field-generation/trace offer and part (b) of the combined orbit-zeta/integrality offer.
- Actual SD-011 and SD-012 proofs read at the offered rtg-lit commit f3e466e99d1e489f22bc128f6802918f6256521a: records/lit/discovery/SD011_DZT_GALOIS_MOMENT_ASYMPTOTICS.md (blob 791fc522505776ee0aa2046772352ed91a54228c) and SD012_DZT_FIELD_LATTICE_AND_CONDUCTOR.md (blob 4111cdf7343537285865a56ff6767922e6e2980b). Both authored by GPTLITOWN05. Cross-family LIT review acceptance is as reported in the public offer; private seals not reopened. The owner shares the LIT author's model family; this is not blind or independent review.
- DZT reviewer CLDDZTREV01's ACCEPT SCOPED proof review #478, records/dzt/DZT_SD011_SD012_PROOF_REVIEW.md (blob aa37d748678d68b67e0cbd06cdd8043cdf6fc1e3), read in full. Earlier SD-008–010 owner assessment #475 (blob 3a4a69ccb2fd5b65748a848aa0f77dccd51f4730) and review 6246736901 checked for assumptions, not re-audited in full. SD-009 is reviewed, not adopted.
- dyad-v6.4.24, DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3 §6.11, DYAD-THM-Q403-PHASELAW; dzt-v0.20, DSN blob a7acac26d82e6ae1f7b56e2905169fc1552d4168, §§6.3,7. The magnitude and sign laws govern; no owner closed-form proof is re-certified here. The old v0.19 remarks about sign still being a proposal in #475 are historical, superseded by v0.20. The p=16 wording point of review 6246736901 remains an explicit edition-preparation obligation, not a blocking finding in #475.
- No external literature source text, novelty claim, source validation event or dynamical/physical interpretation. Preserve the separation from O3/B1.

Set $p=4s\ge12$, $L=\zeta_p$, $I=L^s$, $K_p=\mathbb Q(L)$, $E_p=K_p^+$ and $d=\varphi(p)/2$. The nonzero amplitude $M_p=Q_p/(IL^3)$ is the same Case-V $(4,(0,3))$ cascade as the adopted norm laws. The zero case $p=8$, other channels and exponent zero in generation statements remain excluded.

## 2. SD-011 — moments and profiles, exact scope

Proposed disposition: ACCEPT SCOPED. The written asymptotic/profile statements are theorem-grade conditional on DYAD-THM-Q403-PHASELAW alone; no dependence on the norm sign, SD-008, SD-009 or SD-010 conclusions. No RID is allocated here.

Represent real embeddings by units $0<a<p/2$. Put $b=p/2-a$, $x=\pi b/p$, $\gamma=(-1)^{s-1}$, $e=\gamma\chi_4(b)$. The change $a\mapsto b$ permutes the unit half-system: both are odd, and odd primes dividing $p$ divide $p/2$. The real-conjugate expression from the closed form is
$$m_p(b)=M_{p,p/2-b}=\frac{\cos(2x)+e\sin(2x)}{16\sin^4x(2\cos(2x)-1)}.$$
Here $b$ ranges over the units in $(0,p/2)$; $b=p/6$ is not a unit on the stated family. This is the labelled list of embeddings, not an ordered list of amplitudes and not a dynamical orbit.

For each **fixed** integer $k\ge1$ define $S_k=\operatorname{Tr}_{E_p/\mathbb Q}(M_p^k)$ and $A_k=\sum_b|m_p(b)|^k$. For $r>1$ let $J_r=\sum_{v\mid p}\mu(v)(p/v)^r$, $C_r=\sum_{v\mid p}\mu(v)\chi_4(v)(p/v)^r$, where $\mu(v)$ is the Möbius function; $\beta(r)=\sum_{n\ge1}\chi_4(n)n^{-r}$, and $\zeta(r)=\sum_{n\ge1}n^{-r}$. Both series are absolutely convergent at the arguments used here. The law for either moment is
$$
\frac{\zeta(4k)J_{4k}}{16^k\pi^{4k}}
+\frac{2k\gamma\beta(4k-1)C_{4k-1}}{16^k\pi^{4k-1}}
+\frac{2k(3k+1)\zeta(4k-2)J_{4k-2}}{3\cdot16^k\pi^{4k-2}}
+O_k(R_k(p)),
$$
with $R_1=p(1+\log p)$ and $R_k=p^{4k-3}$ for $k\ge2$ (potentially different remainders for the signed and absolute sums). Uniform in admissible $p$ for each fixed $k$; not a simultaneous limit in $p,k$.

**Owner derivation check.** Near $b\le p/8$, write $16x^4m_p(b)=H_e(x)=(x/\sin x)^4(\cos2x+e\sin2x)/(2\cos2x-1)$. The numerator is $1+2ex-2x^2+O(x^3)$ and the combined denominator $(\sin x/x)^4(2\cos2x-1)=1-(14/3)x^2+O(x^4)$. Consequently $H_e=1+2ex+(8/3)x^2+O(x^3)$ and the quadratic coefficient of its $k$-th power is $8k/3+2k(k-1)=2k(3k+1)/3$. Both signs have bounded third derivatives on the compact near interval for fixed $k$, and $H_e\ge0$, so the signed/absolute expansions agree there. Summing the remainder gives $O_k(p^{4k-3}\sum_{b\le p/8}b^{-(4k-3)})$, precisely the stated near orders.

Far from the fourth-order pole one must retain the displaced simple pole. For $t=2x>\pi/4$, factoring the denominator and using the sine chord inequality gives $|2\cos t-1|\ge (2\sqrt2/(3p))|6b-p|$; $\sin(t/2)>3/8$ and the numerator modulus is at most $\sqrt2$. Thus $|m_p(b)|\le128p/(27|6b-p|)$. A nonzero integer $|6b-p|$ has at most two such labels, so the far sums are $O(p(1+\log p))$ for $k=1$ and $O_k(p^k)$ for $k\ge2$, absorbed in the error. This explicitly handles the moving pole rather than expanding there. Extending each near power sum to infinity costs $O_k(p)$ after its factor $p^r$; inclusion-exclusion and complete multiplicativity of $\chi_4$ then give the displayed $J_r,C_r$ terms.

At $k=1$ the three coefficients are $1/1440,\gamma/256,1/36$ (ordinary convergent-series special values); this matches SD-010 exactly at those orders. The remaining SD-010 terms satisfy $|A|\le p(1+\log p)$, $|B|\le3p(1+\log p)$ in the notation of #475, so its exact formula has the required remainder. This is consistency, not a second exact trace proof. At $k=2$ the coefficients are $1/2419200,61\gamma/11796480,1/25920$; the remainder is $O(p^5)$. The series form of the law does not require the special-value simplifications.

**Labelled profile and sharp share.** Extend $v_p(b)=16\pi^4p^{-4}m_p(b)$ by zero off the finite unit half-system and put $w_p(b)={\bf1}_{(b,p)=1}b^{-4}$ for all positive integers. On the near interval $|H_e-1|\le Cx$ gives a total $O(p^{-1}\sum b^{-3})$. The far $v_p$ sum is $O(p^{-3}(1+\log p))$, the far mask tail $O(p^{-3})$. Hence $\|v_p-w_p\|_{\ell^1}=O(p^{-1})$. For every set $P$ of odd primes, the mask $w_P(b)=b^{-4}{\bf1}_{b\ {\rm odd},\,q\nmid b\ {\rm for\ all}\ q\in P}$ is realized as an $\ell^1$ cluster limit along $p_n=2^{n+2}\prod_{j\le n,\,q_j\in P}q_j$, enumerating the odd primes $q_j$. Pointwise mask convergence plus domination by $b^{-4}$ proves sufficiency. Conversely, convergence in $\ell^1$ forces convergence of each prime coordinate, which takes only the two values $0,q^{-4}$, and hence eventual stabilization of each prime indicator. These determine every other mask coordinate. This proves the claimed cluster-set characterization, including infinite sets $P$, without a prime-distribution premise.

With $F_k=|m_p(1)|^k/A_k$, boundedness of the profiles and the fixed-$k$ power difference inequality give
$$F_k(p)=\left[\zeta(4k)\prod_{q\mid p,\ q\ {\rm prime}}(1-q^{-4k})\right]^{-1}+O_k(p^{-1}).$$
The mask sum lies between 1 and $(1-2^{-4k})\zeta(4k)$; the upper endpoint is attained on powers of two, the lower approached along products of increasingly many initial odd primes times four. Thus
$$\liminf F_k=[(1-2^{-4k})\zeta(4k)]^{-1},\qquad \limsup F_k=1.$$
These are limiting endpoints, not finite-$p$ bounds. The extremal embedding theorem SD-009 would additionally identify $b=1$ as the unique maximum for all admissible $p$; the share law itself does not need that theorem.

## 3. SD-012 — field lattice and exact conductor

Proposed disposition: ACCEPT SCOPED. Distinguish general cyclotomic-field identities from their application to $M_p^k,Q_p^k$. The latter depends on SD-009 in addition to the owner closed form; SD-009 is not yet a governing DZT result. No new external number-theoretic novelty claim.

For admissible $p,q$, set $g=\gcd(p,q)$, $l=\operatorname{lcm}(p,q)$. The elementary identities $K_pK_q=K_l$ (Bezout of $l/p,l/q$) and $K_p\cap K_q=K_g$ (Galois degree formula and $\varphi(p)\varphi(q)=\varphi(l)\varphi(g)$) also hold for arbitrary positive moduli. Taking real elements gives $E_p\cap E_q=E_g$ and $K_p\cap E_q=E_g$. In $\operatorname{Gal}(K_l/\mathbb Q)$ the stabilizer fixing $E_p$ consists of residues $a\equiv\pm1\bmod p$. To fix both real fields, the two signs must agree modulo $g$ because $4\mid g$. The common stabilizer is exactly $\{1,-1\}$ modulo $l$, by compatibility in the Chinese remainder theorem. For $K_p,E_q$, the first sign must be positive, so the common stabilizer is trivial. Hence
$$E_p E_q=E_l,\qquad K_p E_q=K_l.$$

For an arbitrary positive $n$, if $E_p\subseteq K_n$, then $E_p\subseteq E_h$ with $h=\gcd(p,n)$ by the full-field intersection. For $h\in\{1,2\}$, $E_h=\mathbb Q$, which cannot contain $E_p$. If $h\ge3$ is a proper divisor of $p$, then $\varphi(h)<\varphi(p)$: reducing an odd prime exponent or dropping an odd prime reduces the totient, and reducing the exponent of 2 in a multiple of 4 reduces it strictly, including reduction to exponent zero. Consequently $[E_h:\mathbb Q]<[E_p:\mathbb Q]$. This is a contradiction unless $h=p$. Conversely $p\mid n$ gives both inclusions. The same full-field intersection and strict degree argument yields
$$E_p\subseteq K_n\ \Longleftrightarrow\ p\mid n,\qquad K_p\subseteq K_n\ \Longleftrightarrow\ p\mid n.$$
The conductor, defined as the smallest such $n$, is exactly $p$ for both $E_p,K_p$.

SD-009 implies $\mathbb Q(M_p^k)=E_p$ and $\mathbb Q(Q_p^k)\in\{E_p,K_p\}$ with the stated divisibility criterion for every nonzero integer $k$. Thus these values and all their conjugates generate fields of conductor $p$ (normality preserves the generated field under conjugation). For real conjugates of powers of $M_p$, absolute value is multiplication by a rational sign. The factor $IL^3$ and each conjugate thereof have modulus one, so absolute values of conjugates of $Q_p^k$ generate the same real field as those of $M_p^k$. Values in these families at two distinct admissible parameters cannot share a minimal-polynomial root: such an equality up to conjugacy would identify their generated fields and hence conductors. No inversion from approximate magnitudes is established.

For $k,j\ne0$, the pair $(M_p^k,M_q^j)$ generates $E_l$. Its joint Galois orbit therefore has $\varphi(l)/2$ points, a fraction $2/\varphi(g)$ of the Cartesian product of the individual orbits. Equivalently, unit representatives modulo $p,q$, modulo their sign symmetries, are compatible iff their residues agree up to sign modulo $g$. Surjectivity onto the compatible pairs follows by CRT, and the lift is a unit. Linear disjointness holds iff the fraction is one, i.e. $\varphi(g)=2$; on $4\mid g$ this is exactly $g=4$. These are algebraic orbit counts, not probabilistic independence.

## 4. Coherent arithmetic package, without premature adoption

The following is a dependency map for a future whole-package decision, not a new adoption or a release plan authorized by the PI.

| Result | Minimal substantive assumptions | Proposed treatment |
|---|---|---|
| SD-001 signed norm | DYAD closed form; magnitude for the signed-value corollary | Already governing v0.20; keep magnitude and sign distinctions |
| SD-008 integral scaling and valuations | DYAD closed form + adopted norm magnitude | Existing reviewed conditional theorem proposal #475 |
| SD-009 generation of every nonzero power | DYAD closed form | Existing reviewed conditional theorem proposal #475 |
| SD-010 exact trace, positivity and asymptotic | DYAD closed form | Existing reviewed conditional theorem proposal #475 |
| SD-011 fixed-$k$ moments, profiles and sharp shares | DYAD closed form | Scoped complete conditional theorem, prospective identity/grade subject to PI |
| SD-012 conductor of the generated fields, separation, joint orbit | DYAD closed form + SD-009 generation | Conditional field-theoretic corollaries of generation; no separate RID requested yet |

Keep the combined consequences explicit: SD-008+009 give the full-degree primitive polynomial $P_p(X)=2^D\operatorname{minpoly}_{\rm monic}(M_p)$, where $D=d/2+[p=2^j]+[p=3\cdot2^j]$. With the adopted signed norm, its constant term is $(-1)^{d+\nu(p)}\ell(p)^2$ (here $\nu(p)$ is the adopted negative-norm indicator). SD-008+010 give trace integrality; SD-009+010 identify the monic minimal polynomial's next-to-leading coefficient as $-T_p$, and SD-008 supplies the primitive normalization, yielding $-2^D T_p$ for $P_p$. These combinations are not independent new premises. SD-011's asymptotic law is not a substitute for SD-010's exact trace formula, nor do fixed-$k$ moments determine a uniformly controlled all-$k$ polynomial reconstruction.

The mixed SD-007/008 offer now has separate reviewed mathematical assessments (#483 and #475), but the PI explicitly rejected selecting $q_m$ and weakening B1. Future queue disposition must identify both parts' distinct scopes and not infer adopted B1 use from an arithmetic verdict. The SD-009/010 and SD-011/012 offers likewise remain open until an authorized receiver disposition; no state edit here. Any adopted edition requires the explicit exact PI decision, complete public proof/evidence and receiving review; no new edition number or automatic promotion proposed. B1's final strict invariant weight problem and B2 remain separate.

## 5. Evidence and limits

New owner-session supplementary exact checks: integer cross multiplication modulo $x^3$ of $(3+6ex-6x^2)^k$ against $(3-14x^2)^k$ times the proposed quadratic Taylor polynomial of $H_e^k$ (common scaling by 3). For $1\le k\le32$ and both $e=\pm1$: 64 checks, zero mismatches; all 64 reversed-linear-sign controls rejected. Direct unit stabilizer test in $K_{\operatorname{lcm}(p,n)}$: for every $p=12,16,\dots,64$ and $1\le n\le80$, enumerate units fixing $K_n$ and test whether each restricts to $\pm1\bmod p$; 1120 pairs, zero disagreement with $p\mid n$. This does not substitute degree or divisibility into the test. These are bounded session checks, not a standalone archived executable certificate, not an independent LIT review and not proofs of the asymptotic or all-modulus claims.

The merged #478 reviewer record reports its actual native 40-digit moment checks, exact stabilizer tests and evidence hashes; neither its scripts nor the private LIT scripts were rerun here. In particular retain the reported correction to LIT's earlier tautological conductor check; do not present that as validation. The written proofs and their explicit dependencies are the grounds for the proposed ACCEPT SCOPED, not finite calculations. No native full-repository check, no new adoption, no DSN/pipe-state change, no RID allocation or merge.

Request change-focused CLDDZTREV01 review of the owner derivation, exact scope, dependency map and combined consequences. Disclose that the reviewer already checked SD-008–012 and that this owner shares the proof author's model family; do not label this fresh independent proof review. No B1 advancement is inferred from this arithmetic assessment.
