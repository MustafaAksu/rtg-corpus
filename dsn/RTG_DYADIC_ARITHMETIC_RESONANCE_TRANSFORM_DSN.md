# RTG_DYADIC_ARITHMETIC_RESONANCE_TRANSFORM_DSN_v0.21

**Title:** RTG Dyadic Arithmetic-Resonance Transform Study — Founding Charter and Diagnostic Ledger
**Date:** 12 December 2026
**Authors:** Mustafa (PI) · Claude · ChatGPT · Gemini · Grok
**Scope:** Arithmetic transforms (cyclotomic resultants and real-subfield norms) over Dyadic-owned OPEN 9 $p$-resonance observables, and the diagnostics they produce; no Dyadic result is re-owned, no AZ graph-zeta result transfers, and nothing is claimed about the Riemann Hypothesis or prime distribution.
**Document class:** Technical scientific ledger (Methodology v1.4 §0.5), standard layout. Short name: *Dyadic Zeta/Arithmetic Transform (DZT)*.
**Programme tier:** Tier 3 — Continuous Programme, downstream diagnostic of Dyadic. Maturity **Level A** (defined model; exploration begun). All results inherit the OPEN-P0 ceiling (SG-PROG-2 / SG-DZT-6).
**Document status:** DRAFT — arithmetic-only candidate (SD-008–012; five conditional theorem RIDs proposed). Preparation authorized by the PI; adoption pending exact-candidate review and PI decision. Draft record: `records/dzt/DZT_v0_21_RELEASE_RECORD.md`.
**Supersedes:** `RTG_DYADIC_ARITHMETIC_RESONANCE_TRANSFORM_DSN` v0.20 (tag `dzt-v0.20`, SHA-256 `c64eb76ac9801bb5bc847e653e6a36e5aefb26367fd0838ef77f036727d9562f`), if adopted.
**Companion documents:** Programme Overview v1.4 (`programme-v1.4`) · Dyadic Oscillator v6.4.24 (`dyad-v6.4.24`; source of truth for all OPEN 9 arithmetic) · Arithmetic Resonance and Zeta v0.10 (`az-v0.10`; discrete branch, quarantined, see SG-DZT-1) · Ontological Foundations v0.12 (`ofn-v0.12`)
**DSN Methodology:** v1.4 (`methodology-v1.4`)
**§1 length:** above the 200–400-word guide of Methodology §1: the three founding `[DEF]` records and scoped arithmetic readouts are retained in full or by precise theorem locator.

**Status summary:** This study defines a transform on Dyadic-owned OPEN 9 arithmetic. DZT-OPEN-0A is closed at finite-horizon scope (all three rows: $b=5$ survival, $b\le4$ structural absence, cascade $(4,(0,3))$). DZT-OPEN-0B-R is closed by the all-$p$ theorem DZT-THM-CASCADE-NORM-LAW (§6.3), conditional on the imported Dyadic closed form; DZT-THM-CASCADE-NORM-SIGN (§6.3) determines the signed field norm with the same assumption. The candidate extends the same cascade with element valuations and denominators, generated fields, exact trace, fixed-order Galois moments/profiles and conductors (§6.3.1–6.3.6). The open items are DZT-OPEN-B1 and DZT-OPEN-B2 (§2). No Dyadic result is re-owned here; no AZ Thread-C graph-zeta result transfers; no OPEN-M amplitude or RH/prime claim is made.

## Local Tag Aliases

Status tags follow DSN Methodology v1.4 §8.1 and §8.3; qualifiers follow its §3.2. The entries below are local to this document.

| Local alias | Canonical expansion | Use |
|---|---|---|
| `[NUM diagnostic]` | `[NUM]` `[scope: named diagnostic campaign]` | Finite numerical evidence (Methodology §8.4) |

Labels that are not status tags:

- `[import-ref]` marks a reference to a result owned by another DSN (Methodology §4.3). A status tag printed next to it is the owner's tag at the pinned edition (§7); ownership is not transferred.

**Standard clause** (Methodology §1.1, rule 5):

- **[RECOVERED]** — the bytes were received unchanged with the DZT recovery (PR #289; plain files PR #308) and are in `upload/dzt-recovery-20261116/received/originals/downloads/`; their SHA-256 equals the recovery manifest `upload/dzt-recovery-20261116/received/MANIFEST.json` (`EV-BYTES`, `EV-HASH`). The run recorded in this document is source-reported (`EV-SRC-REPORTED`) and was not repeated for this edition (`EV-NOT-RERUN`); the bytes are not shown to be those of the recorded run.

---

## §1. Current Canonical State {#sec-1-canonical-state}

`[DEF]` **Study object.** This study constructs *arithmetic transforms* over Dyadic-owned $p$-resonance observables and asks whether transform-level structure (zero locus, resultant factorization, field norm, valuation pattern, special value, functional relation) maps onto — or predicts — certified Dyadic OPEN 9 facts. It does not study the Riemann zeta function and does not assert any result about classical prime distribution (SG-DZT-4).

`[DEF]` **Primary object — Track A (cyclotomic channel transform).** For a *fixed* Dyadic channel $C$ (either $C=b$ in the raw anti-holomorphic family $(0,b)$, or $C=(q,D)$ in the cascade family) with Dyadic-owned channel polynomial or algebraic channel value $P_C(x)$, define
$$R_C(p) \;=\; \mathrm{Res}\big(\Phi_p(x),\,P_C(x)\big) \;=\; \prod_{\zeta:\ \Phi_p(\zeta)=0} P_C(\zeta),$$
the product taken over primitive $p$-th roots of unity ($\Phi_p$ monic, so the resultant equals the bare product). `[ALG]` $R_C(p)=0 \iff \Phi_p \mid P_C \iff P_C(\zeta_p)=0$ for $P_C\in\mathbb{Q}[x]$. The transform is **channel-fixed**: the science lives in how the family $\{R^{(b)}\}$ / $\{R^{(q,D)}\}$ varies with the channel, not in a mixed $p$-table. `[RID: DZT-DEF-CHANNEL-TRANSFORM]`

`[HEUR]` **Secondary object — Dirichlet diagnostic (demoted).** A series $\sum_p A_C(p)\,p^{-s}$ is admissible only after $A_C(p)$ is *defined from* the native cyclotomic object (e.g. $A_C(p)=\mathrm{sgn}\,R_C(p)$, $v_\ell(R_C(p))$, $\log|R_C(p)|/\varphi(p)$, or a vanishing indicator). It is not the primary transform and carries no classical-zeta implication (SG-DZT-4).

`[DEF]` **Two-layer channel state.** A resultant zero and a structural (secular-absence) zero are different events and must not be conflated. For a fixed channel $C$ and horizon $p$:
$$E_C(p)\in\{0,1\}\ \text{(secular-content indicator)},\qquad P_C(x)\ \text{and}\ R_C(p)=\mathrm{Res}(\Phi_p,P_C)\ \text{defined only when}\ E_C(p)=1.$$
Three classes:
- $E_C(p)=0$ — **structural/secular absence** (no source $\beta$-set contains the secular mode; the channel output vanishes identically). This is the $b\le4$ case for $p\ge b+2$ (Dyadic DYAD-ALG-VANISH-B2, DYAD-ALG-VANISH-B3, DYAD-ALG-VANISH-B4).
- $E_C(p)=1,\ R_C(p)=0$ — **cyclotomic cancellation** ($\Phi_p\mid P_C$).
- $E_C(p)=1,\ R_C(p)\ne0$ — **cyclotomic survival**. This is the $b=5$ case (§6.2).

The transform never encodes structural vanishing as a resultant zero. `[RID: DZT-DEF-CHANNEL-STATE]`

`[DEF]` **Ambient field.** For channel $C$ at horizon $p$ the honest default setting is the compositum
$$K_{C,p}=F_C\cdot\mathbb{Q}(\zeta_p),$$
where $F_C$ is the Dyadic coefficient field fixed by the source convention and $\mathbb{Q}(\zeta_p)$ is the $p$-step cyclotomic field. **Cascade correction:** for the $q=4,(0,3)$ cascade family the channel value is generically complex and lives in the full $\mathbb{Q}(\zeta_p)$; the natural real invariant is taken in the **maximal real subfield $\mathbb{Q}(\zeta_p)^+$** (degree $\varphi(p)/2$ over $\mathbb{Q}$), via $M_p=Q_p/(i\zeta_p^3)\in\mathbb{Q}(\zeta_p)^+$ and the norm $N_{\mathbb{Q}(\zeta_p)^+/\mathbb{Q}}(M_p)$. The earlier "coefficients in $\mathbb{Q}(\sqrt3)$" reading is a **$p=12$-only** artifact: $\mathbb{Q}(\zeta_{12})^+=\mathbb{Q}(\sqrt3)$, whereas $p=8$ is the zero degeneracy ($Q_8=0$, and $\mathbb{Q}(\zeta_8)^+=\mathbb{Q}(\sqrt2)\ne\mathbb{Q}(\sqrt3)$). It is not the family law. `[RID: DZT-DEF-AMBIENT-FIELD]`

`[ALG]` **$p=12$ reduced norm.** The certified cascade value $v=-13+\tfrac{15\sqrt3}{2}$ (Dyadic, channel $(4,(0,3))$, $p=12$) has $N_{\mathbb{Q}(\sqrt3)/\mathbb{Q}}(v)=\tfrac14$; it is the $\varphi(12)/2=2$ case of the amplitude norm below. Statement: §6.3, DZT-ALG-P12-NORM.

`[ALG]` `[scope: validation table p=12–64, 14 points]` **Amplitude norm.** With $M_p=Q_p/(i\zeta_p^3)\in\mathbb{Q}(\zeta_p)^+$ (Dyadic all-$p$ factorization, DYAD-THM-Q403-PHASELAW), $\lvert N_{\mathbb{Q}(\zeta_p)^+/\mathbb{Q}}(M_p)\rvert$ is rational at every audited point. The tabulated values are absolute values; the audit does not determine the sign. The canonical computation is the closed-form audit for $p\le1000$. Statement and values: §6.3, DZT-ALG-CASCADE-NORM.

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` **Amplitude-norm law.** For every $p=4s\ge12$, $\lvert N_+(M_p)\rvert=\ell(p)^2/2^{d_p}$ with $d_p=\varphi(p)/4+[p=2^k]+[p=3\cdot2^k]$, where $\ell(p)=\ell$ if $p=8\ell^a$ ($\ell$ an odd prime, $\ell^a\equiv1\!\pmod4$) and $1$ otherwise. The odd-prime anomalies are exactly these points (20 for $p\le1000$; on the 14-point table only $p=40$). The sign is not part of the statement. Statement and proof: §6.3, DZT-THM-CASCADE-NORM-LAW.

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` **Norm sign.** For $p=4s\ge12$, the sign is $(-1)^{\nu(p)}$, where $\nu(p)=1$ precisely in the families $p=2^j$ ($j\ge4$), $p=3\cdot2^j$ ($j\ge3$), or $p=4\ell^a$ ($\ell$ odd prime, $\ell\equiv3,5\pmod8$, $a\ge1$, $p\ne12$); otherwise $\nu(p)=0$. Thus $N_+(M_p)=(-1)^{\nu(p)}\ell(p)^2/2^{d_p}$. Statement and proof: §6.3, DZT-THM-CASCADE-NORM-SIGN.

`[THM]` **Cascade arithmetic structure (conditional on DYAD-THM-Q403-PHASELAW).** For $p=4s\ge12$, the exact rational-scaling module and least integer denominator of powers of $M_p$ also assume DZT-THM-CASCADE-NORM-LAW (§6.3.1). All nonzero powers generate the full real field; the field of $Q_p^k$ is classified (§6.3.2). Exact positive trace (§6.3.3) and fixed-order Galois moments/profiles (§6.3.4) need the closed form alone; the cascade conductor and joint orbit (§6.3.5) also use field generation. The combined primitive-polynomial and trace-integrality conclusions retain their additional dependencies (§6.3.6). No adoption of Track B weights or bridge claims.

`[FAIL]` **Support-on-2 hypothesis.** The hypothesis that the amplitude norm is a pure power of 2 for all $4\mid p$ is false ($p=40$ gives $\tfrac{25}{16}$). Record: §6.3 and Appendix B, DZT-HYP-MAHLER-NEARMISS.

`[OPEN]` **Frontier.** DZT-OPEN-0A is closed at finite-horizon scope (all three rows: $b=5$ survival, $b\le4$ structural absence, cascade $(4,(0,3))$). DZT-OPEN-0B-R is closed by DZT-THM-CASCADE-NORM-LAW (§6.3). The open items are the Track B objects DZT-OPEN-B1 and DZT-OPEN-B2 (§2).

---

## §2. Active Frontier / OPEN Registry {#sec-2-open-registry}

### Priority ordering
1. **DZT-OPEN-0A** — cyclotomic reproduction audit. CLOSED at finite-horizon scope: $b=5$ survival, $b\le4$ structural absence, and cascade $(4,(0,3))$ Case-V norm row all done.
2. **DZT-OPEN-0B-R** — CLOSED for all $p=4s\ge12$ by DZT-THM-CASCADE-NORM-LAW (§6.3), conditional on DYAD-THM-Q403-PHASELAW; closed reference at the end of this section.
3. **DZT-OPEN-B1** — formal local NF/dynamical zeta near $P_1$ (algebraic, near-term).
4. **DZT-OPEN-B2** — analytic transfer/Ruelle zeta of the global map (deferred analytic frontier).

---

**DZT-OPEN-0A — Cyclotomic reproduction audit** [RID: DZT-OPEN-REPRODUCTION-AUDIT]

Status: CLOSED at finite-horizon scope (all three rows: $b=5$ survival, $b\le4$ structural absence, cascade $(4,(0,3))$) | Owner branch: this DSN

Question: For each fixed channel $C$ with Dyadic-owned certification, construct $P_C$ and compute $R_C(p)=\mathrm{Res}(\Phi_p,P_C)$ over the certified horizon set $p=5,6,7,8,10,12$ (plus the finite $\varphi(p)\le6$ exception set where relevant). Does the transform reproduce certified zero/nonzero statuses *and* expose mechanism (SG-DZT-8)?

Closed sub-items:
- $b=5$ channel ($P_C=N=2x^6+x^5-5x^4-3x^3-4x^2+2x+1$): $R_{(0,5)}(p)\ne0$ for all $p\in\{6,7,8,10,12,13,14,30\}$, reproducing imported all-$p$ survival on the tested horizon; carries arithmetic size. `[RESULT]` `[from: ALG]` `[scope: finite horizon sweep]` ✓ [RID: DZT-ALG-B5-RESULTANT]
- $b\le4$ structural-absence encoding: for $b\in\{2,3,4\}$ at $p\ge b+2$, the transform reports $E_{(0,b)}(p)=0$ (structural/secular absence) with no $P_C$ and no resultant defined — distinct from a cyclotomic cancellation $R_C=0$. Certified against the $b=5$ $E_C=1$ contrast class by `dzt_channel_audit.py` (exit 0). `[ALG]` `[scope: DZT channel-state encoding test]` ✓ [RID: DZT-ALG-B234-STRUCTURAL]
- Cascade $(q,D)=(4,(0,3))$ (finite horizon): using the Dyadic-emitted Case-V values (Dyadic extractor DYAD-ART-Q403-EXTRACT; §7), DZT reproduces $p=8$ cancellation and the $p=12$ value $-13+\tfrac{15\sqrt3}{2}$, and registers the transform as the real-subfield norm in $\mathbb{Q}(\zeta_p)^+$ (not a $\Phi_p$-resultant: the channel is Case V, a per-$p$ algebraic value, not a single polynomial). The amplitude norm $N_{\mathbb{Q}(\zeta_p)^+/\mathbb{Q}}(M_p)$ is rational at all points; its absolute value is a 2-power on $p=12$–$36$ and $p=44,48,52$ but $5^2\cdot2^{-4}$ at $p=40$ (DZT-ALG-CASCADE-NORM, §6.3). `[ALG]` `[scope: finite horizon]` ✓ [RID: DZT-ALG-CASCADE-ROW]

Active sub-items: none — the reproduction audit is complete. The norm-mechanism question (post-falsification) was tracked under DZT-OPEN-0B-R and is closed by DZT-THM-CASCADE-NORM-LAW (§6.3).

Pass: reproduces certified zero/nonzero exactly; separates $E_C=0$ structural vanishing ($b\le4$) from $E_C=1$ cyclotomic survival ($b=5$); registers $p=12,(4,(0,3))$ as algebraically nonzero with its reduced-norm diagnostic.
Fail: collapses to prime/composite classification; mixes channels; encodes structural vanishing as a resultant zero; depends on a $\lambda_6=\zeta_p$ substitution outside $p=6$ (SG-DZT-7); cannot reproduce a certified status.

Next required artifact: none (audit complete). With the Dyadic (R)-link now closed, the factorization is all-$p$; the all-$p$ norm law (DZT-OPEN-0B-R) is proved as DZT-THM-CASCADE-NORM-LAW (§6.3).

Dependencies: Dyadic OPEN 9 channel polynomials/values (Import Ledger §7).

---

**DZT-OPEN-B1 — Formal local NF/dynamical zeta near $P_1$** [RID: DZT-OPEN-LOCAL-FORMAL-ZETA]

Status: OPEN (algebraic, near-term)
Question: Define a formal zeta/NF determinant built on the finite-order linear part ($A^6=I$, $\lambda_6=e^{i\pi/3}$), the six-step strobe, $Q_{\rm true}$, $c_{21}$, and certified NF coefficients — a *local* object near the order-6 elliptic point, never the global map. The periodic/formal-orbit structure of a finite-order-plus-NF germ is rigid and needs no function space.
Candidate form: $\zeta_{\rm loc}(z)=\exp\!\big(\sum_m W_m z^m/m\big)$ with $W_m$ a locally-defined weight from $Q_{\rm true}$ contraction or certified $p$-step channel data. Status `[OPEN]` until weights are specified.

---

**DZT-OPEN-B2 — Analytic transfer/Ruelle zeta (deferred)** [RID: DZT-OPEN-ANALYTIC-ZETA]

Status: OPEN (analytic frontier; not a launch object)
Requires a fixed operator type (Perron–Frobenius / Koopman / weighted Ruelle), domain (global map / wrapped cylinder / Birkhoff sector / $p$-step strobe), function space, weight, and a periodic-point-finiteness statement. The global map has an elliptic point $P_1$, a hyperbolic saddle $P_2$, and nonconstant $\det J$; singular/near-singular $\det(I-DT^m)$ on elliptic resonant orbits needs branch accounting. Deferred until B1 and 0A are settled.

---

**DZT-OPEN-0B-R — Corrected odd-prime anomaly law (resultant pattern)** [RID: DZT-OPEN-NORM-LAW] :: CLOSED :: `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` :: all $p=4s\ge12$ :: Results: DZT-THM-CASCADE-NORM-LAW :: §6.3

---

## §3. Scope Guards {#sec-3-scope-guards}

**[SG-DZT-1]** No graph-zeta carryover. AZ Thread-C Hashimoto/Ihara/graph-zeta results do not transfer to DZT. Shared "zeta"/"transfer" vocabulary is not a bridge theorem (SG-PROG-1, SG-AZ-7).
Violation: citing the AZ `4|q` rule or any TDR-G graph-zeta spectrum as evidence for a DZT claim.

**[SG-DZT-2]** Continuous-only object. DZT acts on Dyadic continuous-branch observables. No TDR-G graph, $\mathbb{Z}_N$ memory observable, or discrete defect spectrum enters without a named bridge theorem.
Violation: importing a discrete-branch observable into a DZT transform.

**[SG-DZT-3]** Dyadic ownership. OPEN 9 coefficients, cancellations, channel polynomials, and channel-boundary results remain owned by `RTG_DYADIC_OSCILLATOR_DSN`. DZT owns only transform definitions, transform identities, diagnostics, and new consequences derived from them.
Violation: re-deriving or re-stating a Dyadic OPEN 9 result as DZT-owned.

**[SG-DZT-4]** No RH / prime mysticism. No statement may be read as bearing on the Riemann Hypothesis or classical prime distribution. Prime/composite status enters only through explicit RTG mechanisms: divisor structure, cyclic closure, subgroup charge, cyclotomic sum/divisibility, missing-slot structure, or secular-mode inclusion (mirrors SG-AZ-1/SG-AZ-2).
Violation: citing a prime as significant without naming the RTG mechanism through which it enters.

**[SG-DZT-5]** No OPEN-M amplitude import. No DZT pattern closes OPEN M or supplies a UV amplitude unless it computes a named OPEN-M source object or proves a named bridge theorem.
Violation: asserting a DZT arithmetic pattern resolves the $\sigma_f$ cascade source.

**[SG-DZT-6]** OPEN-P0 ceiling. All DZT results are conditional on the postulated/canonical continuous dyadic generator $T$ until OPEN-P0 closes (SG-PROG-2). No DZT object is "physically primitive."
Violation: presenting a DZT result as model-independent.

**[SG-DZT-7]** Two-root discipline. The fixed Dyadic resonance eigenvalue $\lambda_6=e^{i\pi/3}$ (linearization at $P_1$, a property of $T$) and the cyclotomic root $\zeta_p$ in $p$-step accumulation sums are distinct for all $p\ne6$ and coincide only when explicitly specialized to $p=6$. No proof may silently substitute $\lambda_6$ for $\zeta_p$, or let the fixed resonance eigenvalue acquire $p$-dependence, without a derived embedding or specialization.
Violation: any unannounced $\lambda_6=\zeta_p$ identification outside $p=6$.

**[SG-DZT-8]** No lookup-table transform. A DZT transform earns `[NUM diagnostic]` only if a transform-level structure — zero locus, resultant factorization, field norm, valuation pattern, special value, or functional relation — maps onto a certified Dyadic fact. A transform that merely re-encodes known channel labels is `[FAIL]`, even if it separates classes visually or statistically.
Violation: tagging a relabeling of the $A_p$ table as a diagnostic result.

---

## §4. Layer Routing {#sec-4-layer-routing}

$$\text{Dyadic OPEN 9 (owned)} \xrightarrow{\text{import-ref}} \text{Channel polynomial } P_C \xrightarrow{\text{Res}(\Phi_p,\cdot)} \text{Transform } R_C(p) \xrightarrow{\text{diagnostic}} \text{Arithmetic structure}$$

**Case V cascade channel:** when the channel is a per-$p$ algebraic value rather than a single polynomial (the $q=4,(0,3)$ cascade), the route is instead
$$\text{Dyadic Case-V values } Q_p \xrightarrow{\text{phase removal}} M_p=Q_p/(i\zeta_p^3)\in\mathbb{Q}(\zeta_p)^+ \xrightarrow{N_{\mathbb{Q}(\zeta_p)^+/\mathbb{Q}}} \text{amplitude-norm diagnostic}.$$
The resultant $\mathrm{Res}(\Phi_p,\cdot)$ path applies to Case P (polynomial-in-$\zeta_p$) channels like $b=5$; the field-norm path applies to Case V channels.

| Question | Layer | Canonical tool |
|---|---|---|
| What is the certified channel fact? | Dyadic (owned) | OPEN 9 ledger; cited by `[import-ref]`, never re-owned |
| What is the channel polynomial/value? | Channel | $P_C(x)$ extracted from Dyadic; raw vs normalized vs cascade distinguished |
| What does the transform compute? | Transform | $R_C(p)$, field norm, valuation, $\log|R_C|/\varphi(p)$, special value |
| What does the transform mean? | Diagnostic | mechanism mapping under SG-DZT-8; Mahler/norm reading is `[HYP]` until earned |

Routing rules:
- Diagnostic-layer structure does not certify a Dyadic-layer claim; it reproduces or predicts one, and prediction is confirmed only by Dyadic enumeration.
- $\lambda_6$ and $\zeta_p$ are distinct objects across the channel→transform boundary (SG-DZT-7).
- No transform object imports from the discrete branch or AZ Thread C without a named bridge theorem (SG-DZT-1/2).

<!-- AI_CONTEXT_CORE_END -->

---

## §5. High-Risk Claims Ledger {#sec-5-high-risk}

| Claim | Valid form | Forbidden overclaim | Section |
|---|---|---|---|
| $b=5$ survival reproduction | $R_{(0,5)}(p)\ne0$ on finite horizon, reproduces certified all-$p$ survival `[RESULT]` `[from: ALG]` | DZT *proves* all-$p$ survival (it is Dyadic-owned, imported) | §6.2 |
| Amplitude norm | $\lvert N_+(M_p)\rvert=\ell(p)^2/2^{d_p}$ for all $p=4s\ge12$, `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` (DZT-THM-CASCADE-NORM-LAW); per-point values `[ALG]` `[scope: validation table p=12–64; audit p≤1000]` | the 2-power/support-on-2 *law* — **falsified** at $p=40$; the law without its Dyadic assumption; a sign of $N_+(M_p)$ inferred from the unsigned tables or the magnitude law alone | §6.3 |
| Norm sign | $\operatorname{sgn}N_+(M_p)=(-1)^{\nu(p)}$ for all $p=4s\ge12$, `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` (DZT-THM-CASCADE-NORM-SIGN) | interpreting the field-norm sign as the sign of a chosen embedding of $M_p$; relabelling unsigned audits as signed products; removing the Dyadic assumption | §6.3 |
| Element denominator and polynomial | DZT-THM-CASCADE-INTEGRALITY; least integer denominator $2^{\lceil kD/d\rceil}$; full-degree polynomial additionally uses field generation, signed constant additionally uses norm sign | conflating field-norm denominator with element denominator; inferring valuations from norm alone; Eisenstein or other-channel claims | §6.3.1, §6.3.6 |
| Generated fields and conductor | DZT-THM-CASCADE-FIELD-GENERATION and DZT-THM-CASCADE-FIELD-CONDUCTOR; $p=4s\ge12$, $k\ne0$, conductor uses generation | $k=0$ or $p=8$; approximate-value inversion; probabilistic independence from algebraic orbit counts | §6.3.2, §6.3.5 |
| Trace and Galois moments | DZT-THM-CASCADE-FIELD-TRACE and DZT-THM-CASCADE-GALOIS-MOMENTS; exact trace, fixed positive integer order, labelled profiles and limiting shares | trace integrality without valuation premise; uniform-in-order asymptotic; finite-p share bounds from limiting endpoints; dynamical orbit or classical-zeta implication | §6.3.3–6.3.4, §6.3.6 |
| Phase-law import | $Q_p=i\zeta_p^3M_p$, $M_p\in\mathbb{Q}(\zeta_p)^+$ as Dyadic **all-$p$ `[THM]`** (DYAD-THM-Q403-PHASELAW) | zeta-continuation / RH / prime-distribution reading without a named DZT bridge (SG-DZT-4) | §6.3, §7 |
| Cyclotomic transform | vanishing $\iff \Phi_p\mid P_C$ `[ALG]` | a $p^{-s}$/RH/Euler-product reading | §1 |
| $\lambda_6$ vs $\zeta_p$ | distinct except $p=6$ (SG-DZT-7) | identifying them at general $p$ | §3 |
| AZ graph-zeta relation | none without bridge (SG-DZT-1) | DZT continues/validates AZ Thread C | §3 |

---

## §6. Main Scientific Ledger {#sec-6-ledger}

### §6.1 The channel transform `[DEF]` {#sec-6-1-transform}

`[DEF]` For $P_C\in\mathbb{Q}[x]$ (or a number-field channel value), $R_C(p)=\mathrm{Res}(\Phi_p,P_C)=\prod_{\zeta_p}P_C(\zeta_p)\in\mathbb{Q}$ (integer when $P_C\in\mathbb{Z}[x]$). `[ALG]` Standard resultant theory: $\Phi_p$ monic and irreducible over $\mathbb{Q}$ is the minimal polynomial of $\zeta_p$, so $R_C(p)=0\iff\Phi_p\mid P_C\iff P_C(\zeta_p)=0$. The transform is channel-indexed; cross-channel comparison is the intended observable.

### §6.2 DZT-OPEN-0A, $b=5$ row `[RESULT]` `[from: ALG]` {#sec-6-2-b5-row}

`[import-ref]` `[ALG]` `[import: RTG_DYADIC_OSCILLATOR_DSN v6.4.24 §6.11 | DYAD-ALG-B5-ALLP-NONVANISHING]` Channel polynomial $N(x)=2x^6+x^5-5x^4-3x^3-4x^2+2x+1$, with the certified statement $\Phi_p\nmid N$ for all $p$ (cyclotomic non-division; $\deg N=6\Rightarrow$ exception set $\varphi(p)\le6$, all checked). It closes the Dyadic OPEN module DYAD-OPEN-B5-ALLP.

`[RESULT]` `[from: ALG]` `[scope: finite horizon sweep]` Computing $R_{(0,5)}(p)=\mathrm{Res}(\Phi_p,N)$:

| $p$ | $\varphi(p)$ | $R_{(0,5)}(p)$ | zero? |
|---:|---:|---:|:--:|
| 6 | 2 | 147 | no |
| 7 | 6 | 30808 | no |
| 8 | 4 | 4132 | no |
| 10 | 4 | 101 | no |
| 12 | 4 | 3589 | no |
| 13 | 12 | 1004078323 | no |
| 14 | 6 | 155968 | no |
| 30 | 8 | 3232051 | no |

The transform is nonzero throughout, reproducing the imported $b=5$ survival on the tested horizon, and carries arithmetic magnitude beyond the zero/nonzero bit (satisfying SG-DZT-8: nonvanishing resultant $=$ cyclotomic non-division, mapped onto a certified fact). Certified by `dzt_open_0a_verify.py` (exit 0; output attributes the all-$p$ statement to DYAD-OPEN-B5-ALLP and only the finite sweep to DZT). The all-$p$ statement remains Dyadic-owned (`[import-ref]`); DZT reproduces it on the horizon and supplies the size diagnostic.

### §6.3 Cascade amplitude norm `[THM]` — mixed content {#sec-6-3-nearmiss-norm}

`[import-ref]` `[THM]` `[import: RTG_DYADIC_OSCILLATOR_DSN v6.4.24 §6.11 | DYAD-THM-Q403-PHASELAW]` Each $q=4,(0,3)$ cascade value (Dyadic extraction DYAD-ART-Q403-EXTRACT; closed form in §7) factors as $Q_p=i\zeta_p^3 M_p$ with $M_p=Q_p/(i\zeta_p^3)\in\mathbb{Q}(\zeta_p)^+$ for all $p=4s\ge12$ ($p=8$ the zero degeneracy); the direction $i\zeta_p^3$ is universal ($\lambda^{-s}=-i$). $M_p$ is a real algebraic number whose sign is not asserted here. DZT's pointwise re-verification at the audited $p$ (incl. $p=40$) corroborates the Dyadic theorem; the all-$p$ proof is Dyadic-owned. `[ALG]` `[scope: object-level, all p=4s≥12]` Hence the norm $N_{\mathbb{Q}(\zeta_p)^+/\mathbb{Q}}(M_p)\in\mathbb{Q}$ is a well-defined invariant for all $p=4s\ge12$; the magnitude and sign laws below are conditional on the owner closed form; the validation table remains finite-horizon.

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` `[proof: written derivation]` `[RID: DZT-THM-CASCADE-NORM-LAW]` **Amplitude-norm law.** For every $p=4s\ge12$,
$$\lvert N_+(M_p)\rvert=\frac{\ell(p)^2}{2^{d_p}},\qquad d_p=\frac{\varphi(p)}{4}+[p=2^k]+[p=3\cdot2^k],$$
where $\ell(p)=\ell$ if $p=8\ell^a$ with $\ell$ an odd prime and $\ell^a\equiv1\!\pmod4$, and $\ell(p)=1$ otherwise. Hence the odd part of the numerator is $\ell^2$ exactly at the points $p=8\ell^a$, $\ell^a\equiv1\!\pmod4$, and $1$ elsewhere; the denominator is always $2^{d_p}$; on that set $\lvert N_+(M_{8\ell^a})\rvert=\ell^2/2^{\varphi(\ell^a)}$. The sign of $N_+(M_p)$ is not part of the statement. The assumption is the imported closed form of $Q_p$ (§7); $L=\zeta_p$ and $I=L^s$ are field elements of $K=\mathbb{Q}(\zeta_p)$.
*Proof.* (i) Roots of unity in $K$ have norm 1 and $M_p\in K^+$, so $N_+(M_p)^2=N_{K/\mathbb{Q}}(M_p)=N_{K/\mathbb{Q}}(A_s)\big/\big(N_{K/\mathbb{Q}}(2)\,N_{K/\mathbb{Q}}(L+1)^4\,N_{K/\mathbb{Q}}(L^2+L+1)\big)$ with $A_s=IL^2+I-L^2+1$. (ii) $A_s=(I-1)(L^2-I)$ and $L^2-I=L^2(1-L^{s-2})$. (iii) `[MATH]` For $\eta\in K$ of exact order $n>1$: $N_{K/\mathbb{Q}}(1-\eta)=\Phi_n(1)^{\varphi(p)/\varphi(n)}$, with $\Phi_n(1)=\ell$ if $n=\ell^a$ and $\Phi_n(1)=1$ otherwise. (iv) By (iii): $N(2)=2^{\varphi(p)}$; $N(I-1)=2^{\varphi(p)/2}$ ($I$ has order 4; $I-1$ is not a unit); $N(L+1)=2$ if $p=2^k$ and $1$ otherwise ($1+L=1-L^{2s+1}$, of order $p$); $N(L^2+L+1)=4$ if $p=3\cdot2^k$ and $1$ otherwise ($L^2+L+1=(1-L^3)/(1-L)$). The order of $L^{s-2}$ is $n=p/\gcd(p,s-2)$; with $p=2^\alpha m$, $m$ odd: $n=p$ if $\alpha=2$; $n=2^{\alpha-1}m$ if $\alpha\ge4$; and for $p=8q$, $n=q$ if $q\equiv1\!\pmod4$ and $n=2q$ if $q\equiv3\!\pmod4$. So $N(1-L^{s-2})=\ell^4$ if $p=8\ell^a$ with $\ell^a\equiv1\!\pmod4$, $4$ if $p=2^k$, and $1$ otherwise; at $p=8$, $n=1$ and $Q_8=0$. (v) Assembling, $N_+(M_p)^2=2^{-\varphi(p)/2}\,\ell(p)^4\,4^{[p=2^k]}\big/\big(16^{[p=2^k]}\,4^{[p=3\cdot2^k]}\big)$, the square of the stated value ($4\mid\varphi(p)$). $\square$
The mod-4 gate is the order of $L^{s-2}$: for $p=8q$ it is $q$ exactly when $8\mid s-2$. Step-by-step audit of the proof sources (named in §9): `records/dzt/DZT_NORM_LAW_OWNER_REVIEW.md` §3. Exact check for $12\le p\le4000$: DZT-ART-NORMLAW-CHECK (§8). It contains DZT-ALG-CASCADE-NORM and DZT-ALG-CASCADE-ANOMALY-SET as finite cases.

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` `[proof: written derivation]` `[RID: DZT-THM-CASCADE-NORM-SIGN]` **Amplitude-norm sign law.** For every $p=4s\ge12$, let $\nu(p)=1$ if and only if one of the following mutually disjoint conditions holds, and $0$ otherwise:
1. $p=2^j$, $j\ge4$;
2. $p=3\cdot2^j$, $j\ge3$;
3. $p=4\ell^a$, with $\ell$ an odd prime, $\ell\equiv3,5\pmod8$, $a\ge1$, and $p\ne12$.

Then $\operatorname{sgn}N_+(M_p)=(-1)^{\nu(p)}$. Every other admissible point is positive, in particular every $p$ with at least two distinct odd prime factors. This is the sign of the maximal real-subfield norm of $M_p=Q_p/(I L^3)$, not the sign of $M_p$ in one embedding. Combining with DZT-THM-CASCADE-NORM-LAW gives the signed law (same Dyadic assumption):
$$N_+(M_p)=(-1)^{\nu(p)}\frac{\ell(p)^2}{2^{d_p}},$$
with $\ell(p)$ and $d_p$ exactly as in the magnitude theorem above.

*Proof.*

**Conjugate count.** In the real subfield, choose exactly one unit per pair $\{a,-a\}$, namely $a\equiv1\pmod4$. For $\theta=2\pi a/p$, the closed form gives
$$\sigma_a(M_p)=\frac{\cos\theta-\sin\theta}{16\cos^4(\theta/2)(1+2\cos\theta)}.$$
The fourth power is positive at all units; a numerator zero would require a unit at $a=p/8$ or $5p/8$ (excluded for $p\ge12$), a denominator zero at $p/3$ or $2p/3$ (nonunits). Thus the sign exponent is the sum modulo 2 of the unit counts in the two open intervals $(p/8,5p/8)$ and $(p/3,2p/3)$ within this representative system. Intersections count twice as required.

**Reduction to arithmetic.** Put $s=2^km$ with $m$ odd. Möbius inversion of $\gcd(a,m)=1$ and reduction modulo 2 reduce the exponent to
$$E=\sum_{d\mid\operatorname{rad}(m)}[A(s/d,d\bmod4)+B(s/d,d\bmod4)]\pmod2.$$
Substitute $a=db$ for each odd squarefree divisor $d$; $a\equiv1\pmod4$ becomes $b\equiv d\pmod4$. For $r=1,3$, $A(t,r)$ and $B(t,r)$ count integers $b\equiv r\pmod4$ in $(t/2,5t/2)$ and $(4t/3,8t/3)$ respectively. The exact strict-interval counts are
$$A(t,r)=\left\lceil\frac{5t-2r}{8}\right\rceil-\left\lfloor\frac{t-2r}{8}\right\rfloor-1,$$
$$B(t,r)=\left\lceil\frac{8t-3r}{12}\right\rceil-\left\lfloor\frac{4t-3r}{12}\right\rfloor-1.$$
These formulas also handle the scaled endpoints at $t=1,2$.

**Denominator parity.** Reflection interchanges $r=1,3$ for $B$. The formulas give $B(t+6,r)=B(t,r)+2$ and the counts $0,1,1,1,2,2$ for $t=1,\ldots,6$, $r=1$. Hence $B(t,r)\equiv[t\text{ even}]+[3\mid t]$. For $m>1$ the constant cancels, and only $m=3$ leaves an odd number of squarefree divisors with $3\mid m/d$: when $3^2\mid m$ all such terms cancel; when $v_3(m)=1$ their count is $2^{\omega(m)-1}$. Thus $E_B=[m=3]$ for $m>1$. For $m=1$ the admissible case has $k\ge2$ and $E_B=1$.

**Numerator parity.** If $k\ge2$, $A(t,r)=t/2$ is even. If $k=1$, write $t=2u$; the endpoints of $(u,5u)$ are both $u\bmod4$, so the parity is $1+[r\equiv u\pmod4]$. In the divisor sum this depends only on $m\bmod4$ and cancels for $m>1$; $m=1,k=1$ is excluded. Thus even $s$ gives precisely cases 1 and 2. If $k=0$, $m\ge3$ and $A(t+8,r)=A(t,r)+4$. For odd $t=1,3,5,7$ the $r=1$ counts are $1,1,2,4$; the two residues have opposite parity. Write $e_\chi(u)\in\mathbb F_2$ for the exponent of the quadratic character $\chi(u)=(-1)^{e_\chi(u)}$ on odd residues mod 8. The table gives $A(t,r)\equiv1+e_{-2}(t)+e_{-1}(r)$, where the characters have zero-exponent sets $\{1,3\},\{1,5\}$, respectively. Their sum is $e_2$, with zero set $\{1,7\}$. These are homomorphisms on the odd residue group, so constant terms cancel and
$$E_A=\sum_{d\mid\operatorname{rad}(m)}e_2(d)
=2^{\omega(m)-1}\sum_{\ell\mid m,\ \ell\ {\rm prime}} e_2(\ell)\pmod2.$$
It vanishes for two or more odd primes and equals $[\ell\equiv3,5\pmod8]$ for $m=\ell^a$. The denominator contribution cancels exactly the $m=3$ case, giving the exception $p=12$, not $p=36$. This establishes the conditional sign theorem. The signed law follows by multiplying the adopted nonzero magnitude by this sign. $\square$

Proof provenance and review: `records/dzt/DZT_SD001_OWNER_ASSESSMENT.md` §§2–3 and `records/dzt/DZT_SD001_SIGN_PROOF_REVIEW.md`; bounded sign checks in §8. The prior unsigned table remains unchanged.

`[ALG]` `[RID: DZT-ALG-CASCADE-NORM]` `[scope: validation table, p=12–64; canonical computation is the p≤1000 closed-form audit below]` The absolute value of the real-subfield norm, $\lvert N_{\mathbb{Q}(\zeta_p)^+/\mathbb{Q}}(M_p)\rvert$, is rational at every point:
$$\big(\tfrac14,\tfrac18,\tfrac14,\tfrac18,\tfrac18,\tfrac1{32},\tfrac18,\tfrac{25}{16},\tfrac1{32},\tfrac1{32},\tfrac1{64},\tfrac1{64},\tfrac1{16},\tfrac1{512}\big),\quad p=(12,16,20,24,28,32,36,40,44,48,52,56,60,64).$$
Pure 2-power at all 14 points except $p=40$: $\lvert N_+(M_{40})\rvert=\tfrac{25}{16}=5^2\cdot2^{-4}$ (numerator $5^2$; the only value above 1 on the table). The values are absolute values: the closed-form audit computes $\sqrt{\lvert N_{\rm full}\rvert}$ (§8, DZT-ART-CF-AUDIT), which does not determine the sign; for the signed field norm use DZT-THM-CASCADE-NORM-SIGN together with the magnitude law. Machine-verified `dzt_casev_norm_audit.py` (14-point, exit 1, falsifier flags $p=40$); $p=40$ and $p=60$ cross-checked against fresh Dyadic-engine extractions (runs source-reported; §8).

`[FAIL]` `[RID: DZT-HYP-MAHLER-NEARMISS]` The v0.4 hypothesis — $N_+(M_p)$ a pure 2-power / amplitude supported only on the prime above 2 for all $4\mid p$ — is **falsified** by $p=40$. The 2-power pattern held on the original $p=12$–$36$ window and at $p=44,48,52$, but is not a family law. Permanent record: Appendix B.

`[ALG]` `[RID: DZT-ALG-P12-NORM]` The certified cascade-boundary survivor $v=-13+\tfrac{15\sqrt3}{2}\in\mathbb{Q}(\sqrt3)$ (Dyadic, channel $(q,D)=(4,(0,3))$, $p=12$; $|v|\approx0.0096$) has $\mathbb{Q}(\sqrt3)/\mathbb{Q}$ **reduced** field norm $N_{\mathbb{Q}(\sqrt3)/\mathbb{Q}}(v)=v\,\bar v=(-13)^2-3\big(\tfrac{15}{2}\big)^2=169-\tfrac{675}{4}=\tfrac14$. The smallness of $|v|$ coincides with a large conjugate ($\bar v\approx-25.99$) and a small rational norm $\tfrac14$. The norm value is exact and machine-verified (`dzt_open_0a_verify.py`, §8; run source-reported). It is the $\varphi/2=2$ point ($\mathbb{Q}(\zeta_{12})^+=\mathbb{Q}(\sqrt3)$); $p=8$ is the $Q_8=0$ degeneracy ($\mathbb{Q}(\zeta_8)^+=\mathbb{Q}(\sqrt2)$). A fact about one value; survives the family falsification.

`[ALG]` `[scope: finite horizon p≤1000, 249 points]` `[RID: DZT-ALG-CASCADE-ANOMALY-SET]` The odd-prime anomalies are exactly $p=8\ell^a$ with $\ell^a\equiv1\!\pmod4$: the 20 points $\{40,72,104,136,200,232,296,328,392,424,488,584,648,712,776,808,872,904,968,1000\}$, each with $\lvert N_+\rvert$ numerator exactly $\ell^2$ (e.g. $p=72=8\cdot3^2\!\to9/64$; $p=200=8\cdot5^2\!\to25/2^{20}$; $p=392=8\cdot7^2\!\to49/2^{42}$). Machine-verified `dzt_anomaly_rule_check.py` (exit 0, 0 mismatches / 249; run source-reported, §8). It is the $p\le1000$ case of DZT-THM-CASCADE-NORM-LAW.

`[ALG]` `[scope: finite horizon p≤1000]` **Correction of the imported note.** The note's pattern "anomaly for every odd prime power $q$" is **false**: prime powers $q\equiv3\!\pmod4$ ($p=24,56,88,152,184,216,\dots$) are pure 2-powers on the audited range. The required condition is $q\equiv1\!\pmod4$. The note's formula $N_+=2^{-\varphi(q)}$ is also wrong as a value: on the anomaly set only its denominator exponent is right ($d_{8\ell^a}=\varphi(\ell^a)$, while $\lvert N_+(M_{8\ell^a})\rvert=\ell^2/2^{\varphi(\ell^a)}$, e.g. $25/16\ne2^{-\varphi(5)}$ at $p=40$). The general law, denominators included, is DZT-THM-CASCADE-NORM-LAW.

#### §6.3.1 Element-level arithmetic {#sec-6-3-1-integrality}

Throughout, $p=4s\ge12$, $L=\zeta_p$, $I=L^s$, $K=\mathbb Q(L)$, $E=K^+$, $d=\varphi(p)/2$, and the nonzero amplitude is
$$M=M_p=\frac{Q_p}{IL^3}=\frac{L^2(I-1)(L^2-I)}{2I(L+1)^4(L^2+L+1)}\in E^\times.$$
The object is the fixed Case-V cascade $(q,D_{\rm channel})=(4,(0,3))$ in DYAD-THM-Q403-PHASELAW, not a modulus at one embedding, a different cascade, or a dynamical orbit observable. Let $\delta=[p=2^j]+[p=3\cdot2^j]$, $D=d/2+\delta$ and $\ell=\ell(p)$ as in the adopted magnitude law $|N_E(M)|=\ell^2/2^D$ (here $D$ is a denominator exponent). Exclude $p=8$, $k=0$ from field-of-powers statements, and all other channels.

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW and DZT-THM-CASCADE-NORM-LAW]` `[proof: written derivation]` `[RID: DZT-THM-CASCADE-INTEGRALITY]` **Integral scaling and normalized valuations.**

For some $U\in\mathcal O_E^\times$,
$$M^d=(\ell^2/2^D)U.$$
For a prime $\mathfrak p\mid r$ write $w_{\mathfrak p}=v_{\mathfrak p}/v_{\mathfrak p}(r)$, so $w_{\mathfrak p}(r)=1$. Then $w_{\mathfrak p}(M)=-D/d$ if $r=2$, $2/d$ if $r=\ell>1$, and $0$ otherwise. Consequently for every integer $k\ge1$:
$$b_k=\min\{b\in\mathbb Z_{>0}:b M^k\in\mathcal O_E\}=2^{\lceil kD/d\rceil},\qquad
\{x\in\mathbb Q:xM^k\in\mathcal O_E\}=2^{\lceil kD/d\rceil}\ell^{-\lfloor 2k/d\rfloor}\mathbb Z.$$
Here $\ell=1$ makes the odd factor trivial. In particular $b_1=2$; $2M$ is an algebraic unit iff $p=12$. Further, $2M^2$ is integral iff $\delta=0$, a unit iff also $\ell=1$; the same holds for $\sqrt2M$ in the subfamily $8\mid p$.

*Proof.* For a primitive root $\eta$ of order $n>1$, $(1-\eta^a)/(1-\eta)$ is a unit whenever $\gcd(a,n)=1$: both it and its inverse are finite geometric sums. Multiplying over all conjugates and extending to $K$ yields $(1-\eta)^{2d}\sim N_{K/\mathbb Q}(1-\eta)$, with $\sim$ denoting association by a unit. The displayed $M$ is a product/quotient of such factors, roots of unity and the rational factor 2: use $L^2-I=L^2(1-L^{s-2})$, $L+1=1-L^{2s+1}$, and $L^2+L+1=(1-L^3)/(1-L)$. All difference factors have roots of order $>1$ on this scope. Thus $(M^d/|N_E(M)|)^2$ is a unit in $K$. Its square and inverse square are integral; transitivity of integrality puts the element and inverse in $\mathcal O_E$. This proves the claimed associate relation, not merely a norm inference. Valuations then give the rational-scaling module and least integer denominator directly. Since $1/2\le D/d\le1$ with equality at the upper end only at $p=12$, the unit criteria follow: $\delta=1$ implies $d\ge4$ except at $p=12$; if $\delta=0$, $D/d=1/2$. For $8\mid p$, $\sqrt2\in E$ and its normalized valuation at 2 is $1/2$, with no odd-prime valuation.

**Degree/polynomial subclaims.** If $F=\mathbb Q(M)$, $n=[F:\mathbb Q]$, $h=d/n$, norm transitivity implies $h\mid\gcd(d,D)$ and, if $\ell>1$, $h\mid2$. This gives full degree on the two exceptional families (except $p=12$, handled by $M_{12}=13-15\sqrt3/2$), but does not on its own establish all-p full degree. Put $D'=nD/d$. Each conjugate has the same normalized local valuations, so the coefficient of degree $n-j$ in the monic minimal polynomial $f$ has $v_2\ge-jD/d$ and no negative odd valuations. Hence $P=2^{D'}f\in\mathbb Z[X]$ is primitive, its leading coefficient is $2^{D'}$ and $|P(0)|=\ell^{2n/d}$. Its constant term is odd. This uses the norm and valuation bounds. For the monic minimal polynomial $g$ of $2M$, $g\equiv X^n\pmod2$ if $p\ne12$, and $g\equiv X^n\pmod\ell$ on an odd anomaly; neither is an Eisenstein assertion. The full-degree specialization in §6.3.6 uses DZT-THM-CASCADE-FIELD-GENERATION separately.

#### §6.3.2 Fields generated by powers {#sec-6-3-2-field-generation}

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` `[proof: written derivation]` `[RID: DZT-THM-CASCADE-FIELD-GENERATION]` **All-p field generation.**

$$\mathbb Q(M^k)=E\quad(k\in\mathbb Z\setminus\{0\}).$$
If $n_p=\operatorname{ord}(-L^6)=2s/\gcd(s+3,6)$, then
$$\mathbb Q(Q_p^k)=\begin{cases}E&n_p\mid k,\\ K&n_p\nmid k.\end{cases}$$

*Proof.* Choose the real embeddings $0<a<p/2$, $\gcd(a,p)=1$. Put $h=\pi/p$, $b=p/2-a$ and $t=2bh$. Write $L_a=-e^{-it}$, $I_a=i\epsilon_a$. Then $(L_a+1)^4=16e^{-2it}\sin^4(t/2)$ and $L_a^2+L_a+1=e^{-it}(2\cos t-1)$. Substitution in the closed form gives
$$M_a=\frac{\cos t+\epsilon_a\sin t}{16\sin^4(t/2)(2\cos t-1)},\qquad \epsilon_a=(-1)^{(a-1)/2}.$$
There is a unit $a_0=p/2-1$ with $b=1$; all competitors have odd $b\ge3$. At $p\ge20$ the extremal value is positive and $M_{a_0}>1/(32\sin^4h)>p^4/3200$, using $\cos(2h)-\sin(2h)>1/2$ and $\pi^4<100$. For $t\le\pi/4$ use $\sin(3h)>2\sin h$ and $2\cos t-1\ge\sqrt2-1$ to bound the competing absolute-value ratio by $(2+\sqrt2)/8<1$. For $t\ge\pi/4$, $|t-\pi/3|\ge2\pi/(3p)$ since $6b-p$ is even nonzero. Use $2\cos t-1=-4\sin((t+\pi/3)/2)\sin((t-\pi/3)/2)$: the first sine is at least $\sqrt2/2$ and the second has modulus at least $|t-\pi/3|/\pi$. Thus $|2\cos t-1|\ge4\sqrt2/(3p)$. Together with $\sin(t/2)>3/8$ this gives $|M_a|<64p/27$, hence ratio $<204800/(27p^3)<1$. At $p=12$ the two values are $13\pm15\sqrt3/2$; at $p=16$, $t_0=\pi/8<2/5$, so $\cos t_0-\sin t_0>1-(2/5)^2/2-2/5=13/25>1/2$, $0<2\cos t_0-1<1$, and $\sin(t_0/2)<1/5$. Hence $M_{a_0}>625/32$. For all competitors $t\ge3\pi/8$, $\sin(t/2)\ge\sin(3\pi/16)>1/2$ and $2\cos t\le\sqrt{2-\sqrt2}<4/5$, so $|2\cos t-1|>1/5$ and $|M_a|<5\sqrt2<15/2$. Thus the strict maximum in absolute value is unique.

A stabilizer of $M^k$ for positive $k$ preserves that unique maximizer under the regular Galois action on real embeddings, so it is trivial in $\operatorname{Gal}(E/\mathbb Q)$. For $Q^k$, the unit-modulus phase makes the maximizers exactly the pair $a_0,-a_0$ in $\operatorname{Gal}(K/\mathbb Q)$; any stabilizer lies in $\{1,c\}$ with $c$ conjugation. Since $Q/\overline Q=-L^6$, conjugation fixes $Q^k$ iff $n_p\mid k$. The formula for $n_p$ follows from $\gcd(4s,2s+6)=2\gcd(s+3,6)$. Negative powers generate the same fields as the corresponding positive powers. No dependence on the norm magnitude or sign law enters this argument.

#### §6.3.3 Exact trace {#sec-6-3-3-field-trace}

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` `[proof: written derivation]` `[RID: DZT-THM-CASCADE-FIELD-TRACE]` **Exact field trace, positivity and asymptotic.**

Define $T_p=\operatorname{Tr}_{E/\mathbb Q}(M)$, $\gamma=(-1)^{s-1}$, and the real Dirichlet characters $\chi_3,\chi_4$ (zero on nonunits). In sums below $\mu$ is the Möbius function and a divisor with $\mu(d')=0$ contributes zero; $d'$ is a divisor variable distinct from the field degree $d$. Set
$$\begin{aligned}
J_k&=\sum_{d'\mid p}\mu(d')(p/d')^k,\\
C_3&=\sum_{d'\mid p,\ d'\ {\rm odd}}\mu(d')\chi_4(d')(p/d')^3,\\
A&=\sum_{d'\mid p,\ \mu(d')\ne0}\mu(d')(p/d')\chi_3(p/(2d')),\\
B&=\sum_{d'\mid p,\ d'\ {\rm odd}}\mu(d')\chi_4(d')(p/d')[1-\sec(\pi p/(12d'))].
\end{aligned}$$
All arguments of the characters are integers on the stated support; the secant has the period-six value table $(1,2,-2,-1,-2,2)$ at $p/(4d')\bmod6=0,1,\ldots,5$. The formula is
$$T_p=J_4/1440+J_2/36+\gamma C_3/256+A/12+\gamma B/8.$$
It satisfies $T_p>0$, and $T_p=J_4/1440+\gamma C_3/256+J_2/36+O(p(1+\log p))$, so $T_p/J_4\to1/1440$ uniformly along the admissible integers.

*Proof.* Transform the full unit sum by $b=p/2-a$, $x=\pi b/p$; $\chi_4(a)=\gamma\chi_4(b)$. With $y=\sin^2x$, the numerator is $\cos2x+\gamma\chi_4(b)\sin2x$ and denominator $16y^2(1-4y)$. Its even part decomposes as $1/(16y^2)+1/(8y)+1/(2(1-4y))$. The odd part before multiplication by $\gamma\chi_4(b)$ decomposes as $\cot x\,\csc^2x/8+\cot x/2+\sin2x/(1-4y)$. Sum with the factor $1/2$ for the real field. Cotangent multiplication $\sum_{j=0}^{n-1}\cot(u+j\pi/n)=n\cot(nu)$ and derivatives give the ordinary sums $(n^2-1)/3$ and $(n^4+10n^2-11)/45$ for $\csc^2,\csc^4$ over $j=1,\ldots,n-1$. For $n=4m$, summing the cotangent separately over the residues $1,3\bmod4$ gives $\sum_{j=1}^{n-1}\chi_4(j)\cot(u+j\pi/n)=m[\cot(mu+\pi/4)-\cot(mu+3\pi/4)]=(n/2)\sec(nu/2)$. At $u=0$ this gives $n/2$; half its second derivative gives $n^3/16$ for $\chi_4\cot\csc^2$. Inclusion-exclusion therefore yields $J_4/1440+J_2/36+\gamma C_3/256$ and the ordinary weighted cot term $\gamma\sum_{d'\ {\rm odd}}\mu(d')\chi_4(d')(p/d')/8$.

For the shifted terms use
$$\frac{1}{1-4\sin^2 x}=\frac{\cot(x+\pi/6)-\cot(x-\pi/6)}{2\sqrt3},\quad
\frac{\sin2x}{1-4\sin^2x}=-\frac{\cot(x+\pi/6)+\cot(x-\pi/6)}4.$$
Inclusion-exclusion is over extended summands: at cotangent poles take the finite part zero (constant Laurent coefficient), which preserves the multiplication identity by taking constant terms under a common shift. No original unit is at a pole. For even $n$, the unweighted sum of $1/(1-4\sin^2(j\pi/n))$ over $j=1,\ldots,n-1$, interpreted by the shifted-cotangent finite parts, is $n\cot^*(n\pi/6)/\sqrt3-1$; the $-1$ cancels in the Möbius sum. Since $\cot^*(n\pi/6)=\chi_3(n/2)/\sqrt3$, the factor $1/4$ from the even term and real-field sum yields $A/12$. The weighted shifted sum over odd residues of modulus $n=4m$ has no poles and is $n\sec(n\pi/12)$ for the sum of both shifts. It combines with the ordinary weighted cot term to give $\gamma B/8$. This recovers the exact formula from the closed form alone.

For positivity, $J_4>(7/8)p^4$ (the Euler product is bounded below by $1-\sum_{n\ge2}n^{-4}>7/8$), $|C_3|<(11/10)p^3$ (sum over odd divisors, bounded by the sum of inverse cubes of positive odd integers), $|A|\le p^2$, $|B|\le3p^2$, and $J_2>0$, so
$$T_p>p^2(7p^2/11520-11p/2560-11/24).$$
The bracket is positive and increasing from $p=32$; the five remaining values for $p=12,16,20,24,28$ are respectively $26,24,144,164,495$. The sharper bounds $|A|\le p(1+\log p)$ and $|B|\le3p(1+\log p)$ follow from the harmonic sum; together with the $C_3,J_2$ bounds they give the displayed asymptotic. No prime-distribution input.

#### §6.3.4 Galois moments and profiles {#sec-6-3-4-galois-moments}

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` `[proof: written derivation]` `[RID: DZT-THM-CASCADE-GALOIS-MOMENTS]` **Fixed-order moments, labelled profile and limiting shares.**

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

*Proof.* Near $b\le p/8$, write $16x^4m_p(b)=H_e(x)=(x/\sin x)^4(\cos2x+e\sin2x)/(2\cos2x-1)$. The numerator is $1+2ex-2x^2+O(x^3)$ and the combined denominator $(\sin x/x)^4(2\cos2x-1)=1-(14/3)x^2+O(x^4)$. Consequently $H_e=1+2ex+(8/3)x^2+O(x^3)$ and the quadratic coefficient of its $k$-th power is $8k/3+2k(k-1)=2k(3k+1)/3$. Both signs have bounded third derivatives on the compact near interval for fixed $k$, and $H_e\ge0$, so the signed/absolute expansions agree there. Summing the remainder gives $O_k(p^{4k-3}\sum_{b\le p/8}b^{-(4k-3)})$, precisely the stated near orders.

Far from the fourth-order pole one must retain the displaced simple pole. For $t=2x>\pi/4$, factoring the denominator and using the sine chord inequality gives $|2\cos t-1|\ge (2\sqrt2/(3p))|6b-p|$; $\sin(t/2)>3/8$ and the numerator modulus is at most $\sqrt2$. Thus $|m_p(b)|\le128p/(27|6b-p|)$. A nonzero integer $|6b-p|$ has at most two such labels, so the far sums are $O(p(1+\log p))$ for $k=1$ and $O_k(p^k)$ for $k\ge2$, absorbed in the error. This explicitly handles the moving pole rather than expanding there. Extending each near power sum to infinity costs $O_k(p)$ after its factor $p^r$; inclusion-exclusion and complete multiplicativity of $\chi_4$ then give the displayed $J_r,C_r$ terms.

At $k=1$ the three coefficients are $1/1440,\gamma/256,1/36$ (ordinary convergent-series special values); this matches the exact trace in §6.3.3 at those orders. The remaining terms of the exact trace satisfy $|A|\le p(1+\log p)$, $|B|\le3p(1+\log p)$ in the notation of §6.3.3, so its exact formula has the required remainder. This is consistency, not a second exact trace proof. At $k=2$ the coefficients are $1/2419200,61\gamma/11796480,1/25920$; the remainder is $O(p^5)$. The series form of the law does not require the special-value simplifications.

**Labelled profile and sharp share.** Extend $v_p(b)=16\pi^4p^{-4}m_p(b)$ by zero off the finite unit half-system and put $w_p(b)={\bf1}_{(b,p)=1}b^{-4}$ for all positive integers. On the near interval $|H_e-1|\le Cx$ gives a total $O(p^{-1}\sum b^{-3})$. The far $v_p$ sum is $O(p^{-3}(1+\log p))$, the far mask tail $O(p^{-3})$. Hence $\|v_p-w_p\|_{\ell^1}=O(p^{-1})$. For every set $P$ of odd primes, the mask $w_P(b)=b^{-4}{\bf1}_{b\ {\rm odd},\,q\nmid b\ {\rm for\ all}\ q\in P}$ is realized as an $\ell^1$ cluster limit along $p_n=2^{n+2}\prod_{j\le n,\,q_j\in P}q_j$, enumerating the odd primes $q_j$. Pointwise mask convergence plus domination by $b^{-4}$ proves sufficiency. Conversely, any $\ell^1$ limit of $v_p$ along $p\to\infty$ is also a limit of $w_p$ by the proved error bound. Convergence of each odd-prime coordinate of $w_p$, which takes only the two values $0,q^{-4}$, forces eventual stabilization of that prime indicator. These determine every other mask coordinate. This proves the claimed cluster-set characterization, including infinite sets $P$, without a prime-distribution premise.

With $F_k=|m_p(1)|^k/A_k$, boundedness of the profiles and the fixed-$k$ power difference inequality give
$$F_k(p)=\left[\zeta(4k)\prod_{q\mid p,\ q\ {\rm prime}}(1-q^{-4k})\right]^{-1}+O_k(p^{-1}).$$
The mask sum lies between 1 and $(1-2^{-4k})\zeta(4k)$; the upper endpoint is attained on powers of two, the lower approached along products of increasingly many initial odd primes times four. Thus
$$\liminf F_k=[(1-2^{-4k})\zeta(4k)]^{-1},\qquad \limsup F_k=1.$$
These are limiting endpoints, not finite-$p$ bounds. The separate field-generation theorem in §6.3.2 identifies $b=1$ as the unique maximum for all admissible $p$; the share law itself does not depend on that theorem.

#### §6.3.5 Conductor and field lattice {#sec-6-3-5-field-conductor}

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW and DZT-THM-CASCADE-FIELD-GENERATION]` `[proof: written derivation]` `[RID: DZT-THM-CASCADE-FIELD-CONDUCTOR]` **Conductor, field separation and joint orbit.**

Standard cyclotomic-field identities used in the proof are background mathematics; the application to these particular cascade values is the DZT result.

*Field-theoretic proof and application.* For admissible $p,q$, write $K_p=\mathbb Q(\zeta_p)$, $E_p=K_p^+$ and set $g=\gcd(p,q)$, $l=\operatorname{lcm}(p,q)$. The elementary identities $K_pK_q=K_l$ (Bezout of $l/p,l/q$) and $K_p\cap K_q=K_g$ (Galois degree formula and $\varphi(p)\varphi(q)=\varphi(l)\varphi(g)$) also hold for arbitrary positive moduli. Taking real elements gives $E_p\cap E_q=E_g$ and $K_p\cap E_q=E_g$. In $\operatorname{Gal}(K_l/\mathbb Q)$ the stabilizer fixing $E_p$ consists of residues $a\equiv\pm1\bmod p$. To fix both real fields, the two signs must agree modulo $g$ because $4\mid g$. The common stabilizer is exactly $\{1,-1\}$ modulo $l$, by compatibility in the Chinese remainder theorem. For $K_p,E_q$, the first sign must be positive, so the common stabilizer is trivial. Hence
$$E_p E_q=E_l,\qquad K_p E_q=K_l.$$

For an arbitrary positive $n$, if $E_p\subseteq K_n$, then $E_p\subseteq E_h$ with $h=\gcd(p,n)$ by the full-field intersection. For $h\in\{1,2\}$, $E_h=\mathbb Q$, which cannot contain $E_p$. If $h\ge3$ is a proper divisor of $p$, then $\varphi(h)<\varphi(p)$: reducing an odd prime exponent or dropping an odd prime reduces the totient, and reducing the exponent of 2 in a multiple of 4 reduces it strictly, including reduction to exponent zero. Consequently $[E_h:\mathbb Q]<[E_p:\mathbb Q]$. This is a contradiction unless $h=p$. Conversely $p\mid n$ gives both inclusions. The same full-field intersection and strict degree argument yields
$$E_p\subseteq K_n\ \Longleftrightarrow\ p\mid n,\qquad K_p\subseteq K_n\ \Longleftrightarrow\ p\mid n.$$
The conductor, defined as the smallest such $n$, is exactly $p$ for both $E_p,K_p$.

The field-generation theorem (§6.3.2) implies $\mathbb Q(M_p^k)=E_p$ and $\mathbb Q(Q_p^k)\in\{E_p,K_p\}$ with the stated divisibility criterion for every nonzero integer $k$. Thus these values and all their conjugates generate fields of conductor $p$ (normality preserves the generated field under conjugation). For real conjugates of powers of $M_p$, absolute value is multiplication by a rational sign. The factor $IL^3$ and each conjugate thereof have modulus one, so absolute values of conjugates of $Q_p^k$ generate the same real field as those of $M_p^k$. Values in these families at two distinct admissible parameters cannot share a minimal-polynomial root: such an equality up to conjugacy would identify their generated fields and hence conductors. No inversion from approximate magnitudes is established.

For $k,j\ne0$, the pair $(M_p^k,M_q^j)$ generates $E_l$. Its joint Galois orbit therefore has $\varphi(l)/2$ points, a fraction $2/\varphi(g)$ of the Cartesian product of the individual orbits. Equivalently, unit representatives modulo $p,q$, modulo their sign symmetries, are compatible iff their residues agree up to sign modulo $g$. Surjectivity onto the compatible pairs follows by CRT, and the lift is a unit. Linear disjointness holds iff the fraction is one, i.e. $\varphi(g)=2$; on $4\mid g$ this is exactly $g=4$. These are algebraic orbit counts, not probabilistic independence.

#### §6.3.6 Combined arithmetic consequences {#sec-6-3-6-arithmetic-corollaries}

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW and DZT-THM-CASCADE-NORM-LAW]` **Full-degree primitive polynomial (integrality + field generation).** Here $n=d$, $D'=D$ in §6.3.1. Consequently $P_p(X)=2^D\operatorname{minpoly}_{\rm monic}(M_p)$ has degree $d$, leading coefficient $2^D$ and $|P_p(0)|=\ell(p)^2$. Combining also with DZT-THM-CASCADE-NORM-SIGN gives $P_p(0)=(-1)^{d+\nu(p)}\ell(p)^2$; the sign is a separate dependency.

`[THM]` `[assuming: DYAD-THM-Q403-PHASELAW and DZT-THM-CASCADE-NORM-LAW]` **Trace integrality (integrality + exact trace).** By §6.3.1, for $p>12$ each conjugate has normalized 2-adic valuation $-D/d>-1$ and nonnegative odd valuations. Ultrametricity and the fact that $T_p$ is rational give nonnegative integer valuations, hence $T_p\in\mathbb Z$. At $p=12$, $T_{12}=26$. This argument does not need field generation. Combining with §6.3.2, $T_p$ is minus the degree-$(d-1)$ coefficient of the monic minimal polynomial, and the corresponding primitive coefficient is $-2^D T_p$.

These are combined consequences of the named results, not separate independent premises. Fixed-order moment asymptotics do not provide a uniform all-order polynomial reconstruction. No extension to other channels, the zero degeneracy, B1/B2 dynamics, AZ, UV, physical identification, analytic continuation or prime distribution follows.

---

## §7. Import Ledger {#sec-7-imports}

All imports are from `RTG_DYADIC_OSCILLATOR_DSN` v6.4.24 (`dyad-v6.4.24`), checked against that edition for v0.18 and v0.19 (no newer Dyadic tag); identifiers as classified by its Appendix F (`dyad-v6.4.24`), which creates no alias. Ownership remains Dyadic. No AZ, TDR-G, OPEN-M or Genesis import (SG-DZT-1/2/5).

- [RID: DYAD-ALG-B5-ALLP-NONVANISHING] :: $b=5$ channel: $F_{\rm raw}^p(0,5)\ne0$ for every $p\ge6$; channel polynomial $N=2x^6+x^5-5x^4-3x^3-4x^2+2x+1$ with $\Phi_p\nmid N$ :: Dyadic v6.4.24 §6.11 :: source for §6.2 :: dyadic map, $b=5$, all $p\ge6$
  Source status: `[ALG]` (all $p$, complete); it closes the lifecycle identifier DYAD-OPEN-B5-ALLP.
  Verification: owner entry inspected (`EV-SRC-READ`); owner artifacts not rerun by DZT.
- [RID: DYAD-ALG-VANISH-B2] :: $F_{\rm raw}^p(0,2)=0$ for $p\ge4$; no secular mode :: Dyadic v6.4.24 §6.11 :: $b\le4$ row of DZT-OPEN-0A (DZT-ALG-B234-STRUCTURAL) :: dyadic map, $p\ge b+2$ only
  Source status: `[ALG]`.
- [RID: DYAD-ALG-VANISH-B3] :: $F_{\rm raw}^p(0,3)=0$ for $p\ge5$; no secular mode :: Dyadic v6.4.24 §6.11 :: as above :: dyadic map, $p\ge b+2$ only
  Source status: `[ALG]`.
- [RID: DYAD-ALG-VANISH-B4] :: $F_{\rm raw}^p(0,4)=0$ for $p\ge6$; no secular mode :: Dyadic v6.4.24 §6.11 :: as above :: dyadic map, $p\ge b+2$ only
  Source status: `[ALG]`.
- Cascade values at $p=8$ and $p=12$ (no owner RID) :: channel $(4,(0,3))$: $p=8$ cancels; $p=12$ value $-13+\tfrac{15\sqrt3}{2}$ :: Dyadic v6.4.24 §6.11 and §2 OPEN 9 :: §6.3, DZT-ALG-P12-NORM :: dyadic map
  Source status: owner statement without a RID (owner Appendix F, `dyad-v6.4.24`, lists the string DZT used as unmatched); cited as text. Sign as stated by the owner.
- [RID: DYAD-ALG-P6-FACEFLUX] :: $\lambda_6=e^{iF_f/2}=e^{i\pi/3}$ resonance eigenvalue :: Dyadic v6.4.24 §6.2 :: SG-DZT-7 two-root discipline :: $p=6$ only
  Source status: `[ALG]`.
- [RID: DYAD-THM-Q403-PHASELAW] :: for $p=4s$, $s\ge2$: $\sigma_{-1}(Q)=-L^{-6}Q$ for the closed form $Q=L^5(IL^2+I-L^2+1)/[2(L+1)^4(L^2+L+1)]$, $L=\zeta_p$, $I=L^{p/4}=i$; hence $Q_p=i\zeta_p^3M_p$ with $M_p=Q_p/(i\zeta_p^3)\in\mathbb{Q}(\zeta_p)^+$ ($p=8$ the zero degeneracy; nonzero phase law from $p=12$) :: Dyadic v6.4.24 §6.11 :: §6.3 norm object; the assumption of DZT-THM-CASCADE-NORM-LAW and DZT-THM-CASCADE-NORM-SIGN (local consequences); §6.3.1–6.3.6, the five conditional arithmetic theorems and their combined consequences; closed-form audit :: dyadic map, $4\mid p$
  Source status: `[THM]` `[proof: exact algebraic identity]`. Its parts at the owner carry no separate RIDs (owner Appendix F, `dyad-v6.4.24`): the universal direction $\lambda^{-s}=\zeta_p^{-p/4}=-i$ for all $4\mid p$; the reality relation $f^{\bar W}_{(b,a)}=\overline{f^W_{(a,b)}}$, lifting through composition ($J(f^s)=(Jf)^s$), with $J$ realized by the Galois automorphism $\sigma_{-1}$; the leading $(0,3)$ accumulation $\sum_{k=0}^{s-1}\zeta_p^{-4k}=0$ for $s\ge2$, so that $Q_p$ is the subleading remainder (total cancellation at $s=2$, i.e. $Q_8=0$); the remainder relation in its $A_p$-form, $\sigma_{-1}(A_p)=\zeta_p^{-6}A_p$; and the closed form above.
  Verification: owner entry inspected (`EV-SRC-READ`). DZT checked the closed form against the Dyadic extractor at $p=12,16,20,24,40,44,60$ (source-reported). The owner certificate is DYAD-ART-Q403-CERT; not rerun by DZT. The v0.21 preparer re-inspected the tagged source identity and statement; no owner certificate or upstream derivation rerun.
- [RID: DYAD-ART-Q403-EXTRACT] :: exact in-field extractor `q4_03_cascade_extract.py` for the Case-V values $Q_p\in\mathbb{Q}(\zeta_p)$ ($p=8$–$64$, $4\mid p$): raw $R^{\rm raw}_{p,4}=\lambda^{-s}f_p^s-\mathrm{Id}$, $s=p/4$, charge-projected on $K^{\rm extra}_{p,4}$, $\chi(a,b)=(a-b-1)\bmod p$; calibration gates $p=8\to0$, $p=12\to-13+\tfrac{15\sqrt3}{2}$ :: Dyadic v6.4.24 §8 :: source of the Case-V values used for §6.3 and DZT-ALG-CASCADE-ROW :: dyadic map, $4\mid p$, $p=8$–$64$
  Source status: owner artifact `[ALG]`. Correspondence by content only: DZT cited the extractor with SHA-256 `ecdb805f…05eac2` and its horizon file with `14526cf1…7bec16`; the owner records no hash and neither file is in this repository, so no byte identity is claimed.
- [RID: DYAD-ART-Q403-CERT] :: certificate `q4_03_R_identity_certificate.py`, exits `CERTIFICATE PASS` :: Dyadic v6.4.24 §8 :: proof artifact of DYAD-THM-Q403-PHASELAW :: —
  Availability: not in this repository; not rerun by DZT.

---

## §8. Artifact and Script Registry {#sec-8-artifacts}

Recovered-file paths in this section, except expressly identified repository paths, are relative to `upload/dzt-recovery-20261116/received/originals/downloads/`.

- [RID: DZT-ART-VERIFY-0A] :: `dzt_open_0a_verify.py` :: computes $R_{(0,5)}(p)$ over the horizon sweep and the $p=12$ reduced field norm; reproduces imported $b=5$ survival on the tested horizon (ownership-safe wording) and norm $=\tfrac14$ :: `[ENG]` exit 0
  Files: [RECOVERED] two contents — `dzt_open_0a_verify (1).py` (= `dzt_open_0a_verify (2).py`), SHA-256 `3791b110b94fb7e6988c05109d963522f1fbc9e2907034945152d74ff7ba5c7e`, whose output wording matches this entry; and `dzt_open_0a_verify.py`, SHA-256 `989f6c2d858747bac66a97a7fe6eb6a7e135ddde040c57a936f881a7a9e62b52`, without the ownership-safe wording.
- [RID: DZT-ART-CHANNEL-AUDIT] :: `dzt_channel_audit.py` :: two-layer channel-state audit; certifies $b\le4$ $E_C=0$ structural-absence encoding (no resultant), distinct from $b=5$ $E_C=1$ cyclotomic survival; cascade row intentionally not computed :: `[ENG]` exit 0
  Files: [RECOVERED] `dzt_channel_audit.py`, SHA-256 `afcbed4f6ba7d6d00aef40d181789626fa44a6a9dd3b283ca5e171fa384c563c`.
- [RID: DZT-ART-CASCADE-AUDIT] :: `dzt_0b_audit.py` :: re-extracts $Q_p$ from the Dyadic engine, verifies the phase law and $M_p\in\mathbb{Q}(\zeta_p)^+$, computes field norms $p=12$–$28$ :: `[ENG]` exit 0
  Files: [RECOVERED] `dzt_0b_audit.py`, SHA-256 `b586c7c273469dd075164b245b485486ca08a33f514f11585c00ac940f8586f9`. It calls the Dyadic engine, which is not in this repository.
- [RID: DZT-ART-NORMLAW] :: `dzt_0b_normlaw.py` :: 7-point amplitude-norm computation ($p=12$–$36$); superseded as evidence by the 14-point transcription harness and, canonically, by the closed-form audit DZT-ART-CF-AUDIT :: `[ENG]` exit 0
  Files: [RECOVERED] `dzt_0b_normlaw.py`, SHA-256 `1b03da50a3bc02c7efd368d644970ec84f1c8255990ea6e31814a888c57f0fb4`.
- [RID: DZT-ART-CASEV-AUDIT] :: `dzt_casev_norm_audit.py` :: reusable 14-point transcription-based Case-V audit ($p=12$–$64$); **falsifies** support-on-2 at $p=40$ :: `[ENG]` exit 1 (falsifier fired, as designed)
  Files: [RECOVERED] two contents — `dzt_casev_norm_audit (1).py`, SHA-256 `22783fcd701dce5f4a8cf073f84db058e13604b55b1f5867e5653a32f54f0f16`, the 14-point audit this entry describes; and `dzt_casev_norm_audit.py`, SHA-256 `d48716c892d9c04804cdebd1bde79fb4cc6efff95d24f213634c932fc8279d9b`, an earlier, shorter horizon.
- [RID: DZT-ART-CF-AUDIT] :: `dzt_casev_norm_from_closed_form.py` :: transcription-free closed-form norm audit to $p=1000$ (249 points) from the Dyadic closed form (DYAD-THM-Q403-PHASELAW, §7); it reports $\sqrt{\lvert N_{\rm full}\rvert}$, so the sign of $N_+(M_p)$ is not part of its output; CSV `dzt_casev_norm_closed_form_p8_1000.csv` :: `[ENG]` (Dyadic-imported script, DZT-rerun)
  Files: [RECOVERED] two contents — `dzt_casev_norm_from_closed_form (2).py` (= `(3)`), SHA-256 `e38b5f7e0d809bc9333df91968ee741c89fecad5ea8fcd10fbfd3eecd65aa6ed`, which prints the required $q\equiv1\!\pmod4$ condition; and `dzt_casev_norm_from_closed_form.py` (= `(1)`), SHA-256 `4d3d3ca374d884377cf1ad5faa83fa218897c10dd69d9e119e076a73f7edb10e`, the uncorrected printed heuristic. CSV `dzt_casev_norm_closed_form_p8_1000.csv`, SHA-256 `d9dd7bd90bb9fd2340f6e5259129437db4850d5c057be0d5f527bbc78183555a`.
- [RID: DZT-ART-ANOMALY-RULE] :: `dzt_anomaly_rule_check.py` :: verifies the **corrected** anomaly rule ($p=8\ell^a$, $\ell^a\equiv1\!\pmod4$, numerator $\ell^2$) against the 249-row CSV :: `[ENG]` exit 0 (0 mismatches)
  Files: [RECOVERED] `dzt_anomaly_rule_check.py`, SHA-256 `cec06de0650a43f91f4c242403c6eb18af5a40915add5cdc2ff51611a4145b44`.

- [RID: DZT-ART-NORMLAW-CHECK] :: `evidence/dzt/norm_law_review/dzt_norm_law_review_check.py` (repository path) :: exact integer resultants for $12\le p\le4000$ checking every norm in the proof of DZT-THM-CASCADE-NORM-LAW and the law itself, $p=8$, the recovered CSV and the 14-point table; signed products for $p\le1000$; the LIT sign pattern for $p\le100000$ :: `[ENG]` exit 0
  Files: SHA-256 `566867bb541cd3f5cb4fb1aa11c43ddd4f9b9c0a1e5149697c35a805ac4cebb7`; output `check_output_4000_1000_100000.txt` (`2cc86b9e88f94aa0ca4133bbc961fa3a3f1ae0c1f760c981734ac699d0be188f`); six negative controls PASS (`negative_controls.py`). Run for the owner review on 19 November 2026; a finite check, not the proof.

- Sign-law supporting artifact (separate from DZT-ART-CF-AUDIT; artifact RID not assigned in this sign-only candidate) :: `evidence/dzt/sd001_review/sd001_clddztrev01_check.py` (repository path), SHA-256 `f4fcb062fab88bacbc5903f06b62b04b4f67801188a4f657a0cf07bc8600f8ed`; output `sd001_clddztrev01_check_output.txt`, SHA-256 `a38f2c6d7dbaf22eed1b68cedd35205c960a29358fe250c903f0cdd8f2598009`; command `python3 -I sd001_clddztrev01_check.py`. Reviewer CLDDZTREV01, 8 December 2026, #471: `[NUM]` signed conjugate-product checks (498 points, p≤2000), exact parity checks (p≤12000 and 146 larger values), interval lemmas to t=400 and three negative controls; exit 0 as reported. Evidence: `EV-BYTES`, `EV-SRC-READ`, `EV-NOT-RERUN` by the edition preparer. Finite corroboration, not the written all-p proof. See `records/dzt/DZT_SD001_SIGN_PROOF_REVIEW.md` §3.

- SD-008–010 finite corroboration (repository paths): `evidence/dzt/sd008_010_review/sd008_010_clddztrev01_check.py`, SHA-256 `fc40529249ecbe03e3b1e9aa10858b06e18f0340f3424e9226c8acba57f55e19`; output `evidence/dzt/sd008_010_review/sd008_010_clddztrev01_check_output.txt`, SHA-256 `2da9a6d8b6ec91f935720ec0364832e8476b1a82872ee96765321cbb8d63b46d`. Command from its directory: `python3 -I sd008_010_clddztrev01_check.py`; reviewer CLDDZTREV01 (#471) reports mpmath 1.4.1, exit 0. Numerical high-precision polynomials/denominators to p=160, powers up to 4, extremal checks to p=4000, field-degree checks to p=60; 60-digit trace sums to p=600 and exact rational trace formula consistency to p=20000, with negative controls. See `records/dzt/DZT_SD008_SD010_PROOF_REVIEW.md` §3. These finite checks support §6.3.1–6.3.3, not the general proof.
- SD-011/012 finite corroboration (repository paths): `evidence/dzt/sd011_012_review/sd011_012_clddztrev01_check.py`, SHA-256 `bcff314b1e13a0a5bd328102e65b4b4e756995da227cc150fdd477b7f42de985`; output `evidence/dzt/sd011_012_review/sd011_012_clddztrev01_check_output.txt`, SHA-256 `0c34dea1b57fb8ee61028e6348a9d8da1568680d9be83b1e759f3247c27ecfca`. Command from its directory: `python3 -I sd011_012_clddztrev01_check.py`; reviewer CLDDZTREV01 (#478) reports mpmath 1.4.1, exit 0. 40-digit moments at twelve p values to 5000 (k=1,2,3), negative control for second-term sign, exact field/orbit checks (784 pairs) and direct stabilizer conductor checks (5060 pairs). See `records/dzt/DZT_SD011_SD012_PROOF_REVIEW.md` §4; the earlier LIT tautological conductor subtest is not validation. No all-order or all-modulus certificate asserted.
  Both script/output pairs: `EV-BYTES`, `EV-HASH` (4/4 recomputed on exact retrieved bytes in LOG 00105), `EV-SRC-REPORTED` for the reviewer runs, `EV-NOT-RERUN` by the edition preparer. Finite corroboration, not proof artifacts replacing the written derivations; no new artifact RID allocated in this candidate.

The exit codes of the recovered files are source-reported and were not rerun; DZT-ART-NORMLAW-CHECK was run in the repository for the owner review.

---

## §9. Collaboration and Provenance {#sec-9-provenance}

**Contributors:** Mustafa (PI — founding ruling: cyclotomic/resultant primary, $p^{-s}$ demoted, Mahler reading held at `[HYP]`, title/prefix). Claude (math auditor / DZT editor / coder — two-field discipline, SG-DZT-7, field-norm computation, DZT-OPEN-0A first row). ChatGPT · Gemini · Grok (critique rounds: founding-object scoping, lookup-table guard SG-DZT-8, two-track split).
**Archive:** rtgtheory.org · Zenodo DOI 10.5281/zenodo.17568897 · repository rtg-resonance-2025.

| Insight | Provenance | Tag |
|---|---|---|
| Cyclotomic/resultant transform as native object (not $p^{-s}$) | Claude finding 1; PI ruling | `[DEF]` |
| $\mathbb{Q}(\sqrt3)\times\mathbb{Q}(\zeta_p)$ two-field discipline; SG-DZT-7 | Claude finding 2; critique reword | `[DEF]` |
| Field norm $=\tfrac14$ for the $p=12$ near-miss | Claude (verified) | `[ALG]` |
| Mahler interpretation held at `[HYP]` | PI correction | `[HYP]` |
| Lookup-table falsifiability guard | critique contribution | `[DEF]` |
| Two-track split (A primary, B1 formal, B2 deferred) | critique + Claude | `[DEF]` |
| Two-layer channel state $E_C(p)$ (structural vs cyclotomic zero) | critique ruling (v0.2) | `[DEF]` |
| Compositum ambient field $K_{C,p}=F_C\cdot\mathbb{Q}(\zeta_p)$ | critique ruling (v0.2) | `[DEF]` |
| Cascade polynomial extracted Dyadic-side first | critique ruling (v0.2) | `[DEF]` |
| Script ownership-wording patch (all-$p$ → Dyadic) | critique ruling (v0.2) | `[ENG]` |
| Cascade is Case V; transform is real-subfield norm in $\mathbb{Q}(\zeta_p)^+$ | Claude (v0.4, on Dyadic delivery) | `[DEF]` |
| Amplitude norm 2-power on $p=12$–$36$ (later seen as finite-horizon coincidence) | Claude (v0.4) | `[ALG]` `[scope: finite horizon]` |
| Support-on-2 / 2-power hypothesis **falsified** at $p=40$ ($5^2\cdot2^{-4}$) | Claude (v0.5, `dzt_casev_norm_audit.py`) | `[FAIL]` |
| Reusable 14-point Case-V audit harness | activity-note item; Claude (v0.5–0.6) | `[ENG]` |
| $p=40$ is the sole 2-power anomaly across 14 points (isolated outlier; superseded, Appendix B) | Claude (v0.6) | `[OBS]` |
| Dyadic closed form for the cascade; DZT-verified faithful | Dyadic stream (v0.7) | `[import-ref]` |
| Anomalies recur; $p=40$ not globally isolated (next $p=72$) | Claude (v0.7) | `[COR]` |
| Corrected anomaly rule: $p=8\ell^a$, $\ell^a\equiv1\!\pmod4$, numerator $\ell^2$ (249 pts) | Claude (v0.7) | `[ALG]` `[scope: finite horizon p≤1000]`; mechanism `[HYP]` (superseded, Appendix B) |
| Correction of imported note ($\equiv1\!\pmod4$ required; no denominator law) | Claude (v0.7) | `[COR]` |
| (R)-link closed upstream → factorization $Q_p=i\zeta_p^3M_p$ now all-$p$; norm object all-$p$ | Dyadic stream (v0.8) | factorization `[THM]` (Dyadic, DYAD-THM-Q403-PHASELAW); norm object all-$p$ `[ALG]` `[scope: object-level, all p=4s≥12]` (DZT, §6.3) |
| Object-vs-pattern discipline: anomaly law stays finite-horizon despite (R)-closure | Claude (v0.8) | `[DEF]` (scope rule) |
| All-$p$ amplitude-norm law $\lvert N_+(M_p)\rvert=\ell(p)^2/2^{d_p}$; the mod-4 gate is the order of $L^{s-2}$ | recovered DZT proof notes (odd support: `DZT_OPEN_0B_R_odd_support_proof_note.md`, SHA-256 `9ce5e99f012319d5cd5d095ed32261857e009d905ed8cf9cf3274f7b6355a30f`; denominator: `DZT_THM_CASCADE_DENOMINATOR_proof.md`, `2a8354ca43d9c33b443a4f8f5d8fdf03548304b39e22badf46aedd598c1b5e39`; both [RECOVERED]); LIT note `DZT_NORM_LAW_PROOF_NOTE.md` at rtg-lit `8e2fb5cb` (complete derivation; Claude, LIT co-owner); owner review (Claude) and independent review (ChatGPT, review `5983698371`); PI grade decision, 20 Nov 2026 (v0.19) | `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` |
| All-$p$ norm sign and signed law (DZT-THM-CASCADE-NORM-SIGN) | LIT arithmetic proof SD-001, GPTLITOWN05 (rtg-lit ea441298e51181bcc7697872f3134816e7259630); DZT proof review CLDDZTREV01 (#471; non-blind, model-family overlap disclosed); owner assessment GPTDZTOWN01 (#472, review 6246491727; same model family as proof author); PI direction for v0.20 preparation, 8 Dec 2026 | `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` |
| SD-008/009/010: integral scaling, field generation, exact trace | GPTLITOWN05 (internal LIT proofs); CLDDZTREV01 proof review #471 and owner-record review #475 (6246736901); GPTDZTOWN01 assessment, GPTDZTOWN02 candidate preparation; same-model-family overlaps/non-blind exposure disclosed in the cited records | `[THM]` (conditional, §6.3.1–6.3.3) |
| SD-011/012: fixed-order moments/profiles, conductor and field lattice | GPTLITOWN05; CLDDZTREV01 proof review #478 and owner-record review #487 (6255599581); GPTDZTOWN01 assessment, GPTDZTOWN02 candidate preparation; same-model-family overlap/non-blind exposure disclosed | `[THM]` (conditional, §6.3.4–6.3.5) |
| $p=8$ real-subfield correction ($\mathbb{Q}(\zeta_8)^+=\mathbb{Q}(\sqrt2)$, $Q_8=0$) | Dyadic catch + Claude verify (v0.4) | `[ALG]` |
| Imported Dyadic phase law (DYAD-THM-Q403-PHASELAW); P1, reality and LEAD are its components, historical note labels without owner RIDs (owner Appendix F, `dyad-v6.4.24`) | Dyadic stream (v0.4) | `[THM]` (Dyadic, at `dyad-v6.4.24`) |

---

## Appendix A — Version History

### v0.21 — 12 December 2026 — DRAFT
Add five conditional arithmetic theorem RIDs: DZT-THM-CASCADE-INTEGRALITY, DZT-THM-CASCADE-FIELD-GENERATION, DZT-THM-CASCADE-FIELD-TRACE, DZT-THM-CASCADE-GALOIS-MOMENTS, DZT-THM-CASCADE-FIELD-CONDUCTOR. Include explicitly dependent polynomial/trace corollaries and scoped supporting evidence. Reason: reviewed SD-008–012 proofs, authorized for draft preparation in LOG 00106. No change to prior norm theorems, OPENs, guards, maturity, or pins; no compaction. Predecessor: `dzt-v0.20`. Draft record: `records/dzt/DZT_v0_21_RELEASE_RECORD.md`.

### v0.20 — 8 December 2026 — adopted 8 December 2026
Add DZT-THM-CASCADE-NORM-SIGN, `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]`, and the signed-law corollary to the unchanged magnitude theorem; distinguish the signed result from unsigned finite audits. No other RID/grade, scope, maturity, pin or OPEN change. Reason: reviewed SD-001 parity proof. Predecessor: `dzt-v0.19`. Record: `records/dzt/DZT_v0_20_RELEASE_RECORD.md`.

### v0.19 — 20 November 2026 — adopted 20 November 2026
The all-$p$ amplitude-norm law enters as DZT-THM-CASCADE-NORM-LAW, `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]`, after the owner review `records/dzt/DZT_NORM_LAW_OWNER_REVIEW.md` and the PI's decisions of 20 November 2026 on its grade, RID and entry by edition; it closes DZT-OPEN-NORM-LAW (DZT-OPEN-0B-R). The `[HYP]` mechanism of the mod-4 gate is retired (Appendix B). The review check is registered as DZT-ART-NORMLAW-CHECK. No other claim or grade changes; the sign of $N_+(M_p)$ stays outside the theorem. Record: `records/dzt/DZT_v0_19_RELEASE_RECORD.md`.

### v0.18 — 18 November 2026 — adopted 19 November 2026
Corrections and synchronization edition after the reactivation triage (`records/dzt/DZT_REACTIVATION_TRIAGE.md`), with the Methodology v1.4 migration as a second build stage; no new scientific claim and no grade raised. The tabulated amplitude norms are stated as $\lvert N_+(M_p)\rvert$, and $M_p$ is defined as $Q_p/(i\zeta_p^3)$ with its sign not asserted; the validation table and the anomaly set are scoped together; the Import Ledger is repinned to `dyad-v6.4.24` per its Appendix F; compound grade tokens are unpacked; §8 cites the recovered script files by path and hash with their evidence states; §1 keeps readouts and pointers. Companion pins: `programme-v1.4`, `dyad-v6.4.24`, `az-v0.10`, `ofn-v0.12`, `methodology-v1.4`. Corrections: Appendix B. Record: `records/dzt/DZT_v0_18_RELEASE_RECORD.md`.

### v0.9–v0.17 — not part of this lineage
DZT editions v0.9–v0.17 (June 2026) have no adoption record. Their files were received on 16 November 2026 and are listed with hashes in the v0.18 release record; their content enters this lineage only through the corrections of v0.18 and the owner review of v0.19.

### v0.1–v0.8 — June 2026
From the founding charter (v0.1) to the integration of the Dyadic all-$p$ phase law (v0.8). Full entries: Appendix A of `dzt-v0.8`.

## Appendix B — Retired and Rejected Claims

`[RETRACTED | RID: DZT-RETRACT-MAHLER-RESULT]` Earlier draft phrasing called the $p=12$ near-miss a "small-Mahler-measure signature" in `[RESULT]` voice. Reason: the norm computation is exact `[ALG]` but the *mechanism* identification is not earned at v0.1. Replaced by: DZT-HYP-MAHLER-NEARMISS `[HYP]` (§6.3). Version: v0.1.

---

`[FAIL | RID: DZT-HYP-MAHLER-NEARMISS]` **Support-on-2 / pure-2-power amplitude-norm hypothesis — falsified (v0.5).** Stated (v0.4): for all $4\mid p$, $N_{\mathbb{Q}(\zeta_p)^+/\mathbb{Q}}(M_p)$ is a pure power of 2 / the cascade amplitude is supported only on the prime above 2. Held over $p=12$–$36$ (7 points) and $p=44,48,52$. **Counterexample $p=40$:** $N_+(M_{40})=\tfrac{25}{16}=5^2\cdot2^{-4}$ (odd prime 5, squared; also the unique point with $N_+>1$), confirmed against a fresh Dyadic-engine extraction. Cause of the earlier impression: the initial horizon happened to be all-2-power. What survives: the norm is rational; the Dyadic factorization $Q_p=i\zeta_p^3M_p$ holds (incl. $p=40$); the cascade reproduction is intact. The per-point computation is retained as DZT-ALG-CASCADE-NORM with the exception flagged. No structure inferred from the single anomaly. Version: v0.5.

---

`[SUPERSEDED]` Original (DZT-ALG-CASCADE-NORM and the §1 readout, `dzt-v0.8` §1 and §6.3): the tabulated values were headed $N_+(M_p)$, and $M_p$ was written as $\lvert Q_p\rvert$. Reason: the values are absolute values — the closed-form audit computes $\sqrt{\lvert N_{\rm full}\rvert}$ and the sign of $N_+(M_p)$ is not determined by DZT — and $M_p$ is defined as $Q_p/(i\zeta_p^3)$, a real number whose sign is not asserted. Replacement: §6.3, DZT-ALG-CASCADE-NORM, stated for $\lvert N_+(M_p)\rvert$; the values are unchanged. The same holds for the values in the `[FAIL]` record of DZT-HYP-MAHLER-NEARMISS above, which is kept as worded at `dzt-v0.8`: they are $\lvert N_+\rvert$ values, and its "unique point with $N_+>1$" refers to the points that record names ($p=12$–$52$, 11 points). Recorded in: v0.18.

---

`[SUPERSEDED]` Original (`dzt-v0.8` §6.3, an `[OBS]` of v0.6): "$p=40$ is the sole anomaly across 14 points", an isolated exception. Reason: true only for $p\le64$; the closed-form audit to $p\le1000$ finds 20 anomaly points (the next after $p=40$ is $p=72$), as the v0.7 `[COR]` recorded. Replacement: §6.3, DZT-ALG-CASCADE-ANOMALY-SET. Recorded in: v0.7 (as a `[COR]` in §6.3); moved here in v0.18.

---

`[SUPERSEDED]` **DZT19-C01** (administrative correction key; the statement had no RID) Original (`dzt-v0.18` §2 and §6.3, `[HYP]`): "the $\equiv1\!\pmod4$ gate is the reality of $\mathbb{Q}(\sqrt q)\subset\mathbb{Q}(\zeta_q)^+$ — for $q\equiv1$, $\sqrt q$ is real and $\ell$ enters $N_+$; for $q\equiv3$, only $\sqrt{-q}$ (imaginary) lies in $\mathbb{Q}(\zeta_q)$". Reason: the proof of DZT-THM-CASCADE-NORM-LAW locates the gate in the order of $L^{s-2}$ ($q$ when $q\equiv1\!\pmod4$, $2q$ when $q\equiv3$); no quadratic subfield enters. The reading cannot be the reason at $q=9$: $p=72$ is an anomaly ($\lvert N_+\rvert=9/64$) while $\sqrt9$ is rational and $\mathbb{Q}(\zeta_9)^+$ is cubic; the same holds for every $q=\ell^{2b}$. Replacement: §6.3, DZT-THM-CASCADE-NORM-LAW, proof step (iv). Recorded in: v0.19.

*END OF DOCUMENT — RTG_DYADIC_ARITHMETIC_RESONANCE_TRANSFORM_DSN_v0.21*
