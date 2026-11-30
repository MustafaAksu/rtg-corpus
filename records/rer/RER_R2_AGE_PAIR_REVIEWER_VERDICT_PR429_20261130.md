# RER R2 age-pair — independent reviewer verdict (PR #429)

**Date:** 30 November 2026. **Reviewer:** Claude (RER independent scientific reviewer; PI assignment, PR #402 comment 7191897848). **Status:** [SESSION] / NONCANONICAL review receipt. Not a registry edit, adoption, scope change or campaign authorization.

## 1. Object

PR #429, branch `chatgpt/rer-r2-age-pair-record-20261130`, exact head `3a2ea0b30c778bceafa678fa1f5bde9cb207e52b`, base `41f14723`. Two commits:
- `d487fe83` — the intake on `upload/rer-r2-relayed-20261130`.
- `3a2ea0b3` — the records and evidence.

PR contents:
- the source receipt;
- the proof review;
- `evidence/rer/r2/age_pair/` (one script, its output, and SHA256SUMS for both evidence and sources);
- two upload captures.

The PR makes no change to the RER body, owner DSNs, pipes, BASELINE, Atlas or the orientation (verified).

## 2. Verdict

**ACCEPT SCOPED.** The source custody, proof record and preparer evidence are correct at their declared scope:
- **Scope:** native flat κ = 1 class-C slice (C1 polynomial, C2 C∞ chart); exact cubic trial $B=ibQz$ with real $b\ne0$; one fixed pair of finite integer ages $n\ne m$; six-step map; a sufficiently small common local domain.
- **Classification:** candidate A [THM] EXACT_LOCAL and candidate B [ALG] EXACT_LOCAL are both VERIFIED; extension to general C³ only is CONDITIONAL.
- **Findings:** no scientific error and no remaining evidence gap at this scope.

## 3. Checks

### 3.1 Custody

- Both captures re-hashed at `3a2ea0b3` and on the upload branch: P `6a034149…ed0d` and V `90d44cd9…42f6`, the same on both. `SOURCE_SHA256SUMS.txt` 2/2 OK.
- **V's authorship, confirmed by this reviewer.** V is Claude's own in-chat reply of 30 November 2026 in the RER reviewer session: the opening progress line followed by the final answer. The transcription is faithful; it differs from the original only in Markdown table padding and blank lines. P's content matches the proposal text that was in that session.
- The receipt's provenance limit is correct: P and V are conversation-text captures, not original upstream files, and author identity rests on the PI relay. Contribution credit "Alfonso Gomez (Dot)" and its final wording remain the PI's decision.

### 3.2 Proofs

The common finite-age lemma (§2), candidate A (§3) and candidate B (§4) of the proof review were read line by line. Agreed:
- the codimension-one C¹ defining-function reduction;
- $DC_j(0)=0$;
- the segment integral needs only continuity of $dH$, and the segment need not lie in $M$;
- multiplication by a nonzero complex $a$ spans the child plane;
- the degree-nine bracket $iba+2\,\mathrm{Re}(ib\bar a)=ib\bar a$ for real $b$;
- $K=(n-m)b^2(-\tfrac79-\tfrac{i\sqrt3}{3})$;
- the derivative-remainder estimate. $j^4_0R=0$ and evenness of $R$ in $d$ give $D_dR=O(|z|^6)$ along the segment, so the difference is $O(|z|^{11})$. This needs $C^5$ Taylor regularity, which C1 (polynomial) and C2 ($C^\infty$) have;
- $\Delta Q^+=-\tfrac{14}{9}(n-m)b^2Q^5+O(|z|^{12})$.

### 3.3 Evidence

- **Preparer script.** `r2_age_pair_coefficient_check.py`: `SHA256SUMS.txt` 2/2 OK. Re-run here (SymPy 1.14.0, `python3 -I -B`); output byte-identical, four assertion groups PASS. It keeps generic $t^5$ and $t^7$ graph corrections, so it tests the degree-nine and degree-ten order claim and not only truncated monomials.
- **Reviewer evidence (supplied here).** This supplies the evidence that V reported and that #429 holds as EV-SRC-REPORTED. It is now EV-RUN:
  - `evidence/rer/r2/age_pair/reviewer/scripts/age_pair_c1_iteration_check.py` — direct six-step iteration of the full class-C1 map $G(w)_e=N_3(w_e)-\tfrac13\sum_jN_3(w_j)$ with $n=n_T$.
  - Finite-age graphs $C_k$ are computed as images of $B$ under $F^k$, with parent inversion by fixed point.
  - The script imports `r2_class_c1_check.py`. Its copy here is byte-identical to the PR #423 copy (SHA-256 `89d3ff05…`).
  - Configuration: mpmath 60 digits; $b=0.7$; parent states $0.5+0.4i$ and $-0.7+0.2i$; amplitude $\varepsilon=2\cdot10^{-3}$ and $4\cdot10^{-3}$ with a Richardson step removing the $O(|z|^2)$ relative correction.
  - Run command: `python3 -I scripts/age_pair_c1_iteration_check.py`, from `evidence/rer/r2/age_pair/reviewer/`.
  - Output: `runs/age_pair_c1_iteration_check_output.txt`, hashed in `SHA256SUMS.txt`.
  - Result: for (n,m) = (1,0), (2,0), (3,1), $K$ and $\Delta Q^+/Q^5$ agree with the claims to about $10^{-9}$, the Richardson residual. The figures in V are these, rounded.
  - These are reviewer checks, not certificates; C2 was not iterated (no explicit Φ).
- **Raw/native correction.** The record's [COR] matches the reviewer's qualification. RER v0.2 C09 prints $-(n-m)\,2\kappa^2Q_s^5/9$ for a different trial and readout normalization. Only "nonzero in both scopes" is warranted, not a sevenfold ratio.

## 4. Notes (non-blocking)

- **N-1.** The impact read-through (§6) is consistent with #421 and #423. #421 C-1 is still required; this PR neither resolves nor changes it.
- **N-2.** The Claude lane stamp for this verdict is not written in this PR. The orientation file is untouched here, and the lane is updated in the #423 readback after #421 is corrected, to keep the two review branches conflict-free.

18 + 2 is unchanged. The R1 custodian and scope decisions remain with the PI.
