# ATLAS G3-B9.11b.14 — DYAD Q403 phase-law home

Status: SESSION / NONCANONICAL / DRAFT_UNAPPLIED / UNREVIEWED. Date: 2026-12-12. GPTATLASOWN08; CLAIM00229. Parent 3a9e03a739473e5b41653b4e8d7308e549121fe2; frozen source 41f14723bd7dab301a1e2f541476e76eadadfa99. Scoped A-DYAD-01/16/17/18/20/24 treatment, not closure.

## 1. Identity and scope

Exact inventory: 155 unique DYAD IDs; 35 distinct prior dispositions in 14 shards; exact ordered complement 120. Select only `DYAD-THM-Q403-PHASELAW`. DYAD v6.4.24 L689–695, App. F L1520 and App. G L1590. Keep Atlas v0.15 D2.L2 L449 as sole registered THM home.

Retain sole D2.L2 L449 THM for the raw W_p subgroup coefficient q=4, p=4s, s>=2 with principal primitive root L=exp(2*pi*i/p), I=L^s=i. Inverse linear part is not a nonlinear normalizer. Preserve three paths, direct cubic cancellation and ordered quadratic pairs, denominator guard, real-subfield conjugation and p=8 zero/undefined phase. The named embedding has M_p>0 for p>=12, hence actual argument pi/2+6*pi/p; not a claim about all embeddings or sign of N_+(M_p). The exact amplitude and large-p expansion are already A-DYAD-17/FC-DYAD-31 SESSION deductions; preserve as proposed referral, not owner closure. Retain NUMGEN .18 actual boundary import (DYAD §7.0 summary .22 not a repin), DZT .24 conditional norm and AZ .24 reference-only, PROG IF12 and RECOG p8 distinct scope. Qualify Atlas L450 blanket absence using located candidate paths and intake identity levels, without artifact disposition, historical replay or source repin.

## 2. New exact session derivation

**Frame.** K=2-L-L^-1, gamma=(L-1)/K=-L/(L-1), gammabar=1/(L-1). W=rho+gamma eta; rho=(W+L Wbar)/(L+1). For h=L^{-1}f (inverse diagonal linear map), u=h^W_02=L(L-1)/(2(L+1)^2), v=h^W_11=(L-1)/(L+1)^2, w=h^Wbar_02=-L*u. These follow from the sole quadratic term K*rho^2/2 of eta' and the fixed origin. Script verifies them symbolically.

**Degree-three paths.** For H_j=L^{-j}h L^j, order-three part of H_{s-1}...H_0 is sum_j H_{j,3}+sum_{j<k} DH_{k,2} H_{j,2}. Degree and component counting for W_(0,3): one direct cubic W03 (charge -4), two ordered quadratic pairs (outer W02 wrt Wbar times inner Wbar02, charges inner -1/outer -3; outer W11 wrt W times inner W02, charges inner -3/outer -1). Other derivatives or insertions cannot produce this monomial at degree 3. S_-4=0 since L^-4 order s>=2. S_-1=(1+I)L/(L-1), S_-3=(1-I)L^3/(L^3-1) when I^2=-1, I=L^s. Ordered sums are S_-3*L/(L-1) and S_-1*L^3/(L^3-1). Then Q=2*u*w*S_-3*L/(L-1)+v*u*S_-1*L^3/(L^3-1), exactly the owner expression. All divisions safe for p>=8. This is a new bounded session derivation of the already-adopted result; no historical proof recovery.

**Phase and positivity.** Symbolic sigma(Q)+L^-6 Q=0 under L->L^-1,I->-I. Hence M=Q/(i L^3) real in Q(L)^+. With theta=2*pi/p, numerator factor (i-1)L^2+i+1=2i L(cos(theta)-sin(theta)), (L+1)^4=16 L^2 cos(theta/2)^4, L^2+L+1=L(1+2cos(theta)). M=(cos(theta)-sin(theta))/(4(1+cos(theta))^2(1+2cos(theta)). At p=8 theta=pi/4 zero; at p>=12 theta<=pi/6 positive. Q12=-M12=-13+15sqrt(3)/2. No sign of field norm follows from this one embedding.

**Large-p amplitude.** Reverified prior A-DYAD-17/FC-DYAD-31 at audit L356-372: M(theta)=1/48-theta/48+theta^2/144-theta^3/72+O(theta^4). Thus |Q_p|=1/48-pi/(24p)+pi^2/(36p^2)-pi^3/(9p^3)+O(p^-4) on 4|p as p tends to infinity. Limit 1/48. Owner frontier L222 and Atlas L554 remain unchanged; propose owner disposition of exact large-p target, no novelty/closure claim. This rechecks a prior audit result and is not an assertion of novelty. A-DYAD-17/FC-DYAD-31 DRAFT_REFERRAL_NOT_SENT. No claimed owner closure or change to DZT absolute norm.

## 3. Exact execution and custody

Executed new local Python/SymPy 1.14.0 script `evidence/atlas/corpus_review_20261130/g3b9_dyad_q403_session_check_20261212.py`, exit 0, SHA256 655e5f3f4ed656fe95156a23b304c8cb7ee66d4e101a1c471a9c9936912e39f5, Git blob 5624f15a9e2025b14621438246b379e64749d5e8 matches the local executed bytes. Symbolic frame/three-path closed-form/conjugation, p12/p8 and exact series checks PASS; full degree-three composition in Q[x]/Phi_p for p=8,12,...,52 matches closed form 12/12 (zero iff p8 in tested set; p12 exact anchor). Code and printed remainders recorded; finite checks do not prove all-p identity. New calculation, not historical certificate replay or independent receiving acceptance.

Located historical candidates in frozen upload tree (not rerun):
- `upload/corpus-originals-20261123/q4_03_R_identity_certificate.py`, blob 94380df14673713a1cd75d3b9e60775911844a02; intake name-only, no recorded owner hash. Closed-form comparison printed, not explicitly exit-gated; conjugation gates do exit on failure. Horizon output numeric, not an in-field extractor equality check.
- `upload/corpus-originals-20261123/q4_03_cascade_extract.py`, blob 2ba9ee8dfc516649a64b2f56dedc784be86ad282; intake name + short-digest match to DZT ecdb805f…05eac2. Located CLI exact per-p composition but no explicit p8/p12 calibration asserts or family validation despite docstring. Historical horizon file identity remains unestablished. Intake L274–275 (blob 9a21e42c7a118c421264bdc70f0ecf2ec803b88f); no fresh original SHA256 authentication. Preserve separate artifact dispositions; correct blanket absence later via scoped anchored operation.

## 4. Receiver pins and limits

DZT v0.19 L213–218,252–257: actual DYAD .24 assumption of absolute norm theorem; principal M positive does not determine norm sign across conjugate embeddings. DZT finite checks source-reported, not rerun. NUMGEN v1.22 L1517–1525,2759/2804: actual .18 boundary closure import, later .24 synchronization context; DYAD summary .22 not authority to repin. AZ v0.10 L519 reference-only at .24. PROG v1.5 IF12 confirms .18 Q403 and separate .22 L-PHASE pin. RECOG v0.3.27 L328 explicitly excludes inference from Q8=0 to cubic radial return zero. No new use edge or owner disposition inferred. DYAD/Atlas/DZT/NUMGEN/AZ tag-to-frozen Git blob matches verified. Exact loci in JSON.

## 5. Disposition

DYAD 36/155, residual119 (28 claim/local,15 lifecycle,1 export,75 artifact). Inherited 440+1=441/725,284 remain (DYAD119,RECOG165), not a fresh global recount. Zero independent review/applied homes. G3-B OPEN_PARTIAL, G8 NOT_READY. Next bounded `DYAD-ALG-PROTECTION-MATRIX` after exact inventory/claim checks. No science freeze change, source repin, new RID, pipe, owner adoption, merge, tag or publication.

Companion: `evidence/atlas/corpus_review_20261130/g3b9_dyad_q403_phaselaw_home_20261212.json`.
