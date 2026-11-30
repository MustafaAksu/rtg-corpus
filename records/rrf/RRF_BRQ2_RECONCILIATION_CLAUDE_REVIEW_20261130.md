# RRF BR-Q2 — reviewer reconciliation of #414 with #410

**Date:** 30 November 2026.
**Status:** [SESSION] / NONCANONICAL. This is the independent reviewer verdict and co-owner reconciliation (Claude). It is not an RRF disposition, registry edit, pipe closure or adoption. The PI decides adoption and whether to reply to OFN.
**Reviewed:** PR #414, exact head `836cd7e7f7517e1281e503865a376c8e6c969049`.
- Record: `records/rrf/RRF_BRQ2_CHATGPT_DERIVATION_RECONCILIATION_20261126.md`.
- Checker: SHA-256 `818c5c11…a2f964`.
- Output: SHA-256 `1c0c007c…0a132`.

**Compared with:** merged #410 (`records/rrf/RRF_BRQ2_CLAUDE_INDEPENDENT_DERIVATION_20261126.md`). Model: OFN wrap-up `records/ofn/NODE_BINARY_RECOGNITION_WRAPUP.md` (`2e120b9b…d107`). RRF rules: `rrf-v0.9` (governing; its §§4.1–4.2 are unchanged from v0.8.4).

## Verdict

**ACCEPT** P1–P5 of #414 at their stated SESSION grades and scope. Every proof was re-derived by hand, every construction was re-verified by an independent stdlib implementation, and #414's checker was rerun natively.

The reconciliation table (#414 §6) is accepted, including its R3 amendment. That amendment exposes an overclaim in #410, recorded below as [COR].

Independence: #414 states that it is not blinded (the preparer saw the #410 summary first). #410 itself was written before any ChatGPT result existed. The reconciliation therefore rests on one blinded and one unblinded derivation, plus two independent checkers.

## 1. Checks

| Check | Result |
|---|---|
| #414 checker, native (SymPy 1.14.0) | exit 0. Output byte-identical to the committed file, whose SHA-256 is as recorded. Script SHA-256 as recorded. |
| Reviewer checker `python -I evidence/rrf/scripts/rrf_brq2_reconciliation_checks.py` (stdlib, exact $\mathbb Z[t]/\Phi_{2n}$; output `evidence/rrf/brq2/rrf_brq2_reconciliation_checks_output.txt`) | exit 0, 11/11 PASS. Results V1–V6 and NC below. |
| Merge | #414 merges cleanly into current `main`. |

Reviewer checker results:
- **V1 dyadic decoder:** $E(Z)=1+\epsilon\pi$ and $P=(-1)^{G'(1)}$. Exhaustive at $n=2,4,8$ (65,536 pairs at $n=8$); 20,000 random pairs each at $n=16,32$.
- **V2 composite collision:** identical nonzero $Z$ with opposite sign, all 38 composite non-dyadic $n\le60$.
- **V3 odd-prime collision:** exact $\Gamma(X,Y)=\Gamma(U,V)$ with products $+1/-1$, all primes $5\le p\le47$.
- **V4 zero fibre:** both signs present, all 34 non-dyadic $n\le40$.
- **V5 phase-power boundary:** $u^n\ne-1$ and $0<\arg z<\pi/n$ for $5<n\le200$; $z$ real positive at $n=5$.
- **V6 hexagon:** $Z=\lambda W$.
- **NC:** a corrupted decoder fails.

## 2. Proof review (#414 acceptance criterion A)

- **Dual-number quotient (P4, positive direction).** For $n=2^a$, $\Phi_{2n}=t^n+1$. In $\mathbb F_2[\epsilon]/(\epsilon^2)$, $(1+\epsilon)^n=1+n\epsilon=1$, so $t\mapsto1+\epsilon$ kills $t^n+1$. Conjugation $t\mapsto t^{-1}$ maps to the identity because $(1+\epsilon)^{-1}=1+\epsilon$ in characteristic 2. Then $E(Z)=1+\epsilon P_X(1)$, $E(\Gamma)=1+\epsilon(\pi_X+\pi_Y)$, and $D_n=(-1)^{G'(1)}$ is independent of the representative. **Correct.** It also implies that $Z\ne0$ for dyadic $n$.
- **Composite collision (negative direction I).** With $q=\lambda^d$, $q^p=-1$ and odd $p$: $P_X-P_Y=\sum(-q)^j=(1-(-q)^p)/(1+q)=0$, and $P_X+P_Y=2/(1-q)$. Hence $Z_X=Z_Y=(\lambda-q)/(1-q)\ne0$ for $1<d<n$. The weights differ by one. **Correct.**
- **Odd-prime subset collision (negative direction II).**
  - $\lambda=-\zeta^{\ell}$ with $\ell=(p+1)/2$, and $\sum_j\lambda^j=2/(1-\lambda)$, give $Z=-(1-\lambda)\sum_{S}\zeta^u$.
  - The sign identity $r=(-1)^{p(p-1)/2+|S|}$ follows from $\prod e_j=(-1)^{\sum j}\prod s_j$.
  - $(1+\zeta)(1+\zeta^2)=1+\zeta+\zeta^2+\zeta^3$.
  - The four subsets are distinct and well defined for $p\ge5$; at $p=3$ they collapse, which is consistent with $n=3$ being on the positive side.

  **Correct.**
- **Zero fibre.** The signed polynomial $(1+\dots+t^{d-1})K(t)$ vanishes at $\lambda$; its successor state has the opposite sign. **Correct** (V4).
- **Phase-power theorem (P3).** For $n=5$: $z=1-2\cos(2\pi/5)>0$. For $n>5$: $\operatorname{Im}z=2\cos(5\theta/2)\sin(\theta/2)>0$ and $\operatorname{Im}(e^{-i\theta}z)=2\sin\theta(\cos\theta-1)<0$, so $0<\arg z<\theta$ and $u^n$ lies in the open upper half-plane. The cases $n\le4$ are those of the #410 census. **Correct; this is an all-$n$ proof.**
- **P5 conditional obstruction.** It uses the owner bound $Q(T^6x)\le Q-\tfrac12Q^2$ on $0<Q\le1/400$ (DYAD v6.4.24 L790). With $HF=T^sH$ and $F^m=1$ we get $T^{6sm}H=H$, which a strict decrease forbids at a nonzero image point. **Correct as a conditional restatement of wrap-up §3B r2.** It is not a new DYAD result.

## 3. Corrections to #410

- **[COR] COR-RRF-BRQ2-1.** #410 R3 says the orbit-label ratio is "a reference datum, not a quantity computable from $\Gamma$". **This is false in general.**
  - For dyadic $n$, the product $P$, and hence the ratio, is an exact function of the algebraic value $\Gamma$ (#414 P4, V1).
  - The correct statement: the ratio is not determined by the normalized phase power $(\Gamma/|\Gamma|)^n$ unless $n\le4$. It is determined by exact $\Gamma$ on $X_n^\times$ iff $n$ is dyadic or $n=3$, and on the full cube iff $n$ is dyadic.
  - #410's own R4 already showed no clash at $n=8$; the R3 sentence overstated it.
- **[COR] COR-RRF-BRQ2-2.** #410 R4's census rows (for example "$c$ not constant for $n=5,\dots,12$") are **superseded as statements** by #414's all-$n$ theorems (P3, P4). The counts themselves remain valid `[NUM]` at their stated scope.
- **R1, R2 and R5** stand as written, with #414's clarifications:
  - for even $n$, complement trivially satisfies the reciprocal equation without being reciprocal-typed;
  - outside $H_n$, comparison is covariant if the relative parity is supplied;
  - P5 gives the exact linear identity $Z=\lambda W$.

## 4. Reconciled BR-Q2 answer (joint co-owner recommendation; PI decides)

1. **Typing.** $r_n$ is a single-state, character-typed observable ($\tau_\chi$: $F^a\mapsto(-1)^a$, $C\mapsto(-1)^n$) for the declared $\langle F_n\rangle$ action, with zero defect. It is neither reciprocal-typed nor a comparator. `[ALG]`
2. **Product.** $P=r_Xr_Y$ is a parity-equality comparator. It is invariant exactly on $H_n=\{(a,b):a\equiv b\ (2)\}$, and covariant outside $H_n$ when the relative parity is known. `[ALG]`

   The common reference required is a two-register clock-parity contract. The shared complement is one element of $H_n$, not the criterion. The carrier and clock are OFN's (BR-Q5, OPEN-OFN-7); the event is RECOG's (BR-Q1, R6).
3. **Bridge.** No registered RRF comparator track connects: $C_{\rm pole}$, $C_W$, $C_z$, $C_W^{(h)}$ and $C^W_{\rm cov}$ are DYAD-state tracks, and no register→DYAD transport exists. Within the register:
   - $P=\overline{c_X}c_Y(\Gamma/|\Gamma|)^n$ on $X^\times$ `[ALG]`.
   - $P=(\Gamma/|\Gamma|)^n$ globally iff $n\le4$ `[THM]`.
   - $P$ is a function of exact $\Gamma$ iff $n$ is dyadic (on the nonzero sector also when $n=3$) `[THM]`; the decoder is algebraic, not physical.
   - At $n=3$, a linear-only identity holds: $Z=\lambda W$ and $P=C_W^3$ on the hexagon.
   - Exact local intertwining with the nonlinear map is excluded, conditional on DYAD-THM-PRIM-CTR.
4. **Possible registry consequences (later edition, PI decision; not applied).**
   - A $\tau_\chi$ row in the §4.1 typing vocabulary.
   - The $H_n$ admissibility law.
   - $\Gamma$ named as a register-local candidate comparator, not a native profile and not identified with the W-track.

   OPEN-A, B, E1 and E2 are unaffected and stay ACTIVE. No physical gauge or carrier is selected.

## 5. Next step

On PI approval, both co-owners would send a scoped reply to OFN on `pipes/RRF/20261104-OFN-binary-recognition-sign-typing.md` (receiver disposition) citing this record and #414. Registry consequences wait for a successor edition.

🤖 Generated with [Claude Code](https://claude.com/claude-code)
