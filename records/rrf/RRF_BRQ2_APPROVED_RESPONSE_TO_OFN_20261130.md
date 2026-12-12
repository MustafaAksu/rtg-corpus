# RRF — PI-approved scoped BR-Q2 response to OFN

**Date:** 30 November 2026.
**Status:** PI-APPROVED SCOPED SCIENTIFIC ANSWER / NONCANONICAL research and receiver disposition record. The answer is approved at the stated finite-register mathematical scope; it is not an adopted DSN edition, registered RID, physical model, or a change to any OPEN module. Governing working standard: rrf-v0.9.
**PI decision (verbatim):** “BR-Q2'nin uzlaştırılmış bilimsel cevabını onaylıyorum.” In the RRF co-owner conversation, 30 November 2026, following the integration of #427, #414 and #433. Recorded at [PR #433 comment 7283731596](https://github.com/MustafaAksu/rtg-corpus/pull/433#issuecomment-7283731596).
**Co-owner basis:** ChatGPT preparation #414 and Claude independent derivation #410, with reconciliation #433 ACCEPT P1–P5, including COR-RRF-BRQ2-1/2. This response is prepared from the PI-approved joint answer; its delivery wording and queue changes still receive scoped co-owner readback. No additional Claude signature or OFN receipt is inferred.

## 1. Identity and exact scope

| Source | Immutable reference and reading extent |
|---|---|
| OFN question | pipes/RRF/20261104-OFN-binary-recognition-sign-typing.md, original blob 9586e2293187db961287d11f456118e5671316f6; complete payload |
| OFN register model | records/ofn/NODE_BINARY_RECOGNITION_WRAPUP.md, blob c34b0921fcbccc186ea4e4149562ab98a8337bc0, SHA-256 2e120b9b300b3f13ff9269835a1e999cceaed5001239d551385dc04f2544d107; §2, §3B–C, §6 COR-BR-10/11/18/20, §7 BR-Q2/5/6 (targeted reread of question/corrections; model definitions as verified in #414) |
| RRF standard | rrf-v0.9, tagged commit 0d79defef39d8fa87ba3c84bf5d13b6d55739615; SHA-256 28c9c101c715b402b5ed60eeab8bfa2c7e5e637fef3cd2b00961dfa60553075d; §§4.1–4.2a, 4.3 (targeted full blocks), §§6.5/7.3 closure/registration scope as adopted |
| Owner guards | ofn-v0.13 SG-OFN-PRESENTATION and OPEN-OFN-7; recog-v0.3.27 SG-R14 (track and comparison typing), R6/BR-Q1 event obligation; dyad-v6.4.24 §6.14 DYAD-THM-PRIM-CTR (targeted theorem statement and domain); source identities and prior adoption-record checks in #414 §1 |
| Preparatory proof | records/rrf/RRF_BRQ2_CHATGPT_DERIVATION_RECONCILIATION_20261126.md at 836cd7e7f7517e1281e503865a376c8e6c969049 (blob 54f77fade7388d965d6e272ee8db812c274228de), P1–P5 and §§6–7 read in full; merged #414 at a2fe5a7c9e79aef1b2123ea93fc2faf71544c29d |
| Independent derivation | records/rrf/RRF_BRQ2_CLAUDE_INDEPENDENT_DERIVATION_20261126.md at 856004b3d00cf41ae5c46816134e85737b7a117d (blob 8bc59453f76ef118d3c786d9b6b1fb558a70a634); #410, retained with corrections below |
| Accepted reconciliation | records/rrf/RRF_BRQ2_RECONCILIATION_CLAUDE_REVIEW_20261130.md at 4c7c7a16ec0300c9cd6ca69493aacf453e072f32 (blob b47e0c366270df2ade3f48060f2ff5bb8550ecad), full text; reviewer decision 6113128299; merged #433 at b5adec15796c0b3debb48f1fb8710d4321531432 |

The original studies and evidence remain immutable. No fresh owner proof audit is claimed in this response pass. All results below are relative to the stipulated finite model, not to an independently selected physical carrier.

## 2. Answer to the three parts of BR-Q2

### 2.1 Type and role — P1 [ALG]

For fixed integer \(n\ge1\), let
\[
 X_n=\{0,1\}^n,\qquad
 F_n(x_0,\dots,x_{n-1})=(1-x_{n-1},x_0,\dots,x_{n-2}),
 \qquad C_n=F_n^n .
\]
Set \(\pi_n(X)=\sum_j x_j\bmod2\), \(r_n(X)=(-1)^{\pi_n(X)}\), \(\lambda=e^{i\pi/n}\), and \(P_X(t)=\sum_j x_jt^j\). The spectral coordinate is \(Z_n(X)=1-(1-\lambda)P_X(\lambda)\). In this model \(F_n^{2n}=1\), \(Z_nF_n=\lambda Z_n\), \(Z_nC_n=-Z_n\).

The sign is a single-state character-typed observable for the declared \(\mathbb Z_{2n}\) action:
\[
 r_n(F_n^a X)=\chi(a)r_n(X),\qquad \chi(a)=(-1)^a,\qquad
 r_n(C_n X)=(-1)^n r_n(X).
\]
Its typed covariance defect is zero for this action (the proposed type name is \(\tau_\chi\)). It is not a two-state comparator by itself. At odd \(n\) the reciprocal equation under complement fails since \(r^{-1}=r\). At even \(n\) that equation holds trivially under complement, but does not identify the character type with the semantic reciprocal law of RRF §4.1. The full step action is not inversion on \(\{\pm1\}\). COR-BR-10 remains operative.

### 2.2 Comparison and common reference — P2 [ALG]

Define \(P(X,Y)=r_n(X)r_n(Y)\) and \(\Gamma(X,Y)=\overline{Z_n(X)}Z_n(Y)\), for a pair of registers of the same declared length.
\[
 P(F_n^aX,F_n^bY)=(-1)^{a+b}P(X,Y),\qquad
 \Gamma(F_n^aX,F_n^bY)=\lambda^{b-a}\Gamma(X,Y).
\]
The maximal invariant subgroup of these pair actions is exactly
\[
 H_n=\{(a,b)\in\mathbb Z_{2n}^2:a\equiv b\pmod2\}.
\]
It has index two; \(P\) is never zero. Thus a common-reference contract must supply equality of step parities for invariant comparison, not equality of step counts. A known relative parity permits covariant comparison outside \(H_n\). Shared complement is always allowed; a one-sided complement preserves the product iff \(n\) is even (COR-BR-18). The product tests equality of parities and satisfies \(P(X,Y)P(Y,V)=P(X,V)\) on the same register model.

This is a mathematical admissibility rule, not a physical synchronization mechanism. The physical common-reference carrier and clock interpretation remain OFN's BR-Q5 and OPEN-OFN-7; an actual recognition event remains RECOG's BR-Q1/R6. No physical event follows from the readable sign or product.

### 2.3 Bridge and information preservation — P3/P4/P5

Let \(X_n^\times=\{X:Z_n(X)\ne0\}\) and \(u(X)=Z_n(X)/|Z_n(X)|\) on this sector.

**P3 [ALG]:** \(c(X)=r_n(X)u(X)^{-n}\) is constant along each \(F_n\)-orbit, with \(|c|=1\). On \(X_n^\times\times X_n^\times\),
\[
 P(X,Y)=\overline{c(X)}c(Y)
       \left(\frac{\Gamma(X,Y)}{|\Gamma(X,Y)|}\right)^n .
\]
The correction factor is one for pairs on the same orbit or with equal labels.

**P3 [THM]:** The simple global identity \(P=(\Gamma/|\Gamma|)^n\) holds on all of that nonzero pair sector if and only if \(n\in\{1,2,3,4\}\). The proof in #414 §3 covers all lengths: finite orbit structure for the four small cases, and the singleton \(Z=1-e^{2i\theta}+e^{3i\theta}\), \(\theta=\pi/n\), with opposite sign at \(n=5\) and \(0<\arg Z<\theta\) at \(n>5\). This classifies the stated power formula, **not all possible nonlinear decoders of normalized phase or its power**. No assertion is made for division by a zero \(\Gamma\).

**P4 [THM]:** For fixed \(n\), a function of the full exact algebraic \(\Gamma\) recovering \(P\) exists on the attained nonzero pair image iff
\[
 n=2^a\ (a\in\mathbb Z_{\ge0})\quad\text{or}\quad n=3 .
\]
On the full cube \(X_n\times X_n\), allowing zero fibres, existence is equivalent to \(n=2^a\), \(a\ge0\). In particular the \(n=3\) positive case is nonzero-only. Exact value means exact complex algebraic information, not finite-precision phase or a physical measurement.

For \(n=1\), \(\Gamma=P\). For \(n=2^a,\ a\ge1\), the map \(\lambda\mapsto1+\epsilon\) to \(\mathbb F_2[\epsilon]/(\epsilon^2)\) annihilates \(t^n+1\), intertwines conjugation with the identity, and sends \(Z_n\) to \(1+\epsilon\pi_n\). For the unique reduced integer polynomial \(G(t)\) representing \(\Gamma\) modulo \(t^n+1\),
\[
 D_n(\Gamma)=(-1)^{G'(1)\bmod2}.
\]
All \(Z_n\) are nonzero at dyadic lengths. Negative cases are exact: composite non-dyadic lengths have a nonzero equal-\(Z\) pair of opposite signs constructed using the alternating block polynomial; odd primes \(p\ge5\) have a Hermitian subset-product collision from \((1+\zeta)(1+\zeta^2)=1+\zeta+\zeta^2+\zeta^3\), \(\zeta=e^{2\pi i/p}\), with products of opposite signs. Every non-dyadic length also has a zero fibre containing opposite signs (a zero state and its successor). Full constructions and proofs: #414 §4, independently accepted in #433 §2.

**P5 [ALG]:** For the specific \(n=3\) linear hexagon observation, \(B(X)=(x_0-x_2,x_0+x_1-1)\) intertwines the register update with the DYAD linearization \(A\). With \(W=\rho+\omega\eta\), \(\omega=e^{2\pi i/3}\), the exact relation is \(Z=\lambda W(BX)\). On the unit hexagon \(r=-W^3\), so
\[
 P(X,Y)=\bigl(\overline{W(BX)}W(BY)\bigr)^3 .
\]
This is a linear-image identity, not an identification with the nonlinear registered W-track. The other two states map to zero and their signs cannot be recovered there.

**P5 [THM, conditional local consequence of DYAD-THM-PRIM-CTR]:** The unscaled hexagon has \(Q=1\), outside the cited local contraction domain. For a finite periodic register \(F^m=1\), a positive integer stride \(s\), and exact intertwining \(HF=T^sH\) with image in \(Q\le1/400\), the relation \(T^{6sm}H=H\) follows. DYAD v6.4.24 §6.14 gives \(0<Q(T^6x)\le Q(x)-Q(x)^2/2<Q(x)\) for \(0<Q\le1/400\). The six-step iterates stay in that domain, so a nonzero periodic image is impossible; the image must be the fixed null \(P_1\) there. This is the already scoped local obstruction in wrap-up §3B r2, not a new DYAD owner theorem, not a global no-go, and not an obstruction to an enlarged nonperiodic carrier or different clock/observation contract.

**Bridge verdict:** no transport to an existing registered DYAD comparator is established (RRF v0.9 §§4.1–4.2a; RECOG SG-R14). In particular \(C_{\rm pole}, C_W,C_z,C_W^{(h)},C^W_{\rm cov}\) retain their actual state/domain/action meanings. The algebraic shape of \(\Gamma\) alone does not provide any such transport. COR-BR-11 and COR-BR-20 remain operative.

## 3. Reconciliation, evidence and limits

COR-RRF-BRQ2-1 corrects the #410 R3 assertion that the orbit-label ratio must be information independent of \(\Gamma\). It is false in general: at every dyadic length exact \(\Gamma\) determines the product, and on the nonzero sector the ratio can be recovered as \(D_n(\Gamma)/(\Gamma/|\Gamma|)^n\). The correction to the phase formula is needed for unequal orbit labels; this is not a universal prohibition on other phase-only decoders. This wording keeps the approved P3 proof scope and does not add a stronger claim from the review shorthand.

COR-RRF-BRQ2-2 supersedes the finite-range R4 conclusions by the all-\(n\) P3/P4 theorems; the actual finite counts retain their original [NUM] scopes. The independent #410 record stays unchanged.

Evidence: #414 §§3–5 proofs, §7 exact SymPy 1.14.0 check; checker SHA-256 818c5c11bcb7b9a7d739e2cc190995afe2cb148b7a1f94e1d925c27d55a2f964 and output SHA-256 1c0c007c0512e7b246a2dc14647c5cb11d817039a24b194ebbffb0a04e80a132. Reviewer native rerun is byte-identical (review 6113128299). Reviewer independent stdlib checker evidence/rrf/scripts/rrf_brq2_reconciliation_checks.py and output evidence/rrf/brq2/rrf_brq2_reconciliation_checks_output.txt, immutable #433 head above: 11/11 PASS, including a corrupted decoder rejection. Coverage is exhaustive for the stated small dyadic tests, sampled at \(16,32\), constructive collision tests through composite \(n\le60\), odd primes through \(47\), zero-fibre tests through \(40\), phase boundary checks through \(200\). Unbounded claims rely on proofs, not extrapolation. #410 was independently derived before #414; #414 was not blind. Two independent exact implementations were compared. No rerun or new certificate in this delivery preparation. No physical validation, novelty claim or external literature import. LIT dependencies: none.

## 4. Receiver disposition and follow-through

**RRF disposition:** accept the scoped question and provide the approved answer above. The original OFN question is answered at RRF mathematical typing scope; closure of its RRF work-queue item does not close any scientific OPEN. The question's sender fields and body stay unchanged; the disposition points to this response and the immutable joint reconciliation. The proposed outgoing reply in pipes/OFN/20261130-RRF-brq2-approved-response.md is a separate open notice, for the OFN owner's own consideration. No OFN statement acceptance, receipt, physical gauge decision, adopted use or new source pin is inferred. Filing is not separate evidence of transmission; these are prepared in the review PR pending integration.

**Registry consequences (not applied):** a future PI-authorized successor may register \(\tau_\chi\) as a single-state type, \(H_n\) as a register-local comparison rule, and \(\Gamma\) as a register-local candidate comparator. These are not new native RRF profiles or existing registered DYAD tracks. P1–P5 remain local research labels, not registered RIDs. This approval does not authorize an edition change. RRF OPEN-A/B/E1/E2 remain ACTIVE. Carrier/clock, event, physical action and any successor registry registration remain separate owner/PI decisions. OPEN-A is the next research question after BR-Q2 closeout, not resolved here.

## 5. Queue integration check

Main checkpoint: b5adec15796c0b3debb48f1fb8710d4321531432. Current governing RRF v0.9 remains unchanged. Affected RRF and OFN inbox indexes reconstructed using the current pipe parser/render convention: original OFN 15 items/index verified byte-exact from actual payloads at the checkpoint; original RRF 10 items/index likewise verified. Proposed RRF state after integration: ten closed, zero open; OFN gains exactly one open response notice (16 items total), with all previous OFN entries unchanged. The new record, original-question state/disposition fields, new notice, two indexes and shared ENTRY/preparer lane are the only changed paths. Native full-repository pipe check and co-owner response readback required; no main merge or scientific/registry publication is performed here.
