# DZT — strict B1 weight: centralizer and time-shift obstruction

**[SESSION] GPTDZTOWN01, 8 December 2026. Research boundary, not a B1 solution or adoption. Governing dzt-v0.20. No RID, canonical grade, edition, weight selection, pipe disposition or OPEN closure requested.**

## 1. Scope and precise assumptions

PI selected O3 (records/dzt/DZT_B1_OBJECT_DEFINITION.md §§5,9), then retained strict whole-weight gauge invariance (DZT LOG 00054–00055); the revised intermediate SD-007/013 assessment is #483 at 69fbe1bc1146482ce62644384e3b866bbe917f3b, not integrated at preparation base 84593b5a56f2c859d809192d3ecdb0e9f4e48da8. The wider gauge question and the import-intent notice to RECOG remain open. The actual final B1 gauge class is not yet fixed. This analysis derives a restriction if the class includes one particular analytic self-conjugacy; it does not select that class or claim a RECOG answer.

Write $F=\widehat F=h^{-1}F_W h$ for the **exact** local O3 six-step return, not the polynomial jet $J$. Use the chart-coordinate start $z$ (not the primitive start $x_0$). Inputs read at dyad-v6.4.24, DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3:
- DYAD-ALG-CUBIC-PARABOLIC, DYAD-ALG-NF6, DYAD-THM-NF-INV and DYAD-THM-NF-REM: the local return is real-analytic, $F(0)=0$, $DF(0)=I$, with the adopted NF6 jet. The inverse function theorem supplies an analytic local inverse fixing zero.
- DYAD-THM-PRIM-CTR and NF-INV: primitive positive starts in $U$ contract to zero and the exact chart comparison is valid; their O3 orbits converge to zero. For the argument below restrict to a sufficiently small forward-invariant primitive sublevel transported into the chart, wholly inside the common local domains of $F,F^{-1}$. No uniform inverse or remainder radius for every other gauge is assumed.
- DYAD-THM-FORMAL-CENTRALIZER at §6.16 is a formal theorem, and DYAD-THM-SMOOTH-EMBEDDING at §6.17 concerns smooth germs. Neither is used as an analytic embedding or existence theorem in this proof: integer iterates of the actual local map already suffice.

For a coordinate change $G$ use orientation $z=G(v)$ and $F'=G^{-1}FG$. A weight assignment of an **unmarked** return and chart start will be written $W_m(F,z)$, for all declared indices $m\ge1$. Exact transported-start invariance means
$$W_m(F',G^{-1}z)=W_m(F,z)$$
whenever the gauge and the two starts/orbits are admitted. No extra transported metric, coordinate map, phase section or time-origin marking is an argument of $W_m$. For the obstruction, suppose the admissible gauges include $G=F^{-1}$ and the domain admits the corresponding forward-shifted starts. These assumptions are explicit and conditional, not a decision on the full B1 gauge group.

## 2. Exact obstruction

**Proposition (SESSION).** Under the assumptions above, any exact invariant weight satisfies
$$W_m(F,Fz)=W_m(F,z)\quad\text{for every }m.$$
If it is also shift-covariant,
$$W_m(F,Fz)=W_{m+1}(F,z),$$
then the sequence is constant in $m$ on each orbit. Without shift covariance, if each $W_m(F,\cdot)$ has a finite limit $w_m^0(F)$ at the fixed point within the admitted local basin, it is independent of the start there, equal to $w_m^0(F)$.

**Proof.** The exact analytic gauge $G=F^{-1}$ fixes zero, is identity-linear, and satisfies
$$G^{-1}FG=F,\qquad G^{-1}z=Fz.$$
Since it leaves the exact map unchanged it also preserves the NF6 shape through degree six. Thus it is in the extended identity-linear analytic shape-preserving class studied in corrected #477/#479. It need not commute with the linear $C_6$ rotation at all orders; if the ultimate gauge class requires that additional condition, or includes a fixed marked chart, its membership must be checked separately. For any class containing this inverse germ, exact invariance gives the first identity. Combining with shift covariance gives $W_{m+1}(F,z)=W_m(F,z)$, and induction gives constancy. Iterating the first identity instead gives $W_m(F,z)=W_m(F,F^n z)$. Contraction sends $F^n z$ to zero while keeping it in the chosen domain; taking the assumed finite limit gives $W_m(F,z)=w_m^0(F)$. No continuity of the weight away from zero is needed for either implication. $\square$

The conclusions use no sampled orbit, asymptotic replacement of $F$, or fractional-iterate construction.

## 3. What the obstruction excludes

1. Any single-state stationary rule $W_m(F,z)=w_F(F^m z)$ satisfies shift covariance identically, even for an orbit-dependent or discontinuous function $w_F$. The same holds for any fixed finite forward-window rule $W_m=\Phi_F(F^mz,\ldots,F^{m+k}z)$ with no explicit index or anchored initial point. Such rules cannot have a nonconstant sequence along an orbit and satisfy the stated strict gauge criterion. If they also tend to zero on the contracting orbit, their invariant weight must be zero there.
2. In particular the candidate $W_m=q_m=|F^m z|^2$ fails. This obstruction also has an exact witness: invariance would force $q_{m+1}=q_m$, inconsistent with positivity and convergence of $q_m$ to zero. It does not depend on comparing any finite truncated radial recurrence.
3. For an invariant shift-covariant sequence the formal logarithm is just $-w(F,z)\log(1-u)$, with $w(F,z)$ constant along the orbit, where $w(F,z)=W_1(F,z)$. This can contain information in its coefficient but cannot encode evolving nonlinear contraction via the time-indexed weights. If the weight has a common finite limit at zero, even that coefficient is independent of the starting point. The historical non-lookup gate still has to be tested for any such proposal; this is not a categorical rejection of every logarithmic generating function.
4. An explicitly elapsed-time-dependent assignment need not obey shift covariance. If it is invariant and continuous in the above limiting sense for each fixed $m$, it is start-independent, not necessarily constant in $m$. In particular the proposition does **not** preclude a genuinely derived germ-level recurrence or another non-stationary rule based on complete conjugacy invariants. A formula that merely inserts a fixed invariant coefficient into an arbitrary sequence would not automatically satisfy the non-lookup requirement.

## 4. Distinguish an unmarked problem from a marked one

There is a logical difference between demanding an intrinsic function of $(F,z)$ and transporting additional structure. If a separate observable $H$ is supplied and transformed by $H'=H\circ G$, then
$$H'(F'^m G^{-1}z)=H(F^m z)$$
by composition, for all indices on common domains. This is exact covariance of the marked triple $(F,H,z)$; it does not contradict the proposition, because $H'$ need not equal $H$ even when $F'=F$. In particular the primitive comparator in DYAD-THM-NF-INV is defined with the actual chart $h$; transporting it gives a marked primitive observable, not an invariant of the unmarked O3 radius or return germ. The PI has selected O3, not O2. Introducing a transported mark to evade the obstruction would require an explicit scientific object decision and demonstration of the native-data and structural gates, not a change of notation.

As a sign/orientation check against corrected SD-013, the special gauge $G=F^{-1}$ has cubic coefficient $\alpha=-\mu$, hence $d_g=2\Re\alpha=1$ in the normalized chart. Its transformed orbit is exactly $F^{m+1}z$, and the certified reciprocal law gives $q_{m+1}^{-1}-q_m^{-1}\to1$. This agrees with the gauge's constant-shift formula. This check is symbolic; no simulation or separate evidence run is claimed.

## 5. Research decision boundary

The strict B1 objective remains open. The proposition is an intermediate proof that prevents pursuing an impossible stationary local-weight subclass if the admitted gauge class includes the exact return inverse. It is not a universal no-go theorem for arbitrary weight rules, all conjugacies, or germ invariants. It does not weaken the gate or propose a partial-result edition.

Next full-object investigation:
- Determine the intended category and marked data: which conjugacies must be admitted, whether the actual return (and its inverse) belongs, how a marked start and any extra data are transported, and whether B1 seeks a germ-only object or a nontrivial orbit-indexed invariant. Use the existing RECOG question and owner conventions; no answer inferred from the open pipe.
- If the required class contains the return inverse and the B1 object must be unmarked, do not spend further effort attempting stationary local or fixed-window weights. Investigate an intrinsic germ construction or an explicitly non-stationary rule with a mathematically forced functional relation. State the actual invariance and non-lookup tests before proposing it. If an extra mark is scientifically required, establish its status explicitly, not via a hidden chart choice.
- If a genuinely broader obstruction is sought, first define the allowable rule class; without that restriction an impossibility claim is unjustified. Require complete proof and the actual scientific objective, following PI LOG 00054–00055.

Request cross-author scientific review of the exact inverse-gauge/domain hypotheses, the shift-covariance and continuity implications, and the marked/unmarked distinction. This is owner analysis, not an independent review of SD-007/013 or the #477 gauge extension; previous authorship/exposure remains disclosed. No external novelty claim, no native computational certificate, no numerical evidence, no science or edition change.
