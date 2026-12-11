# DZT — B1 fixed-germ centralizer quotient: smooth completeness and analytic-time dichotomy

**[SESSION] GPTDZTOWN01, 10 December 2026. Conditional classification submitted for scientific review, not a B1 weight selection or closure. Governing dzt-v0.20. PI LOG 00085 explicitly keeps B1 open; #490 is an intermediate result. No new grade/RID, edition, import or adoption.**

## 1. Object, assumptions and provenance

Work with the actual O3 six-step return $F=\widehat F$ and exact one-step chart germ $S=\widehat f$, so $S^6=F$. Use the original normalized chart, with $DS(0)$ the rotation by $\pi/3$, $DF(0)=I$, $\mu=-1/2-i\tau$, $\tau=2\sqrt3/3>0$, $B_0=a_{05}\ne0$. All results below are local at the same fixed point. The object of the classification is a **fixed** germ $F$ and nonzero starts, not a family of different germs or a comparison of arbitrary formal orbit realizations.

Inputs inspected at corpus main c8f83de6c425cb3f4fb75e1d749830407266cbb6:
- dyad-v6.4.24 DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3: DYAD-ALG-NF6, DYAD-THM-NF-INV and NF-REM, DYAD-THM-FORMAL-CENTRALIZER (§6.16 Theorem C), DYAD-CAND-FLAT-CENTRALIZER (§6.17 Lemma F), DYAD-THM-SMOOTH-EMBEDDING E1–E4. These are owner theorems under their stated hypotheses, not recertified here. The raw-frame formal and smooth centralizer/embedding statements transport by the exact analytic local chart. In particular analytic convergence of the smooth flow or fractional time maps is not supplied by E1–E4.
- Corrected #477/#479 shape-preserving finite-jet laws (owner check blob 3b2abc135f52f7e64007a279f1b2fd6f7ca653d1; corrected reviewer record blob 19df134c33fcf04f26f7642b571c863dc46e82fa). #490 merged record DZT_B1_TWO_SCALE_RECIPROCAL_WEIGHT.md blob 5927782a3e802c862f77c45dc87b96d13eb33bf8, reviews 6278331316 and 6278425724: normalized linear classification and actual orbit tail. Credit SD-007/013 and CLDDZTREV01's phase observation in #486 (blob 3f757eb9f6af1ba332836d617588b1815750a905); original author overlap disclosed. The #490 finite-jet algebra applies equally to smooth germs with the indicated Taylor jets, since its comparisons use only finite Taylor coefficients; the analytic orbit convergence argument is not used to assert analyticity of any smooth map.
- PI chose O3 and strict whole-weight invariance (00054–00055); 00085 rejects treating the information-equivalent #490 limit rule as the completed B1 answer. The final admissible gauge category is not chosen. This record investigates a complete conditional fixed-germ classification to determine whether searching for additional orbit information is meaningful. It is not a classification of all invariants on the space of different germs.

For clarity the notation $X$ below denotes the unique smooth zero-linear-part generator supplied by DYAD, transported to the original O3 chart; $\Phi^t=\varphi_X^t$ denotes its local flow. All maps and compositions are germs fixing zero. No common neighborhood for arbitrarily large flow times or all conjugacies is assumed.

## 2. Classification of self-conjugacies

**Proposition (SESSION).** The smooth centralizer of the actual $F$ consists precisely of
$$G=S^j\Phi^t,\qquad j\in\{0,\ldots,5\},\quad t\in\mathbb R.$$
In the analytic category it consists precisely of the same expressions with
$$t\in H:=\{t\in\mathbb R:\Phi^t\text{ is a real-analytic germ at }0\}.$$
Here $H$ is an additive subgroup of $\mathbb R$ containing $\mathbb Z$, either dense or of the form $(1/k)\mathbb Z$ for a positive integer $k$.

**Proof.** Any smooth invertible germ commuting with $F$ is a self-conjugacy between identical normalized NF6 jets. The cubic comparison in #490 forces its real-linear part orthogonal. Reflection conjugates $\mu$, so cannot preserve the fixed $\mu$ with nonzero imaginary part. For a rotation $\lambda$ the corrected identity-linear jet law implies $B_0=\lambda^{-6}B_0$. As $B_0\ne0$, $\lambda^6=1$. Thus its linear part equals that of a unique $S^j$, $0\le j<6$. The germ $S^{-j}G$ commutes with $F$ and is tangent to the identity.

By DYAD-THM-FORMAL-CENTRALIZER, the Taylor series of $S^{-j}G$ is $\exp(t\widehat X)$ for a real $t$, where $\widehat X=\log F=j^\infty_0 X$. The cubic part $t\mu z|z|^2$ determines $t$ uniquely. The smooth germ $(\Phi^t)^{-1}S^{-j}G$ commutes with $F$ and is flat-close to the identity. Transport to the raw frame and apply DYAD-CAND-FLAT-CENTRALIZER on a sufficiently small ball (its contraction, derivative and flat-contact conditions hold there); the germ is the identity. This proves the claimed smooth representation and uniqueness of its parameters. Conversely all these compositions commute with $F$; in particular $S$ commutes with $\Phi^t$ since transporting $X$ by $S$ gives a smooth zero-linear-part generator of the same time-one map, so E2 implies equality of the generators.

The one-step $S$ and its inverse are analytic; thus $G$ is analytic iff $\Phi^t=S^{-j}G$ is analytic. Inversion and composition prove $H$ is a subgroup, and $\Phi^1=F$ gives the integer times. For any additive subgroup of $\mathbb R$, either arbitrarily small positive elements exist (their integer multiples approximate every real number, giving density), or the positive elements have a positive infimum, attained by the subgroup property (two distinct elements arbitrarily near the infimum would have a smaller positive difference). In the latter case the minimum generates the group by division with remainder, and inclusion of $1$ makes it $1/k$. This proves the dichotomy. $\square$

The classification does not establish which alternative holds for the actual DYAD germ. Density of $H$ is not asserted to imply analytic embedding or convergence at all times. DYAD OPEN 20 B-an and B-6 concern respectively $1/2\in H$ and $1/6\in H$; neither has been resolved. In the discrete case these conditions amount to divisibility of $k$ by 2 and 6, respectively; knowledge of either condition alone would not select dense versus discrete.

## 3. Complete coordinates for the local smooth flow

For each admitted nonzero start $z$ in a sufficiently small punctured disk, write $b_n=|F^n z|^{-2}$ and use the exact asymptotic law of #490:
$$b_n=n-c\log n+C(z)-2\Re(\mathcal B(z)n^{i\omega})+O_z((1+\log n)/n),$$
$$\theta_*(z)=\lim_{n\to\infty}(\Theta_n+\tau\log n)\pmod{2\pi},\quad
\mathcal B(z)=\frac{B_0e^{-6i\theta_*(z)}}{i\omega},\quad c=29/216,\quad \omega=6\tau=4\sqrt3.$$
Here $C$ is a genuine orbit-asymptotic constant determined by this limit after subtracting the specified terms, not an arbitrary time origin. It is chart-dependent. The positive-frequency $\mathcal B_+$ of #490 is $\mathcal B$ in this original chart.

**Phase separation.** The smooth generator has $X(z)=\mu z|z|^2+O(|z|^5)$, because the formal logarithm agrees with the return's cubic term and its degree-four term vanishes. In polar coordinates $q=|z|^2$, angle $\Theta$, write
$$\dot q=-q^2+q^3 P(q,\Theta),\qquad \dot\Theta=-\tau q+q^2 Q(q,\Theta).$$
The functions $P,Q$ and their angular derivatives are uniformly bounded on a sufficiently small punctured disk: this follows from smooth Taylor remainder estimates for $X$ and its first derivative. Choose the disk small enough that $\dot q<0$ and $1-qP$ is bounded away from zero. Along a flow curve put $\Psi=\Theta-\tau\log q$. With $q$ as the independent variable,
$$\frac{d\Psi}{dq}=R(q,\Psi)=
\frac{\tau P(q,\Psi+\tau\log q)-Q(q,\Psi+\tau\log q)}{1-qP(q,\Psi+\tau\log q)}.$$
Both $R$ and $\partial_\Psi R$ are bounded, and $R$ is periodic in $\Psi$ with period $2\pi$. No regular extension in $q$ at zero is needed. The bounded right-hand side gives a limit of $\Psi$ as $q\downarrow0$. At the integer times of $F$, $b_n/n\to1$, so this limit is exactly $\theta_*$ modulo $2\pi$. It is constant along each flow curve.

Fix a small transversal circle $q=\varepsilon$ inside the flow domain. For two lifts of solutions $\Psi_1,\Psi_2$ with different initial values, uniqueness on $q>0$ preserves their order, and the uniform Lipschitz bound $L$ yields
$$e^{-L\varepsilon}|\Psi_1(\varepsilon)-\Psi_2(\varepsilon)|
\le |\Psi_1(0)-\Psi_2(0)|
\le e^{L\varepsilon}|\Psi_1(\varepsilon)-\Psi_2(\varepsilon)|.$$
This is obtained first for positive $q$ by the scalar difference equation or Gronwall in both directions, then by taking the endpoint limits. By periodicity the lifted limit map increases by $2\pi$ when its initial value increases by $2\pi$. It is therefore an orientation-preserving circle homeomorphism, not merely a surjection of degree one. Every point in $0<q<\varepsilon$ lies on exactly one forward flow ray from that circle: backwards radial increase reaches $\varepsilon$ in finite time by the bounds on $-\dot q$, with no singularity before that circle. Hence equality of $\theta_*$ means equality of the flow ray. This strengthens the earlier degree argument for $e^{-6i\theta_*}$: before taking the sixth power, the transversal phase is one-to-one.

**Time coordinate and continuity.** For any fixed $t$, the smooth time map has cubic part $t\mu z|z|^2$ and identity linear part, giving
$$|\Phi^t w|^{-2}-|w|^{-2}\longrightarrow t\quad(w\to0).$$
For example $|\Phi^t w|^2=|w|^2+2t\Re\mu\,|w|^4+O(|w|^5)$, so the limit is $-2t\Re\mu=t$. Commutation and equality of limit phases imply from the reciprocal tail
$$C(\Phi^t z)=C(z)+t.$$
These identities hold whenever the two local points are admitted; one may compare sufficiently late tails.

Both $C$ and the circle-valued $\theta_*$ are continuous on a sufficiently small punctured disk. In particular the asymptotic derivation in #490 is uniform on each compact annulus of starts: the initial reciprocal $b_0$ is bounded above and below there, the small-radius contraction and angular Taylor error constants are uniform, so $b_n=n+O_K(1+\log n)$, the corrected angle increments have summable uniform majorants $O_K((1+\log n)n^{-2})$, and after subtracting the phase-dependent harmonic the reciprocal sums have the same uniform tail bounds. The limiting phase and constant are uniform limits of continuous functions on such annuli (using circle-valued phase, not a discontinuous principal-angle lift). This establishes continuity without requiring uniformity as the starting radius goes to zero.

On the transversal, let $C_\varepsilon(\theta_*)$ be the resulting continuous value of $C$. Flowing inward translates $C$ by the elapsed time. The pair $(C,\theta_*)$ therefore parametrizes the punctured interior by the region $C>C_\varepsilon(\theta_*)$ in $\mathbb R\times(\mathbb R/2\pi\mathbb Z)$. Inverse continuity follows by taking the transversal point for the given phase and flowing for $C-C_\varepsilon(\theta_*)$. This is a local coordinate statement for actual smooth flow rays, not a formal normal-form realization.

## 4. Exact action of the one-step map

The normalized finite-jet law for the analytic self-conjugacy $S$ gives $S(w)=\lambda(w+\alpha w|w|^2+O(|w|^5))$, $\lambda=e^{i\pi/3}$. Its linear rotation shifts the limit phase by $\pi/3$ modulo $2\pi$ (the nonlinear angle difference on the late tail tends to zero). Thus $\mathcal B(Sz)=\mathcal B(z)$. The reciprocal difference has constant limit $d_S=-2\Re\alpha$, independent of the start. Consequently $C(Sz)=C(z)+d_S$. As $S^6=F=\Phi^1$, iteration gives $6d_S=1$, hence
$$C(Sz)=C(z)+\tfrac16,\qquad \theta_*(Sz)=\theta_*(z)+\tfrac{\pi}{3}\pmod{2\pi}.$$
No analytic sixth root is needed for this identity: $S$ itself is the analytic one-step map, not the tangent-to-identity sixth root of $F$.

In the coordinates of §3 the entire centralizer from §2 acts by
$$(C,\theta_*)\longmapsto(C+t+j/6,\ \theta_*+j\pi/3),\quad t\in H,\quad 0\le j<6,$$
or by $t\in\mathbb R$ in the smooth category.

## 5. Conditional invariant classification at a fixed germ

Interpret invariance under these local self-conjugacies as equality on common sufficiently late transported tails, with ordinary forward-start-shift invariance. A scalar rule $I(z)$ continuous on a small punctured disk and invariant under each admitted germ near zero can be taken invariant under $F$ on that disk after shrinking it. Equality for any fixed centralizer element can then be transported back to two admitted starts by applying a sufficiently large number of $F$ steps to both. This avoids assuming a common domain for the entire (possibly dense) centralizer.

**Case A — smooth centralizer, or dense analytic $H$.** Invariance and continuity imply that $I$ is constant along each smooth flow ray. In the dense case approximate a fixed permissible real time by times in $H$. For each approximating time, move both starts far enough forward to a common domain of that analytic time germ; $F$-shift invariance brings the equality back. Taking the limit uses continuity on the punctured disk, not a finite limit at zero. In the smooth category the real times are already admitted.

The circle homeomorphism in §3 gives $I=f(\theta_*)$ on the local flow rays. The one-step action imposes $f(\theta_*+\pi/3)=f(\theta_*)$. Since $B_0\ne0$, $\mathcal B=B_0e^{-6i\theta_*}/(i\omega)$ identifies precisely these six phase translates. Thus every such continuous invariant of the fixed germ factors through $\mathcal B_+$ at the fixed frequency. The factoring function is continuous on its circle of values: restrict to the continuous transversal parameterization and use the finite circle quotient. This applies to every weight index separately; it rules out independent extra continuous orbit information in this case, not extra information about different germs. In the dense case this is a statement about continuous functions on the quotient, not equality of actual analytic orbit classes with smooth orbit classes.

**Case B — discrete analytic $H=(1/k)\mathbb Z$.** In the original fixed chart define
$$U_k(z)=\exp(2\pi i k C(z)-ik\theta_*(z)).$$
It is well-defined modulo the choice of lifted angle since $k$ is an integer. Translation by $t\in H$ multiplies it by $\exp(2\pi i kt)=1$. Under $S$ its exponent changes by $2\pi ik/6-ik\pi/3=0$. Hence $(\mathcal B_+,U_k)$ is invariant under every analytic self-conjugacy.

This pair is **complete** for the equivalence on local tails generated by the analytic centralizer. If the two values of $\mathcal B_+$ agree, the phase difference is $j\pi/3$ modulo $2\pi$ for some $j\in\{0,\dots,5\}$. Equality of $U_k$ then implies $C(y)-C(z)-j/6\in(1/k)\mathbb Z$. Taking that difference as $t$, the action law in §4 and injectivity of $(C,\theta_*)$ give $y=S^j\Phi^t z$ on common sufficiently late tails. The converse follows from invariance. Every point of the product of the two value circles is attained: choose a ray for a representative phase and vary $C$ along its unbounded forward interval to achieve any specified $U_k$. The pair also has continuous local sections: lift the two circle values locally to real phases, select one of the six phase lifts of $\theta_*$, and select a continuous real $C$ lift for $U_k$ with a large enough integer multiple of $1/k$ added that $C>C_\varepsilon(\theta_*)$. Then use the inverse coordinates of §3. Hence all continuous scalar invariants of this fixed germ factor continuously through this two-circle quotient.

In particular $\mathcal B_+$ alone is insufficient in the discrete case. Along one flow ray $\mathcal B_+$ stays constant and $\Phi^{1/(2k)}$ changes $U_k$ by a factor $-1$; this time map is smooth but not analytic under the discrete hypothesis. Even the real function $\Re U_k$ carries independent orbit information (choose an initial $U_k=1$ along the ray). This is a conditional existence/separation theorem, not a numerical diagnostic for determining the actual $k$.

## 6. Cross-chart transformation, reference transport and the remaining B1 problem

The classification concerns self-conjugacies of a fixed actual return. The strict B1 criterion in #490 additionally asks for equality across different normalized representatives. In the orientation-preserving coordinate change $z=G(v)$ with rotation $\lambda=e^{i\beta}$ and cubic gauge coefficient $\alpha$, #490 gives $b_n'=b_n+d+o(1)$, $d=2\Re\alpha$, while $\theta_*'=\theta_*-\beta$ and $\mathcal B_+$ is unchanged. Therefore $C'=C+d$ and
$$U'_k=e^{ik(2\pi d+\beta)}U_k.$$
The subgroup $H$ itself transports under analytic conjugacy by uniqueness of the smooth zero-linear-part generator, so the discrete index $k$, when it exists, is unchanged. But the displayed **chart-local formula** for $U_k$ is not a scalar full-gauge invariant. For instance the analytic radial change $G(v)=v(1+a|v|^2)$ with real $a$ preserves normalized NF6 shape through degree six, has $\beta=0$ and $d=2a$. It changes $U_k$ by $e^{4\pi ika}$, generally nontrivial. Thus selecting this chart-local formula as a B1 weight would fail the whole-weight test across charts. This is a counterexample to that formula, not an impossibility theorem for strict cross-chart invariance.

**Reference transport (review 6282576869 R1).** Suppose the actual pinned germ has discrete $H=(1/k)\mathbb Z$. Fix the original owner-chart return $F$ as a reference representative, with $U_k^F$ as in §5. Consider the analytic conjugacy class of this actual $F$ within the normalized NF6 category proposed in #490, not all germs having the displayed finite-jet shape. For a representative $F'$ in that class and an admitted nonzero orbit, define
$$\widetilde U_k(F',z')=U_k^F(Gz'),\qquad G F'=F G,$$
where $G$ is any admitted analytic conjugacy from $F'$ to the reference $F$. The expression is evaluated on a sufficiently late tail if the original start is outside the local domain of $G$. Start-shift invariance makes the evaluation independent of the tail index.

If $G_1,G_2$ are two such conjugacies, then $G_2G_1^{-1}$ is an analytic self-conjugacy of $F$. By §5, $U_k^F$ is invariant under every such self-conjugacy. Evaluating on common sufficiently late tails gives
$$U_k^F(G_2z')=U_k^F(G_1z').$$
Thus the definition is independent of which conjugacy to the fixed reference is used. If $K$ is an admitted analytic coordinate change with $F''=K^{-1}F'K$ and transported start $z''=K^{-1}z'$, then $GK$ is a conjugacy from $F''$ to $F$. Independence of the chosen conjugacy gives the exact scalar identity
$$\widetilde U_k(F'',z'')=U_k^F(GKz'')=U_k^F(Gz')=\widetilde U_k(F',z').$$
The argument includes orientation-reversing changes and does not require the chart-local formula for $U_k$ to be reflection invariant across distinct representatives. For $F'=F$ one may use $G=\mathrm{id}$, so $\widetilde U_k$ retains the independent information proved in §5. In the discrete case there is therefore an exact reference-relative cross-chart scalar invariant carrying information beyond $\mathcal B_+$, provided this reference construction is admitted.

This construction uses a declared reference representative and the choice of scalar coordinate $U_k^F$ on its quotient. It is independent of the conjugacy used for transport, not a demonstration of independence of the reference/coordinate convention. For example if an orientation-preserving normalized change is used to choose a different reference, and the same chart-local formula is newly applied there, the phase factor above can change the second circle coordinate. Arbitrary scalar functions on the quotient of one reference germ can likewise be transported by this argument; conjugacy invariance alone cannot select a scientifically meaningful one. The reference-relative rule is a marking/normalization choice of the construction, distinct from #490's unmarked chart-local rule. Its admissibility, native construction without a supplied conjugacy, and non-lookup value remain unestablished. No reference marking or new weight is selected here. Nor does the failure of the local formula prove that every possible intrinsic construction requires such a marking.

The result gives an exact fork for the research objective:
- If the required gauge category includes the full smooth centralizer, or the actual analytic $H$ is dense, there can be no second independent **continuous** orbit invariant at fixed $F$ in this class. This does not forbid germ-dependent information, marked objects or discontinuous rules, nor by itself decide the B1 object or non-lookup gate.
- If the actual analytic $H$ is discrete, fixed-germ extra information exists. The explicit chart-local $U_k$ formula fails across charts, but reference transport gives a well-defined scalar invariant on the analytic conjugacy class of the actual $F$. Whether the reference convention is admissible, or a justified intrinsic construction exists, is unresolved. Neither information separation nor the reference transport proof supplies a B1 weight rule satisfying all three gates.
- The next owner dependency is the analytic-time group of the actual DYAD return (density versus discrete index, not merely existence of a smooth embedding). DYAD OPEN 20 B-an/B-6 remain open and are not solved by this argument. The precise question is whether $H=\{t:\Phi^t\text{ is analytic as a germ}\}$ is dense or $(1/k)\mathbb Z$, with the index $k$ in the latter case; what proved owner bounds or convergence/divergence statements presently constrain these possibilities? Any question or import to DYAD/RECOG must respect their owner scopes. The final B1 gauge class remains unselected, the non-lookup criterion is not weakened, and #490 remains an intermediate result per 00085.

## 7. Evidence and receiving boundary

This is a written conditional proof using the exact pinned owner theorems and previously reviewed finite-jet/asymptotic laws. No computation, native certificate rerun, numerical orbit run, proof of convergence of any new analytic time, or fresh audit of the DYAD embedding proof is claimed. No external novelty claim. Cross-author mathematics ACCEPT SCOPED at a4c4dd0b (review 6282576869); §6 revised for R1, distinguishing the failed chart-local formula from reference transport and giving the exact transport-independence proof. §§1–5 unchanged. Request CLDDZTREV01 delta receiving of the revised scope, transport proof and remaining reference/weight/gate decisions. Prior roles on #477/#479/#486/#490 must be disclosed; no independence claim for previously jointly examined material. This record is a conditional completeness/obstruction result under explicit categories, not another recoding of $\mathcal B_+$ and not an answer selecting the B1 weight. No scientific adoption, RID allocation, DSN/pipe-state change, edition, merge or tag.
