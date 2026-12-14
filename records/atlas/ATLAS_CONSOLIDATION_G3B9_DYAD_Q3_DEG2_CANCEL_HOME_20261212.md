# ATLAS G3-B9.11b.13 — DYAD q=3 degree-two cancellation

Status: SESSION / NONCANONICAL / DRAFT_UNAPPLIED / UNREVIEWED. Date: 2026-12-12. GPTATLASOWN08; CLAIM00227. Parent b2f4fe615a3f7f58a7fc3155b4e6f80eab4f53e7; frozen source 41f14723bd7dab301a1e2f541476e76eadadfa99. A-DYAD-01/16/24 scoped treatment, not closure.

## 1. Identity and scope

Exact inventory: 155 unique DYAD IDs; 34 distinct prior dispositions in 13 shards; exact ordered complement 121 before claim. Select only `DYAD-ALG-Q3-DEG2-CANCEL`. DYAD v6.4.24 L683, App. F L1483, App. G L1553; retain Atlas v0.15 D2.L2 L459 as sole registered home, ALG. AZ v0.10 L527 is reference-only at dyad-v6.4.24 (L6/33/74), not AZ ownership or a cross-branch import. Atlas L1365 is an abbreviated reference, not another home.

Retain D2.L2 L459 ALG as the sole registered home. State q=3, p=3s>3, primitive lambda, fixed-origin raw W_p eigenframe, normalized-by-linear-part strobe L_p^{-s} f_p^s - Id (not nonlinear normal form), D>=2. One-step (0,2) coefficient nonzero in the declared K_p map; degree-two accumulation vanishes because lambda^{-3} has order s, with no nonlinear cascade at degree two. No higher-degree, entire jet, full-return, or arbitrary-map reachability claim. Owner historical eigenframe lemma statement remains unrecovered; new elementary derivation is not recovery of that document. Located rtg_p_certs.py candidate is inspected not rerun and owner digest not recorded; do not infer historical byte identity or execution. AZ v0.10 §8 reference-only at dyad-v6.4.24; no new use edge or source repin. Separate Q403 and artifact dispositions pending.

## 2. New elementary session derivation

**Reachability.** Declared map rho'=rho-sin eta, eta'=eta+K(e^rho-1)-K sin eta, K=2-lambda-lambda^{-1}, W=rho+gamma eta, gamma=(lambda-1)/K. For p>=3, K>0, gamma!=0, gamma-gammabar!=0; gamma(1-lambda)=lambda, hence W'=lambda W+O(2) with fixed origin. rho=(gamma Wbar-gammabar W)/(gamma-gammabar). The only quadratic source in W' is gamma K rho^2/2; c02=(gamma K/2)*(gamma/(gamma-gammabar))^2 !=0. This verifies reachability for the stated map, not all maps.

**Degree-two accumulation.** For a fixed-origin raw diagonal eigenframe f(W,Wbar)=lambda W+f2+O(3), conjugate component linear term lambdabar Wbar, let C_n denote (0,2) coefficient of f^n. Quadratic substitutions into a quadratic term give degree >=3, so C_0=0, C_{n+1}=lambda C_n+c02 lambda^{-2n}. Thus C_s=c02 lambda^{s-1} sum_{k=0}^{s-1} lambda^{-3k}. Linear inverse output multiplication lambda^{-s} gives c02 lambda^{-1} times that sum; subtracting Id does not change degree two; D>=2 truncation is immaterial.

**General cancellation.** p=3s, s>=2, primitive lambda: lambda^{-3} has exact order s and is not one. Sum=0; at p=3,s=1 it is 1 and c02 !=0. This is the general proof for this slot; does not show vanishing of every degree-two slot, the full strobe jet, or higher-degree cascade terms. Full p-return B2 and q4 cubic have distinct scopes.

The argument distinguishes a nonzero raw one-step coefficient from zero accumulated coefficient, inverse linear part from nonlinear normalization, and subgroup step s from full period p. No additional higher-degree result is proved.

## 3. Executed exact finite controls and historical limits

BigInt polynomial division in Q[x]/Phi_p: normalized quadratic recurrence checked against geometric formula. Eleven positive cases p=6,9,...,36, s=p/3, all exactly zero; four out-of-scope controls (p,s)=(3,1),(6,1),(6,3),(9,2), all nonzero and formula-consistent. 15/15 PASS. Code and exact remainders in JSON. Repeated the same exact finite gates before preparing blobs. Not a full nonlinear composition or historical program replay. All-p conclusion follows from the proof, not finite tests.

Located `upload/corpus-originals-20261123/rtg_p_certs.py` (Git blob 996137eb20f84ade150841ade9b420b37165f550); owner L1246/1483 names DYAD-ART-P-CERTS, no digest recorded. Located script asserts degree-one diagonal coefficients (L80-85); constant absence follows from its builder, not a separate constant-term assertion. L167-172 degree-two branch replaces a full composition by 0/1 according to cyclotomic sum zero, relying on the degree-two no-cascade argument. Named q3 cases p6,9,12 only; other q4 cases not processed here. Historical lemma exact statement and original hash remain unverified. New argument does not reconstruct the historical text. No historical run, source authentication, original lemma recovery, or separate artifact disposition. DYAD/Atlas/AZ tag-to-frozen blob matches verified. Earlier B2 full-return reconciliation and Q403 cubic result remain distinct.

## 4. Disposition

DYAD 35/155, residual120 (29 claim/local,15 lifecycle,1 export,75 artifact). Inherited 439+1=440/725,285 residual (DYAD120,RECOG165), not a fresh global recount. Zero independent review/applied homes. G3-B OPEN_PARTIAL, G8 NOT_READY. Next bounded `DYAD-THM-Q403-PHASELAW` after exact inventory/claim checks. No science freeze change, source repin, new RID, pipe, owner adoption, merge, tag or publication.

Companion: `evidence/atlas/corpus_review_20261130/g3b9_dyad_q3_deg2_cancel_home_20261212.json`.
