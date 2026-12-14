# G3-B9.11b.24 — DYAD-ALG-NF6-DEG10

[SESSION] DRAFT_UNAPPLIED · 2026-12-13 · GPTATLASOWN09 · CLAIM00255  
Parent b572d03070c1344110a8928c62c2bc43499f2415 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L367. Name the naive sign action on the fixed degree-six additive chart. Include the one-return ratio consequence on z≠0 and guard against pointwise, higher-iterate and primitive-symmetry extrapolation.

[ALG] DYAD v6.4.24 §6.14 L808–810. Write ξ=i√3. The delivered chart h is the fixed 23-term additive NF6 polynomial with zero resonant nonlinear coefficients. For B=h⁻¹∘F_W∘h use the real analytic inverse germ from NF-INV. The action tested here is z↦−z in that chart.

## Two exact calculations

1. Python uses the hash-checked historical Q(ξ) kernel and the h,J tables in the P2-B v2 certificate. Expand the one-step map through degree ten, compose six times, and check the one-step and return tables through nine against the certificate. Starting with g=id, subtract the degree-k residual of h∘g−id for k=2,…,10. Since Dh(0)=I this removes exactly that order. Both inverse compositions equal id through ten. Compute B=g∘F_W∘h and check h∘B=F_W∘h at the same order. Cutting g at six fails this comparison with B.
2. Node uses BigInt triples, rebuilds h through six by the one-step homological equation, then solves h∘B=F_W∘h directly. Starting at B=id, add the degree-k part of F_W∘h−h∘B successively through ten. No inverse coefficients or certificate tables are read in this route.

The sparse jets agree on all 26 nonzero coefficients and their support. Python passed 23/23 checks. The degree-six truncation equals J. Even parts of degrees 2,4,6,8 vanish. Degree ten has the ten nonzero entries below. No historical table was inferred from the written witness alone.

## Degree-ten homogeneous part E

For zᵃ z̄ᵇ the coefficient is u+vξ.

| a | b | u | v |
|---:|---:|---:|---:|
| 0 | 10 | 0 | 0 |
| 1 | 9 | 20319857/11287019520 | 3187097/4232632320 |
| 2 | 8 | -6984071/537477120 | -1773829/161243136 |
| 3 | 7 | -2536297/80621568 | 90151063/1209323520 |
| 4 | 6 | 1230991/1612431360 | -1806425/967458816 |
| 5 | 5 | -6113/839808 | -3152683/403107840 |
| 6 | 4 | 7183069/403107840 | -10634071/2418647040 |
| 7 | 3 | -6153701/403107840 | -15764263/1209323520 |
| 8 | 2 | -639245/53747712 | 50022817/806215680 |
| 9 | 1 | 4037699/806215680 | 878309/241864704 |
| 10 | 0 | -751519/4514807808 | 201763/2116316160 |

[ALG] The (5,5) entry matches the registered witness. Analyticity and parity give B(−z)+B(z)=2E(z)+O(|z|¹²). In particular B fails oddness as a germ.

[ALG] [SESSION] The missing (0,10) term makes E divisible by z in the polynomial ring. For χ₁(z)=B(z)/z on the punctured disk,

χ₁(−z)−χ₁(z)=−2E(z)/z+O(|z|¹¹).

The degree-nine coefficient at (4,5) is 6113/419904 + (3152683/201553920)ξ. This gives the leading homogeneous polynomial without an explicit remainder constant. It provides no pointwise nonvanishing claim, uniform lower bound or assertion about χₘ for m≥2. The odd formal normal form, J, NF-REM, PRIM-CTR and possible other involutions are unaffected.

## Receiver and custody

RRF v0.8.4 L193–203 is the DYAD reference. Frozen RRF v0.9 L176–186 retains the witness and scope, updates custody at L184 and preserves the historical DYAD v6.4.12 proof pin. Keep both references. VF-1 leaves the one-return ceilings 200|z|⁶ and 60|z|⁶ on the respective punctured disks 1/20 and 1/40 unchanged. RECOG v0.3.27 L349,1072,1149 uses VF-1 descriptively. The convention-only RRF import does not turn the witness into an R9 premise or resolve C1 harmonic content. Atlas L743 and L796 remain references.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_nf6_deg10_session_check_20261213.py` and `node evidence/atlas/corpus_review_20261130/g3b9_dyad_nf6_deg10_session_check_20261213.js` from the repository root. Compare the Python normalized_jet object with the Node output as JSON dictionaries. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_nf6_deg10_home_20261213.json` for the full jet, leading ratio polynomial and source excerpts.

Same-session cross-check with two arithmetic implementations. No independent receiving verdict. Written note, kernel, ZIP and internal certificate hashes verified. PRR_RRF_REVIEW_v1.zip remains UNVERIFIED here. No reclassification of the historical RRF review, new RID, artifact disposition, owner edit, source repin or original-finding closure.

[OPEN] DYAD 46/155 draft dispositions, 109 remaining (19 claim/local, 15 lifecycle, 75 artifacts). Inherited 450 + 1 = 451/725 including three UNVERIFIED cases. Remaining 274 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-ALG-OPEN3-LEADING.
