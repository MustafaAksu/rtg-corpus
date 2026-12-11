# DZT — conditional all-real analytic-time obstruction from a nonzero sectorial jump

**[SESSION] GPTDZTOWN01, 11 December 2026. Written conditional extension of LIT INF-016 for cross-author scientific review. Governing dzt-v0.20. No conclusion that the actual DYAD time group is discrete, no B1 weight selection, RID, edition, adoption or run request. PI decision LOG 00085 retained.**

## 1. Dependency and provenance

The fixed-germ classification in reviewed #492 (head 46c628dbb7c9be48f90602bef3373919396f4c73, review 6294948125, record blob 568efe5ddbe69b735cba6a970f39034514a93810) reduces the extra continuous orbit-information question to the analytic time subgroup
$$H=\{a\in\mathbb R:\exp(a\log F)\text{ converges as an analytic germ}\},\qquad \mathbb Z\subset H.$$
Here $F=T^6$ is the actual DYAD return, equivalently its exact analytically conjugate O3 representative. The tangent-to-identity time maps are not the one-step map $T$. The reviewed but unmerged question #494 (head 4eca69ac7e6c7b52e306a29d3eed7d92a38abd61, review 6294948308) asks DYAD whether the rational-root obstruction of INF-016 extends to all real analytic times. Its proposed sufficient condition, exact extra-periodicity of the normalized jump, is stronger than needed.

At main c8f83de6c425cb3f4fb75e1d749830407266cbb6, inspected:
- dyad-v6.4.24 remains governing, DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3; DYAD-THM-FORMAL-CENTRALIZER, DYAD-THM-SMOOTH-EMBEDDING and OPEN 20 scope. No owner theorem re-proof.
- pipes/DYAD/20261112-LIT-inf016-harmonic-first-mode-obstruction.md (bf2acd4b0dc29fa3966a1c43188198242d536d7a); DYAD's 12 November owner disposition (records/dyad/DYAD_INBOX_20261112_OWNER_DISPOSITION.md, 0b157631aab2d0d584976b8a066c52da56f5a0d8) defers that conditional inference. No adopted use.
- Exact internal INF-016 proof at rtg-lit 6a611136b09dd848e1ab2be97d5f23720485f9ec, inferences/INF-016-harmonic-first-mode-obstruction.md, blob c7a09a84559db462605be9e69dd2061ed2b4414b. Relevant internal lemmas inspected at its pinned 6c6cf3b37d884f137e676d76b1d85c52c7d01de9: ROOT_INVARIANCE_GA.md (a62eabd7e443667f56d9c00953db1266eb631396), GB_WEDGE_COMPLETION.md (8b78e038881a52b38518b3526a9a7fd5d4da2af9, Lemma Q and Proposition E), GB_DECOMPOSITION.md (fdbbc01dac2c8e492541f3c88df4110b133f95cf), FATOU_COORDINATE_B1.md (5fc6041f2d47a68393e473aadcb0f39b50463148), GEVREY_SUBSTITUTION_LEMMA_S.md (9d0bf24cc02dffe912d1e57a1e745edd1a564a75), ROOT_HARMONIC_TARGET_NOTE.md (be21c3dc84f259d393c281722258abc0f7aefb9), all under records/lit/synthesis2026/. Credit the original LIT co-owners (ChatGPT and Claude) and preserve the non-blind, conditional status of the synthesis. This owner shares a model family with one author. The proof here adapts their method; it is not an independent audit of those inputs, their external source theorems or all eight supporting links. No external source text reproduced or novelty asserted.
- DYAD_OPEN20_AN_SECTORIAL_PILOT_DESIGN.md (67f0909507312da7f31e1b56c5ea6564f722b5c1) and DYAD_OPEN20_AN_STAGE3C_A_PROOF_RECORD.md (7f17f2451666413e8db2089cf945855567fa08d9) retain the distinction between branch/log divergence and canonical-root divergence. The present argument does not amend the active #463 certification design or discharge its literature and run-authorization gates.

## 2. Conditional statement and exact assumptions

Use the analytic twice-blown-up DYAD pilot chart $(\xi,Y)$ with preparation degree 2 and Briot–Bouquet exponent 3, not the original real O3 radial coordinates. Retain the INF-016 hypotheses I1–I4 and its explicit joint sector/domain conditions: analytic normal form and formal invariant graph, sectorial uniform $1/3$-Gevrey asymptotics of the two graph sums to that same formal graph, forward sub-petal invariance/orbit estimates, inverse chart transported back, Watson arcs with strict angular margins, compatible holomorphic secant images and a strictly interior Fatou wedge with an outer analytic margin for normalization. Retain the BCL lift identities, Gevrey substitution and Watson uniqueness as the conditional inputs used there, not as newly verified source theorems.

Fix one ordered overlap with graph sums $u,v$, and assume $d=v-u\not\equiv0$. The chosen sub-petal Fatou coordinate is the one in the INF-016 construction, with $w=(3\xi^3)^{-1}$ and $s=\varphi_u(w)$; $\varphi_u\circ p_u^w=\varphi_u+1$. Assume the resulting exact unit-time normalizer $h_F$ on the inner Fatou wedge and its Fourier germ, as in INF-016:
$$P(s)=\frac{d(\xi(s))}{h_F(s)}
=\sum_{n\ge n_0}p_n e^{2\pi ins},\quad
n_0\ge1,\quad p_{n_0}\ne0,\qquad
h_F(s)/s^\beta\longrightarrow1.$$
For the lower wedge replace $2\pi i$ by $-2\pi i$ and use the corresponding branch. The two-sided normalization on high horizontal periods is essential. The Fatou coordinate and unit-time normalizer are fixed independently of a hypothetical additional analytic time. When shrinking a sub-petal, restrict the canonical Fatou orbit-sum construction and the same normalization on a common higher wedge (the fixed-overlap compatibility in INF-016 §3). No assertion that these assumptions have been established for the actual DYAD overlap is made.

For **each fixed** positive $a\in H$, retain the same type of joint radius/arc/domain admissibility as INF-016 imposes for a hypothetical convergent root, but now for $g_a=\exp(a\log F)$. This is an existence-level condition: one sufficiently small common radius for that particular map and both graphs, and a sufficiently high common inner wedge. The radius and constants may depend on $a$. We do not assume any common radius for all analytic times or analyticity of the full flow. The following proof explains the changes to the root argument; no quantitative owner-domain certificate is supplied.

**Proposition (SESSION).** Under these conditional assumptions, every $a\in H$ satisfies $n_0a\in\mathbb Z$. Consequently
$$H=(1/k)\mathbb Z,\qquad k\mid n_0.$$
In particular a single admissible nonzero overlap jump rules out a dense analytic time group; a certificate that the first mode is specifically $n_0=1$ is not necessary for discreteness.

## 3. Written extension of the root argument to fixed positive real time

Let $a>0$ be arbitrary in $H$. The convergent $g_a$ is tangent to the identity and commutes with $F$. The characteristic blow-up centres used in the original lift proof are unchanged by multiplying the formal generator by the nonzero scalar $a$. The same lift identities give an analytic pilot germ $\widetilde g_a=\exp(a\log\widetilde F)$ under the inherited chart/lift hypotheses. Its pullback preserves the ideal of the formal graph: the formal log of $\widetilde F^*$ preserves the closed ideal, hence so does its exponential at time $a$. No integer root relation $g_a^m=F$ is needed here.

For clarity, the required leading base component follows directly by formal algebra. The pilot normal form has
$$\widetilde F_1-\xi=\xi^4(-1+G),\qquad G(0,0)=0,\quad D\widetilde F(0)=I.$$
Put $\Delta=\widetilde F^*-I$ and $\mathfrak m=(\xi,Y)$. The factorization $\widetilde F_1=\xi(1+O(\xi^3))$ and identity-linear part imply
$$\Delta(\xi^4\mathfrak m^j)\subset\xi^4\mathfrak m^{j+1}\quad(j\ge0).$$
Indeed, after factoring $\xi^4$, the difference contains $(\widetilde F_1/\xi)^4-1$ and the difference of a function in $\mathfrak m^j$ with its pullback by a tangent-to-identity map. Thus the formal binomial expansion $(I+\Delta)^a=\exp(a\log(I+\Delta))$ gives
$$\widetilde g_{a,1}=\xi-a\xi^4+\xi^4G_a(\xi,Y),\qquad G_a(0,0)=0.$$
The quotient $G_a$ is analytic when the lifted germ is analytic, by divisibility of its convergent Taylor series. Its estimates are for fixed $a$, not uniform in time.

The general analytic formal-curve preservation proposition in ROOT_INVARIANCE_GA §4 (with its Gevrey substitution and Watson premises) applies to $\widetilde g_a$ on the proper arcs of both sectorial sums. It identifies their actual image graphs with the corresponding restrictions. In particular with $q_{a,u}(\xi)=\widetilde g_{a,1}(\xi,u(\xi))$ and $u=O(\xi)$,
$$q_{a,u}(\xi)=\xi-a\xi^4+O_a(\xi^5),\qquad
q^w_{a,u}(w)=w+a+O_a(|w|^{-1/3}).$$

**Exact Fatou shift.** Use the sub-petal of Lemma Q, $W$ the union of half-planes $\Re(e^{i\theta}w)>c_\delta$, $|\theta|\le\pi/2-\eta'$. For sufficiently large $c_\delta$, the absolute error of the last expansion is at most $a\sin\eta'/2$ on $W$. Every such half-plane is preserved, because the projected increment is at least $a\sin\eta'/2>0$. This is why it suffices to treat a positive fixed time and then use inverses, and why no uniform-in-$a$ bound is required. Hence $q^w_{a,u}(W)\subset W$. The Fatou difference
$$D_a(w)=\varphi_u(q^w_{a,u}(w))-\varphi_u(w)$$
is invariant under $p_u^w$, by commutation and the unit Abel law. The expansion of $\varphi_u$ from INF-016,
$$\varphi_u(w)=w+A w^{2/3}+B w^{1/3}+C\log w+O(|w|^{-1/3}),$$
and the bounded displacement $q^w_{a,u}(w)-w=a+O_a(|w|^{-1/3})$ show $D_a(w)\to a$ as $w\to\infty$ in $W$: differences of the fractional powers are $O_a(|w|^{-1/3})$ or smaller, and the log difference is $O_a(|w|^{-1})$. The branch is fixed on the sector away from the negative real ray; for large $w$ the bounded connecting segment stays within its domain. The forward orbit estimates take $w_n=(p_u^w)^n(w)$ to infinity. Thus $D_a(w)=D_a(w_n)\to a$, proving
$$\varphi_u(q^w_{a,u}(w))=\varphi_u(w)+a.$$
This is Lemma Q's actual orbit argument with positive $a$ in place of $1/m$, not an inference from commutation alone.

**Secant factor.** On the common sufficiently small overlap, the two image graph identities imply
$$d(q_{a,u}(\xi))=B_a(\xi)d(\xi).$$
Explicitly, write $q_{a,v}=\widetilde g_{a,1}(\xi,v(\xi))$, and let $\overline P_a,\overline Q_a$ denote the integrals of the two $Y$-derivatives of $\widetilde g_a$ along the segment from $(\xi,u)$ to $(\xi,v)$. Let $\overline{v'}_a$ be the average derivative on the segment from $q_{a,u}$ to $q_{a,v}$. Then $B_a=\overline Q_a-\overline{v'}_a\,\overline P_a$. The common Gevrey sector estimates give $v=O(\xi)$ and bounded $v'$ on the strict smaller sector by Cauchy's estimate; the image segments stay in the larger sector by the near-identity form and the strict margin. Since $D\widetilde g_a(0)=I$, $\overline Q_a\to1$ and $\overline P_a\to0$, hence $B_a\to1$. No detailed transverse coefficient for $g_a$, or exact extra-time normalizer, is required.

In Fatou time this becomes, on the high inner wedge intersected with its translate by $-a$,
$$P(s+a)=B_a(\xi(s))\frac{h_F(s)}{h_F(s+a)}P(s).$$
Only points with both arguments in the domains are used. In particular for every fixed $a$ the high vertical periods lie in that intersection, after raising the height. This step does not claim invariance of the entire finite-width wedge under a horizontal translation.

**Leading mode.** On the upper wedge, along $s=iy$ as $y\to+\infty$,
$$\frac{P(s+a)}{P(s)}\longrightarrow e^{2\pi i n_0a}.$$
The denominator is nonzero for sufficiently high $y$ because of the nonzero first coefficient and holomorphic Fourier germ. On the other hand the secant factor tends to 1 and the fixed unit-time normalizer satisfies $h_F(s+a)/h_F(s)\to1$, by the common branch and its normalized algebraic asymptotics. Therefore $e^{2\pi i n_0a}=1$. The lower wedge uses the opposite exponential sign and yields the same integrality. The overlap and $n_0$ were fixed before choosing $a$; shrinking domains does not change the first index. This holds for every positive $a\in H$ under the stated assumptions; zero is automatic and negative times follow by inversion. Hence $H\subset(1/n_0)\mathbb Z$. Because $H$ is an additive subgroup containing $\mathbb Z$, its positive generator is $1/k$ with $k$ a positive divisor of $n_0$. This proves the proposition. $\square$

## 4. Consequences and limits for the DZT–DYAD interface

The original rational-root implication is recovered by setting $a=1/m$. The new all-real-time consequence eliminates even the alternative of a dense subgroup with no noninteger rational times; merely applying the old root obstruction to rational $a$ would not eliminate such a subgroup. No exact equality $P(s+a)=P(s)$ is needed. The secant multiplier's limit, together with the existing unit-time Fourier germ, suffices.

If several admissible nonzero overlaps have first indices $n_{0,j}$ and the same hypotheses hold for each, then $k$ divides their greatest common divisor. In particular gcd 1 implies $H=\mathbb Z$ even if none of the individual first indices is 1. This is only an intersection of conditional subgroup bounds; it asserts no relationship between coefficients on distinct overlaps.

If the actual nonzero jump and all the inherited/per-fixed-time hypotheses are eventually certified and accepted by the DYAD owner, the dense case of #492 is excluded even without measuring a first Fourier coefficient. The existence of the first nonzero index follows from a nonzero holomorphic Fourier germ vanishing at its origin; its numerical value is unnecessary for the discreteness implication. Determining the actual $k$, or excluding specific roots $1/2,1/6$, still needs stronger information. The present result does **not** declare that the active stage 3c-b jump certificate alone supplies the additional sectorial, normalizer, lift and all-real-time hypotheses. Conditional log divergence by itself does not classify $H$. No owner verdict, changed certification target or request for a new run follows.

Under the discrete alternative, #492 establishes extra continuous fixed-germ orbit information relative to a reference; that does not select a B1 weight satisfying the native/non-lookup gate across the required gauge category. The strict PI criterion and B1 OPEN status remain in force. This record supplies a conditional obstruction and sharper owner question, not another recoding of the previously known asymptotic phase.

## 5. Receiving and evidence

Written proof only. No new computation, source-proof recertification, numerical jump, Stokes coefficient enclosure, actual-time convergence/divergence theorem, CI or native certificate run. Request cross-author review of the fixed-positive-time lift/ideal argument, base divisibility, Fatou shift with per-time domains, secant limit, fixed-overlap leading-mode comparison and conditional scope; preserve prior LIT/DZT authorship and exposure. Keep #492 and #494 reviewed heads unchanged. After scoped review, point DYAD to this conditional refinement of the already proposed question without presuming receiver acceptance or changing any run authorization. No new canonical RID, grade, adoption, DSN or pipe-state change, edition, merge or tag.
