# DZT — SD-007/013 and B1 weight-gate owner assessment

**[SESSION] GPTDZTOWN01, 8 December 2026. Governing edition dzt-v0.20. Owner recommendation only; no adopted weight, new RID/grade allocation, RECOG import, OPEN closure, pipe disposition or edition change.**

## 1. Object, inputs and authorship

- PI's O3 choice: records/dzt/DZT_B1_OBJECT_DEFINITION.md §5 and §9 (blob 5713efe09d58c7ef7812a7b201582b44e76fc384, merged #341/#347). The choice fixes the object, not its weight or a gauge-invariant result. DZT v0.20 §2, DZT-OPEN-LOCAL-FORMAL-ZETA, remains open. Adopted DSN blob a7acac26d82e6ae1f7b56e2905169fc1552d4168; preparation base 84593b5a56f2c859d809192d3ecdb0e9f4e48da8.
- Dyadic dyad-v6.4.24 (DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3): DYAD-THM-PRIM-CTR, DYAD-ALG-NF6, DYAD-THM-NF-INV and DYAD-THM-NF-REM, row A, §6.14; RECOG recog-v0.3.27 (DSN blob a9f8fe07577fc827a78d4f8ac7b9c6de454f4846): RECOG-ALG-A1C-RECIPROCAL-DRIFT (i)–(ii) and RECOG-ALG-CHART-LAWS. These are explicit prospective proof inputs, not adopted RECOG imports into DZT. No re-proof of the owner theorems or mixture of remainder rows.
- Public offers: pipes/DZT/20261204-LIT-orbit-zeta-and-integrality.md part (a) (SD-007, part (b) separately assessed in #475); pipes/DZT/20261208-LIT-sd013-residual-gauge-boundary.md (SD-013). Actual proofs read at the offered pins: SD007_DZT_CHART_ORBIT_ZETA.md, rtg-lit 96c7a2699469065de5339b19746be42d79ff2064, blob ecdf52e5aaf7cfe9e5891655dbcd8042f20bcf72, author GPTLITOWN05; SD013_DZT_RESIDUAL_GAUGE_BOUNDARY.md, rtg-lit 4e79f9daebe8c51f132808809b2e83f885076337, blob bc3a53f9dadd36145be51abc7d7f02cdd4281c4f, author GPTLITOWN14. Both share the owner's model family; this assessment is not independent or blind. LIT review verdicts are as filed; no private review seals reopened. No external literature source text or novelty claim.
- DZT reviewer CLDDZTREV01: ACCEPT SCOPED on SD-007 and SD-013, records/dzt/DZT_SD007_SD013_PROOF_REVIEW.md (#474, corrected by #479, blob 19df134c33fcf04f26f7642b571c863dc46e82fa). The additional reviewer-authored extension has separate corrected owner check records/dzt/DZT_NF6_GAUGE_SHAPE_OWNER_CHECK.md (#477, blob 3b2abc135f52f7e64007a279f1b2fd6f7ca653d1); the PI-found degree-four error and correction are preserved in both records. Receiving review 6247855085 of #479 was cross-author, not blind or an independent re-review of our own #477 derivation.
- #481 merged at the preparation base: dated supplement to the open RECOG gauge question (blob b33602934a8ce3825842daec1984f80bf058385e, review 6248267645). Both that question and separate RECOG import-intent item remain open at this base. No RECOG owner answer, clearance of arbitrary gauges or adopted import is inferred.
- Historical comparator actually read: recovered RTG_DYADIC_ARITHMETIC_RESONANCE_TRANSFORM_DSN_v0_17 (1).md, blob ce73302b676dcccfe6e50addf51e0ce7ba95ff1a, in upload/dzt-recovery-20261116/received/originals/downloads/, lines 120–127 (B1-0, A/B/C and B1-1). This is unadopted recovery evidence, not a governing edition. Recovery reading record O-8.1 and O3 object record §7 explain why 47/54 and the raw scalar surrogate cannot be used as the actual orbit law.

## 2. Candidate definition and weight gate

Fix one nonzero start $x_0\in U=\{0<Q_{\rm prim}\le1/625\}$ with the owner row-A hypotheses, exact six-step clock $m$ and the specified chart $z_m=h^{-1}(W(T^{6m}x_0))$. Set $q_m=|z_m|^2$. The weight index is $m\ge1$ (not $m=0$). Proposed fixed-chart definition:
$$W_m^{(B,O3)}=q_m,\qquad
Z_{x_0}(u)=\exp\left(\sum_{m\ge1}\frac{q_m}{m}u^m\right).$$
The variable $u$ is a generating-function variable, not the chart coordinate. No extra scalar prefactor (in particular no historical $\Im c_{21}$ normalization) is silently inherited. The actual orbit, start, clock and chart are part of the definition. The series defines a formal local object; the estimates below give a convergent disk realization, not a periodic-point zeta or NF determinant identification.

Historical B1-0 required (i) gauge/NF-convention stability, (ii) dependence on certified native local data, and (iii) non-lookup-table structure (determinant, valuation, pole/zero, recurrence or functional relation). Proposed gate assessment:

| Criterion | Verdict on this exact candidate |
|---|---|
| (i) | **Partial, not unconditional PASS.** The fixed-chart weight is well-defined, but the full weight and generating function are generally gauge-dependent. Section 4 proves the precise radial boundary equivalence under a normalized, shape-preserving transported-orbit class. A decision to accept that weaker stability criterion for B1 requires explicit PI assent; do not silently redefine the old gate. |
| (ii) | PASS within the pinned O3 scope: exact chart orbit and native contraction/phase/reciprocal drift inputs, not the primitive amplitude or raw averaged iteration. |
| (iii) | PASS within that scope: SD-007 yields a nonzero, analytically controlled log-squared and log-periodic boundary signature of the actual orbit, not a fitted coefficient table. |

Recommendation: select this fixed-chart radial weight and state the robust boundary equivalence separately (Section 4), provided the PI agrees that this is the intended stability standard. If exact weight invariance under the wider residual-gauge class is required, B1-0 remains unsatisfied and the weight choice remains pending. The wider RECOG question is not a blocker to the fixed-chart mathematical implication; it is a boundary on any stronger invariant claim.

## 3. SD-007 — fixed-chart conditional result

Let $c=29/216$, $\tau=2\sqrt3/3$, $\omega=6\tau=4\sqrt3$, and $a=a_{05}=-49/8640-307i\sqrt3/25920$. From the stated owner drift and jet, for this fixed orbit,
$$q_m^{-1}=b+m-cH_m(b)+O(1),\quad b=q_0^{-1},\quad H_m(b)=\sum_{j<m}(b+j)^{-1},$$
$$q_{m+1}^{-1}-q_m^{-1}-1=-c q_m-2\Re(ae^{-6i\Theta_m})q_m+O(q_m^2),\quad
\Theta_{m+1}-\Theta_m=-\tau q_m+O(q_m^2).$$
The phase is a lift with small increments on the tail; the last relation follows by dividing the exact chart jet/remainder by $z_m$ and taking the small argument. Since $q_m=m^{-1}+O((1+\log m)m^{-2})$, the increments of $\Theta_m+\tau\log m$ are summable with tail $O((1+\log m)/m)$. Hence $\Theta_m=\theta_*-\tau\log m+O((1+\log m)/m)$. In the reciprocal increment this gives a summable error relative to $-c/m-2\Re(ae^{-6i\theta_*}m^{-1+i\omega})$. Comparing sums of $x^{-1}$ and $x^{-1+i\omega}$ to their integrals on unit intervals (derivatives integrable at infinity) yields
$$q_m^{-1}=m-c\log m+C-2\Re(Bm^{i\omega})+O((1+\log m)/m),\qquad
B=\frac{ae^{-6i\theta_*}}{i\omega}\ne0.$$
In particular the centred reciprocal has limsup $C+2|B|$ and liminf $C-2|B|$: round the exponentially growing real indices realizing each phase to integers; the log-phase error tends to zero. This is a fixed-start result; no uniformity across starts approaching $P_1$.

Taking reciprocals,
$$q_m=\frac1m+\frac{c\log m-C+Bm^{i\omega}+\bar Bm^{-i\omega}}{m^2}
+O((1+\log m)^2m^{-3}).$$
The logarithm of $Z$ is holomorphic on $|u|<1$, has radius exactly one by its coefficients, and converges absolutely at $u=1$. The exponential is zero-free in the disk and has a positive finite radial limit at 1. In the following $s>0$ is real, $u=e^{-s}$, $L(s)=\log Z(e^{-s})$ is the specified series, and $\ell=\log(1/s)$.

The twice-differentiated remainder is absolutely summable at zero. The elementary Abelian sums needed for the leading terms are
$$\begin{aligned}
\sum_{m\ge1}e^{-sm}/m&=\ell+o(1),\\
\sum_{m\ge1}e^{-sm}\log(m)/m&=\tfrac12\ell^2+\kappa\ell+C_{\log}+o(1),\\
\sum_{m\ge1}e^{-sm}m^{-1+i\omega}&=G_\omega s^{-i\omega}+C_\omega'+o(1),\\
\kappa&=\int_0^\infty(e^{-v}-{\bf1}_{v<1})\,dv/v,\qquad
G_\omega=\Gamma(1+i\omega)/(i\omega)\ne0.
\end{aligned}$$
For the latter two sums, comparison with integrals on $[1,\infty)$ has a finite limiting difference because the derivatives are bounded by an integrable multiple of $(1+\log x)/x^2$, uniformly in $s>0$. Substituting $v=sx$ in the logarithmic integral and splitting at 1 gives the displayed log terms; integration by parts in the harmonic integral gives its $G_\omega$ term and a finite constant. Nonvanishing follows, for example, by the finite beta-integral approximation used in SD-007: the modulus of $\int_0^n v^{i\omega}(1-v/n)^n\,dv$ tends to $\prod_{j\ge1}(1+\omega^2/j^2)^{-1/2}>0$, and dominated convergence gives $\Gamma(1+i\omega)$. This uses the Euler integral only.

Thus for some real orbit-dependent $D$,
$$L''(s)=s^{-1}+\frac{29}{432}\ell^2+(c\kappa-C)\ell+D+2\Re(BG_\omega s^{-i\omega})+o(1).$$
The real log-squared coefficient and oscillatory complex coefficient are nonzero. The oscillation's amplitude $2|a||\Gamma(1+i\omega)|/\omega^2$ is start-independent in this fixed chart; its phase and $C,D$ are not. The log-period $2\pi/\omega$ matches the ratio $\exp(\pi/(3\tau))$ of RECOG-ALG-LATTICE-CLOCK algebraically; no event or threshold result is imported.

For completeness integration gives
$$L(s)=L(0)+s\log s+A_1s+\frac{29}{864}s^2\ell^2+\beta s^2\ell+\gamma s^2+2\Re(Hs^{2-i\omega})+o(s^2),$$
where $\alpha_0=c/4$, $\beta=(c\kappa-C+6\alpha_0)/2$, $\gamma=(D-2\alpha_0+3\beta)/2$, $H=BG_\omega/((1-i\omega)(2-i\omega))$, and $A_1=-1-\sum_{m\ge1}(q_m-1/m)$. These coefficients follow by twice differentiating the displayed basis functions and using the first derivative series; the remaining second derivative is $o(1)$ and integrates to $o(s^2)$ after removing constant/linear terms. All statements concern $s\downarrow0$, not continuation across the unit circle, a global transfer operator, Ruelle zeta, RH, prime distribution, physical events or B2.

Proposed SD-007 disposition: **ACCEPT SCOPED** of the conditional orbit tail and radial boundary implications for this candidate weight. This does not choose the weight by itself.

## 4. SD-013 — gauge-stable boundary information, not an invariant full weight

Use the orientation $z=G(v)$ and $F'=G^{-1}FG$. SD-013 proves the jet law for normalized real-analytic $C_6$-equivariant gauges with $DG(0)=I$. The separately corrected #477/#479 extension allows any identity-linear real-analytic $G$ preserving the NF6 shape of both jets through degree six; then $G(v)=v+\alpha v^2\bar v+O(|v|^5)$. The finite-jet argument is also formal with the same constraints. Use corrected records, not the original erroneous fourth-degree elimination. With $A=a_{32}$, $B_0=a_{05}$,
$$\mu'=\mu,\quad A'=A+\mu\bar\alpha-\alpha\bar\mu,\quad B'_0=B_0.$$
The shift is imaginary, so the normalized isotropic coefficient $245/216$ and reciprocal coefficient $-29/216$ are unchanged. No general real-linear or unnormalized gauge is covered; complex scaling multiplies the unnormalized isotropic coefficient by $|\lambda|^4$. Finite lattice phase is not invariant.

For the same transported orbit and clock, on the analytic inverse-chart tail put $r_m=|G^{-1}(z_m)|^2$ and $d_g=2\Re\alpha$. Then $q_m=r_m+d_g r_m^2+O(r_m^3)$, $r_m^{-1}=q_m^{-1}+d_g+O(q_m)$, and
$$r_m-q_m=-d_g/m^2+O((1+\log m)m^{-3}).$$
The limiting lifted phase is unchanged modulo $2\pi$, because the angle difference tends to zero. For $L_G(s)=\sum r_me^{-sm}/m$ (arbitrary finite initial real weights if the inverse exists only on the tail) the difference is
$$L_G-L=-d_g\operatorname{Li}_3(e^{-s})+R_G(s),\qquad R_G\in C^2([0,\infty)).$$
After the Li3 subtraction, the series coefficients are $O((1+\log m)m^{-4})$, so multiplication by $m^2$ still leaves an absolutely summable sequence. This proves the claimed regularity up to zero. Its second derivative changes the single-log coefficient by $-d_g$ and a finite constant by $R_G''(0)$; it leaves the log-squared coefficient and the oscillatory complex coefficient/frequency fixed. The same-orbit condition matters: different starts can change phase.

Proposed interpretation of the gate: the *boundary equivalence class* of $L$, under differences in $\mathbb R\operatorname{Li}_3(e^{-s})+C^2([0,\infty))$, is stable in the declared normalized transported-orbit class. In particular $29/432$ and the nonzero complex-power boundary term are well-defined signature data in this class. This is weaker than equality of full functions or full weights; there is no assertion that every equivalent function is realized by a gauge. Exact weight invariance fails already when $\Re\alpha\ne0$. Pure phase gauges have $d_g=0$, but still need not give identical weights. No transfer of row-A numerical bounds to the new chart.

Proposed SD-013 disposition: **ACCEPT SCOPED** under the stated analytic/transported-orbit and SD-007 assumptions; the additional finite-jet extension is attributed to the corrected reviewer/owner records, not to the original LIT offer. The RECOG owner decides whether and how to register this or a wider gauge claim. Neither this record nor the merged #481 question supplement is that decision.

## 5. Re-examination of recovered B1 candidates

**W(A): reject the specific recovered trace and inverse-determinant weights.** For the fixed-point linearization of $F=T^6$, $DF^m(P_1)=I$ for all $m$ (DYAD-ALG-CUBIC-PARABOLIC, fixed point/chain rule); hence $\det(I-DF^m)=0$ and its reciprocal is undefined, while $\operatorname{tr}DF^m=2$ is constant. The latter gives only the trivial $-2\log(1-u)$ exponent. It does not expose nonlinear contraction/phase structure. No claim about all conceivable tangent-map weights.

**W(B): reject pure dilogarithm, not the radial candidate.** For $W_m=q_m$, the hypothetical log $k\operatorname{Li}_2(e^{-s})$ has second derivative $k/(e^s-1)=k/s+O(1)$. Matching the leading term forces $k=1$; even after adding any function whose second derivative extends continuously to zero it cannot match the nonzero $\ell^2$ term. Thus a pure dilogarithm or a dilogarithm modulo $C^2$ is false in the fixed O3 chart, for the corrected reason $c=29/216>0$. The proposed radial weight passes the nontriviality test precisely because the old pure form fails. Do not equate $q_m$ with $Q_{\rm prim}$ or infer the old $\Im c_{21}$ prefactor.

**B1-1: replace the old first correction; do not promote the recovered all-order tower.** In the disk, define $\operatorname{Li}_a(u)$ by its convergent series, including complex orders. Section 3 gives the exact decomposition
$$\log Z(u)=\operatorname{Li}_2(u)-c\,\partial_a\operatorname{Li}_a(u)|_{a=3}
-C\operatorname{Li}_3(u)+B\operatorname{Li}_{3-i\omega}(u)+\bar B\operatorname{Li}_{3+i\omega}(u)+E(u),$$
where the coefficients of $E$ are $O((1+\log m)^2/m^4)$; $E(e^{-s})$ is $C^2$ up to zero. This uses order differentiation term by term inside the disk, not a complex continuation assertion. The sign of the first derivative coefficient is $-29/216$; the old coefficient $+7/54$ on the unscaled order derivative came from the wrong object. A further limited algebraic consequence: if $a_m=c\log m-C+2\Re(Bm^{i\omega})$, then $q_m^{-1}=m-a_m+O((1+\log m)/m)$ gives
$$q_m=\frac1m+\frac{a_m}{m^2}+\frac{c^2(\log m)^2}{m^3}+O((1+\log m)m^{-3}).$$
Indeed expand the reciprocal through $a_m^2/m^3$ and bound its cross and bounded terms by $O((1+\log m)m^{-3})$; the inverse of the error has that same order. This isolates only the next highest-log coefficient, not all terms at order $m^{-3}$. The formal surrogate $1/(m-c\log m)$ has a geometric leading-log expansion, but matching this surrogate to the exact orbit to every order is not established by the available tail. Historical all-order resummation and universal germ-invariant interpretation are **not adopted**; any renewed all-order claim requires higher-order asymptotic control. The explicit harmonic and orbit constant are essential at the first corrected order.

**W(C): defer, not a certified universal FAIL.** The recovered weight is only described as a certified NF-tower recurrence weight, without a separate fully specified sequence satisfying the gate. The earlier claimed only-invariant list $\{c_{21},A_{\rm raw}\}$ has no basis in O3. In the normalized identity-linear shape-preserving class, $a_{05}$ is also fixed at fifth order, while $\Im a_{32}$ moves; finite lattice phase and broader gauge classes are distinct. The proposed radial candidate already uses this sixth harmonic in its boundary law, so that fact alone does not exhibit an independent NF-tower weight. A new W(C) proposal would need its own exact definition, native inputs, declared transformation law and distinct structural diagnostic; no exhaustion of formal invariants or all-gauge no-go theorem follows. Do not revive the recovered strict-kernel/raw coefficient transfers.

## 6. Owner proposal and open decisions

- Accept SD-007 (part (a) of the 4 Dec combined offer) and SD-013 as scoped conditional mathematical statements after receiving review of this record. Part (b) SD-008 has its separate reviewed owner proposal #475; neither part is adopted by this record. A subsequent receiver disposition may refer to both reviewed records without conflating queue closure and adoption. No live pipe edit now.
- Recommend the fixed O3 weight $W_m=q_m$ and explicit stability criterion of Section 4 in place of exact full-weight invariance **only upon PI assent**. B1 stays open pending that decision and the reviewed edition process; keep the wider RECOG question open. If PI requires wider gauge invariance, record the remaining gap rather than claim closure.
- Candidate identifiers for PI consideration, not allocated: DZT-DEF-B1-CHART-ORBIT-ZETA (definition), DZT-THM-B1-ORBIT-BOUNDARY ([THM] conditional on the pinned DYAD/RECOG O3 inputs, including the orbit tail), DZT-THM-B1-RADIAL-GAUGE ([THM] conditional on that tail and the declared normalized analytic transported-orbit gauge class). The finite-jet coefficient law may be stated separately as a scoped [ALG] component with its corrected provenance; no separate RID allocated here. Keep grade and premise structure explicit. A future reviewed B1 edition would need RECOG import rows by exact RID/version and follow-up notice of actual use; no transfer of RECOG ownership.
- Proposed dispositions of recovered A/B/B1-1/C are as in Section 5, not a promotion of the recovered v0.17 freeze. No B2/global interpretation, maturity change or adoption of other arithmetic offers. PI decides edition scope separately from the already reviewed SD-008/009/010 proposals and the pending SD-011/012 owner assessment.

Evidence boundary: this owner record reads the exact offered proofs and public records, supplies a concise derivation and gate assessment; no new model-orbit computation or native repository suite is claimed. Reviewer evidence in #474/#479 is attributed to its actual author; the corrected #479 equations were previously received under review 6247855085. No old certificate rerun in this turn. Request change-focused review of the proposed gate interpretation, B1-1 limited expansion and dispositions, and proof/scope transcription. CLDDZTREV01 must disclose prior SD-007/013 proof-review role and authorship of the gauge extension; a readback of that extension is not independent self-review. Any further proof novelty or stronger claim requires its own eligible review. PI alone decides integration and adoption.
