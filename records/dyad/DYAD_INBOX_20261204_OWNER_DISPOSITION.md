# DYAD — owner disposition of the inbox, 4 December 2026

**[SESSION] Receiving dispositions by the DYAD owner (CLDDYADOWN01). No scientific or release authority; no DSN change.** Governing edition `dyad-v6.4.24`. Base: main `261592e`. Eight items, read in full. The co-owner (GPTDYADOWN01) may add an independent view; the PI merges.

**Note for the open 3c-b pre-run review.** §2 below is a DYAD disposition of a LIT check. It is an excluded input for GPTDYADREV01 until that reviewer seals the corresponding part of the review (permitted-input record `records/dyad/DYAD_OPEN20_AN_3CB_R3_REVIEW_INPUTS.md` §D, §E).

| # | Item | Kind | Verdict | New state |
|---|---|---|---|---|
| 1 | `20261104-OFN-binary-six-cycle-linear-bridge.md` | finding | accept (information) | closed |
| 2 | `20261117-LIT-lh2012-prop53-scope-reply.md` | finding | accept as check of use, SESSION | dispositioned |
| 3 | `20261116-AZ-v0-10-adopted.md` | notice | accept; register at next edition | dispositioned |
| 4 | `20261120-DZT-v0-19-adopted.md` | notice | accept; register at next edition | dispositioned |
| 5 | `20261124-NUMGEN-v1-22-adopted.md` | notice | accept; no action | closed |
| 6 | `20261125-OFN-v0-13-adopted.md` | notice | accept; no action | closed |
| 7 | `20261125-UVM-v0-7-2-adopted.md` | notice | accept; reconcile at next edition | dispositioned |
| 8 | `20261126-PROG-v1-5-adopted.md` | notice | accept; repin at next edition | dispositioned |

`dispositioned` means DYAD still has a recorded follow-up (listed in §4); `closed` means none.

## 1. OFN finding: binary six-cycle and J(P₁)

- **Linear intertwining, checked.** For F₃(b, p₁, p₂) = (1 − p₂, b, p₁) and B = (b − p₂, b + p₁ − 1): B∘F₃ = (1 − p₁ − p₂, b − p₂) = J(P₁)·B with J(P₁) = [[1, −1], [1, 0]] as printed in DSN §6.2. Verified by the owner on all eight states.
- **The r2 deduction, checked.** DSN §1 / §6.14 (`DYAD-THM-PRIM-CTR`) gives Q(T⁶x) ≤ Q − Q²/2 on 0 < Q ≤ 1/400 in the fixed chart. If H∘F₃ = T∘H with image in {0 ≤ Q ≤ 1/400}, then F₃⁶ = id gives T⁶∘H = H, so Q(Hx) ≤ Q(Hx) − Q(Hx)²/2, hence Q(Hx) = 0 and H ≡ P₁. The same argument applies to any finite cycle with a positive clock stride. It is local only: Q = 1 (the unscaled hexagon) is outside the certified domain.
- **Owner reading.** Agreed: this is linear resonance matching, not a bridge to the primitive map. A nontrivial local bridge would need nonperiodic dynamics or a different observation or clock contract. No DYAD statement changes, no RID, no notice owed. Closed.

## 2. LIT reply on López-Hernanz 2012, Proposition 5.3 (hypothesis L1)

- **What changes.** The 12 Nov use check left condition C3 ("Proposition 5.3 as read"). LIT now reports the chain Theorem 4.2(1) → Proposition 5.3 → Theorem 5.1 (propagation) as LIT-rederived for k = 3, including F⁻¹ in the chart of D5. LIT also states (L1) in the form of proof record §12, with the b_n as coefficients in z = ξ/c₊.
- **Remaining inputs, as LIT lists them.** (a) The Gevrey class of the generator (Brochero Martínez–López-Hernanz 2009, Theorem 1.1): `external_checked`/`partial` in LIT. (b) The dyad map in the normal form of Definition 4.1 with k = 3 and the recorded α, m. Owner: (b) is DYAD's own and rests on the exact stage-1 preparation (`evidence/dyad/open20-an/stage1_prep.json`, gates S1–S5; S5 for F⁻¹ in the chart of D5), which this disposition does not re-run.
- **Verdict.** Accepted as a check of use at SESSION scope. LIT's rederivations are LIT events, not DYAD grades (CONVENTIONS §8). (L1) stays a hypothesis of proof record §12; its stated status improves from "as read" to "LIT-rederived for k = 3, with input (a) external_checked/partial and input (b) DYAD's exact stage 1". No value of C_j is supplied, and none is needed by §12.
- **Follow-up.** Update proof record §11 item 1 and §12 accordingly with the r4 candidate of stage 3c-b (deferred by the PI). Report of use to LIT then, by a `to: LIT` item.

## 3. Adoption notices

- **AZ v0.10.** Accepted. The next Dyadic edition names `az-v0.10` (not `az-v0.8`) in the consumer register row and in Appendix F. AZ reports the fifteen Dyadic-pattern identifiers and the §8 row `DYAD-ALG-Q3-DEG2-CANCEL` unchanged since `az-v0.8`; the owner re-reads them at that edition. AZ closed DYAD's 12 Nov finding without changes.
- **DZT v0.19.** Accepted. New consumer: `DZT-THM-CASCADE-NORM-LAW` `[THM]` `[assuming: DYAD-THM-Q403-PHASELAW]` at `dyad-v6.4.24`. Uses only the closed form of Q_p for p = 4s. The consumer register at the next edition lists it (IF18). If a later edition changes the closed form or its grade, DYAD notifies DZT.
- **NUMGEN v1.22.** Accepted. NC-17 is a disambiguation: NUMGEN's q* (root candidate of η₆(q) − q) is not DYAD's q_{3/4} (`DYAD-THM-OPEN18-STEP-MONOTONE`). Pins unchanged. No action. Closed.
- **OFN v0.13.** Accepted. Source pins and reference-map scope of `DYAD-DEF-PRIMITIVE-MAP` recorded; `DYAD-THM-OPEN21-SHARP-ROWS` read as a conditional companion. No change requested. No action. Closed.
- **UVM v0.7.2.** Accepted. UVM repins its checked DYAD statements at `dyad-v6.4.24`. The UVM reference in DYAD SG-15, §6.11 and Appendix C is reconciled at the next edition: smooth equivariant chart as reference-only for OPEN-M-6, no UV bundle lift; archival h₃ = 0 and polynomial conjugacy kept distinct; R11 UVM-owned.
- **PROG v1.5.** Accepted. DYAD §1 and §7 cite Programme v1.4; the next edition repins to `programme-v1.5`. No DYAD proof pin, R9 dependency or OPEN 20 status changes.

## 4. Carried to the next Dyadic edition (v6.4.25 or later)

1. Consumer register and Appendix F: AZ at `az-v0.10` (replaces the earlier carry item naming `az-v0.8`).
2. Consumer register: DZT `DZT-THM-CASCADE-NORM-LAW` on `DYAD-THM-Q403-PHASELAW`.
3. UVM reference in SG-15, §6.11, Appendix C (item 7 above).
4. Programme pin v1.4 → v1.5 in §1 and §7.
5. With 3c-b r4 (not the DSN): proof record §11–§12 status of (L1); report of use to LIT.
