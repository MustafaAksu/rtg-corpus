# RER R2 — finite-age sheet obstruction and parent-only nonclosure

**Date:** 30 November 2026. **Status:** [SESSION] / NONCANONICAL, ChatGPT preparer record of the 29 November mathematical review and the 30 November PI-relayed follow-up; independent repository review pending. Not a registry entry, owner theorem import, adoption or campaign authorization.

## 1. Provenance, sources and disposition

The two candidate arguments originate in the proposal attributed by the PI relay to Alfonso Gomez (Dot). See [source custody receipt](RER_R2_AGE_PAIR_SOURCE_RECEIPT_20261130.md) for the frozen proposal P and follow-up review report V, their full digests, byte verification, and the limitation that no upstream original file was supplied. The following self-contained English record preserves the mathematical reasoning of ChatGPT's 29 November in-chat review, incorporates the later qualification about raw/native comparison, and records the bounded new algebra check. It is not a transcript authored by the independent reviewer.

**Checkpoint:** main 41f14723bd7dab301a1e2f541476e76eadadfa99. PR #421 remains open at da62695a44f8b5532a8770c8e070889d8662d34a; PR #423 remains open at a3a76ddb9f7772d92fa2c7d769eebe79acc323d2. Exact heads independently retrieved on 30 November. #421's file records/rer/RER_R2_FLAT_SECTOR_RELEVANCE_20261127.md (blob 5ca1b98697de75d114b0b2dfb905cdb5bc0ba004) §§1, 2, 3.1, 3.4 and #423's records/rer/RER_R2_REVIEWER_VERDICT_PR421_20261127.md (blob 0ad473d3c29a8e9cfc2e261b3b2dbd835cc62645) read; reviewer C-1 remains outstanding, and this separate record does not resolve or modify either PR. The current matrix's native flat-slice parent-successor and threefold comparisons are mathematically addressed here, not marked adopted.

Governing sources checked against current BASELINE and prior verified tag/release identities; relevant passages reread, not a full owner proof audit or fresh hash recomputation of the owner DSNs:
- OFN v0.13, ofn-v0.13, §5.5.4–5.5.5 (L463–501), blob 27a38c74685a9a3a9c15b9edbda052c693b59b41: flat coupling κ=1, C1 polynomial and C2 smooth equivariant chart, closure-plane cubic. Q4-capable κ≠1 regime is outside this review.
- GEN v2.10, gen-v2.10, §6.3c L894–901, blob 400a7f27af3bc2822e8532ba98e69d662f3a6be2: C1 n_T and μ, C2 realization hypothesis and smooth existence note.
- DYAD v6.4.24, dyad-v6.4.24, §6.17 L1056–1058, DYAD-THM-SMOOTH-EQUIVARIANT-CHART, blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3: actual C-infinity equivariant local chart, qualitative radius.
- RER v0.2, rer-v0.2, C08 (L444–475), C09 (L480–514) and REGULAR-3FOLD (L600–632), blob 5c0897a08da373ac1943bcd77f5781d0d293ae88: historical raw scopes and proof type. Original adoption scope remains 18+2. No inference from Atlas or newer unadopted source.

| Candidate | ChatGPT mathematical verdict | Proposed grade/exactness | Scope qualification |
|---|---|---|---|
| A — regular embedded threefold obstruction | VERIFIED | [THM] EXACT_LOCAL | Regular C¹ embedded real threefold through the origin containing both full local sheets |
| B — parent-only successor separation | VERIFIED | [ALG] EXACT_LOCAL | Both fixed-age inputs and their next-step evaluations admitted; parent z and Q readouts only |
| Reuse of the stated derivative estimates under only general C³ jet hypotheses | CONDITIONAL | Not asserted here | Additional Taylor regularity needed; actual C1 and C2 have it |
| GAP FOUND | None under the declared hypotheses | — | No adoption follows |

## 2. Model and common finite-age lemma

[SESSION] Fix only the native flat κ=1 slice of #421. On the closed-edge plane set w=(z,-z/2+d,-z/2-d), z,d in C. Let G=P_C M^{×3}, F=G^6, where M is the GEN polynomial instance C1 or a DYAD smooth equivariant instance C2 with the same cubic return coefficient. Six sequential primitive compositions each include projection; no projection-only-at-end substitution. Write Q=|z|², C=|d|², μ=-1/2-2i√3/3. In this native chart F=id+f_3+O(5) and
\[
 f_s=\mu\left(\tfrac34 Qz+\tfrac13 d^2\bar z+\tfrac23 Cz\right),\qquad
 f_c=\mu\left(\tfrac14 z^2\bar d+\tfrac12 Qd+Cd\right).
\]
The full map is odd by common C6 equivariance and commutes with slot swap 2↔3: F_s(z,-d)=F_s(z,d), F_c(z,-d)=-F_c(z,d). In particular F_c(z,0)=0. These statements hold for the actual smooth/polynomial members, not every merely C³ third-jet-equivalent germ.

Choose exactly B(z)=ibQz with fixed real b≠0; b is a trial parameter, not coupling κ. Define C_j by the image of the trial graph under j applications of F, expressed over the current parent z, for fixed nonnegative integer j. All local domains can be shrunk for the finitely many iterates under consideration. Let
\[
 D(z)=b(-1/\sqrt3+i)Q^2z.
\]

[ALG][SESSION] For every fixed finite j,
\[
 C_j(z)=B(z)+jD(z)+O_j(|z|^7).
\]
Proof: C_0=B. Assuming the expansion for j, p_j(z)=F_s(z,C_j(z))=z+3\mu Qz/4+O(|z|^5) has derivative I at 0. Its local smooth inverse defines the next graph over a full parent neighbourhood, with no age-uniform radius. The child remainder R_c after the cubic jet has vanishing 4-jet and vanishes at d=0; hence D_dR_c=O((|z|+|d|)^4), and R_c(z,C_j(z))=O(|z|^7). The cubic term is ibμ Q²z/4+O(|z|^7). Expanding B(p_j(z)) gives B(z)+3ib(μ+2 Re μ)Q²z/4+O(|z|^7); D(p_j(z))=D(z)+O(|z|^7). Subtracting these expressions gives
\[
 F_c(z,C_j(z))-B(p_j(z))-jD(p_j(z))
 =D(z)+O_j(|z|^7),
\]
since ib[μ/4-3(μ+2 Re μ)/4]=b(-1/√3+i). Composition with p_j^{-1} proves the next step. For each fixed pair n≠m define a=(n-m)b(-1/√3+i)≠0. Then
\[
 C_n(z)-C_m(z)=aQ^2z+O_{n,m}(|z|^7).
\]
This also proves DC_j(0)=0 and leading separation off the origin. No physical event, all-age union manifold, uniform bound or convergent continuous age is inferred.

## 3. Candidate A — regular embedded threefold obstruction

[THM][SESSION] VERIFIED. For any fixed n≠m as above, no regular origin-containing C¹ embedded real three-dimensional submanifold of C² can contain both complete local age-sheet germs.

Suppose M contains both. A regular C¹ embedded codimension-one submanifold has, locally at 0, a real-valued C¹ defining function H with M=H^{-1}(0) and dH_0≠0. Since DC_j(0)=0, dH_0(v,0)=0 for every complex parent direction v. For |u|=1 and t>0, take p_t=(tu,C_m(tu)), q_t=(tu,C_n(tu)). Both lie in M, and q_t-p_t=(0,t^5au+O(t^7)). Their joining segment lies in the open defining-function neighbourhood for small t; it need not lie in M. The fundamental theorem of calculus along this segment gives
\[
 0=H(q_t)-H(p_t)=\int_0^1 dH_{p_t+\theta(q_t-p_t)}(q_t-p_t)\,d\theta
   =t^5dH_0(0,au)+o(t^5).
\]
Continuity of dH suffices for the uniform-in-segment limit at each fixed u. Divide by t^5 and let t→0. Complex multiplication by nonzero a spans the real child plane as u ranges over the unit circle, so dH_0 annihilates that plane too. Thus dH_0=0, contradiction. □

Only C¹ regularity of H and an o(|z|^5) graph-difference remainder are needed for this implication; the common lemma supplies the stronger O(|z|^7) remainder. This is a geometric embedded-containment theorem, not an abstract factor theorem or a physical dimension statement.

## 4. Candidate B — parent-only successor separation

[ALG][SESSION] VERIFIED. At the same current parent z set d_m=C_m(z), δ=C_n(z)-C_m(z), and d_n=d_m+δ. Then d_m=ibQz+O(|z|^5), δ=aQ²z+O(|z|^7). The exact cubic difference is
\[
 f_s(z,d_n)-f_s(z,d_m)
 =\mu\left[\tfrac13(2d_m\delta+\delta^2)\bar z
       +\tfrac23(2\operatorname{Re}(d_m\bar\delta)+|\delta|^2)z\right].
\]
The leading state degree is nine; terms involving the higher graph corrections or δ² first contribute at degree eleven or above. Thus
\[
 \Delta f_s=\tfrac{2\mu}{3}(iba+2\operatorname{Re}(ib\bar a))Q^4z+O_{n,m}(|z|^{11}).
\]
For real b the bracket equals ib\bar a. Therefore
\[
 K=\tfrac{2ib\mu}{3}\bar a
  =(n-m)b^2(-7/9-i\sqrt3/3)\ne0.
\]

**Derivative remainder.** For R(z,d)=F_s(z,d)-z-f_s(z,d), oddness and cubic matching give j^4_0R=0. Slot symmetry makes R even in d, so D_dR(z,0)=0. Taylor's theorem for the actual smooth map gives D^2_{dd}R(z,d)=O((|z|+|d|)^3). On d_θ=d_m+θδ, |d_θ|=O(|z|³), and integration from d=0 implies D_dR(z,d_θ)=O(|z|^6). Integrating against δ=O(|z|^5) yields
\[
 R(z,d_n)-R(z,d_m)=O_{n,m}(|z|^{11}).
\]
This uses Taylor derivative regularity (C^5 suffices for the displayed second-derivative estimate); a pointwise O(5) bound alone or GEN's general C³ third-jet hypothesis does not establish it. C1 is a polynomial map and C2 is an actual C-infinity germ, so there is no missing hypothesis here. No explicit analytic chart or numerical radius for C2 is needed or supplied.

Consequently
\[
 \Delta F_s=KQ^4z+O_{n,m}(|z|^{11}).
\]
With v=F_s(z,d_m)=z+O(|z|³), the squared-parent-norm difference is
\[
 \begin{aligned}
 \Delta Q^+&=2\operatorname{Re}(\bar v\,\Delta F_s)+|\Delta F_s|^2\\
 &=2\operatorname{Re}(K)Q^5+O_{n,m}(|z|^{12})\\
 &=-\tfrac{14}{9}(n-m)b^2Q^5+O_{n,m}(|z|^{12}).
 \end{aligned}
\]
The leading coefficients are nonzero. On a sufficiently small punctured parent neighbourhood for this fixed pair, both same-parent points have different successor parent vectors and different successor squared norms. The deterministic fibre criterion rules out exact single-valued successor closure for the specified readouts z and Q on a domain admitting both inputs and their successor evaluations. This does not require the two-sheet union itself to be invariant. It proves neither universal reachable-factor failure nor the need for an independently supplied age/memory coordinate.

## 5. Subsequent review, evidence, and comparison correction

The PI-relayed 30 November report V agrees with both proofs and grades, manually checks the complex coefficient, accepts the derivative regularity qualification and reports direct six-step iteration of the full C1 polynomial model for age pairs (1,0), (2,0), (3,1), consistent with the leading coefficients. V contains its numerical table; do not convert the rounded figures to a newly certified bound. The report's original script/output/hash/command/precision and detailed run configuration were not supplied. Its execution is EV-SRC-REPORTED, not a fresh preparer replay or a repository-authenticated reviewer verdict. Follow-up reviewer is invited to attach their unchanged evidence and actual review to this separate PR or their own follow-up PR.

[COR][SESSION] Accept V's qualification of the 29 November ChatGPT summary's raw/native comparison. RER v0.2 C09 prints the raw coefficient -2(n-m)κ_birth²/9 multiplying Q_s^5. The native coefficient here is -14(n-m)b²/9 multiplying Q^5. No matching of the complete raw and native trial graphs and readout normalization has been established across these distinct model definitions. Do not equate b with κ_birth for a numerical cross-model comparison, infer a sevenfold ratio, or attribute that difference to the model alone. Both coefficients are nonzero at their own scoped hypotheses; that qualitative comparison is all that is warranted. The earlier raw theorems remain valid in their original scopes.

**New bounded preparer evidence (30 November):** EV-INDEP / EV-RUN. Exact SymPy check of the supplied cubic and algebra of D, K, the parent difference through degree ten with generic higher graph corrections, and the degree-ten scalar coefficient. Script evidence/rer/r2/age_pair/scripts/r2_age_pair_coefficient_check.py, SHA-256 20d5cd1f61d4e6760e0ce51dd00a1fedbc4bbfb50eb22d8de2a90fb7e096ce0e; run output evidence/rer/r2/age_pair/runs/r2_age_pair_coefficient_check_output.txt, SHA-256 62cdefbe1d756cf273fd11079942ce9099dfa42d9775466b9033707b1f6ef42b. Executed locally with Python 3.13.5, SymPy 1.14.0, python -I -B <script>, exit 0, all four assertions groups PASS. Source and output copied byte-exact from this execution; verify with the evidence SHA256SUMS.txt. This new check is an independent algebra implementation, not blind to the proposal; it uses the supplied cubic, does not rederive the owner six-step map or compute C2's Φ, and cannot establish analytic remainder or embedded-manifold proofs by execution. Those proofs are given in §§2–4. The 29 November chat review itself did not execute a script.

## 6. Impact and next gates

| R2 impact-matrix locus | Proposed SESSION read-through (no live matrix edit) |
|---|---|
| RER-GEN-C07 | Leading native cubic-trial graph defect reaffirmed as a premise. |
| RER-GEN-C08 | The cross-age parent-only negative test is established for the declared native-flat pair. No new age-zero signed-Gram failure; the raw opposite-point witness does not transfer. |
| RER-GEN-C09 | Common finite-age expansion and nonzero degree-nine/ten native successor differences established. |
| RER-TRIAD-REGULAR-3FOLD | Embedded-containment obstruction independently proved for the native-flat pair, with the explicit C¹ condition. |
| RER-TRIAD-FORMAL-AGE / AGE-CURVATURE / F3-N7N8 | No convergence, curvature coefficient, uniform-age or certificate obligation closed. |
| #421 C-1 | Still required in the original R2 PR; no Q4-capable regime tested here. |

Native C1 signed-Gram closure on the flat plane is consistent with the parent-only nonclosure, since the latter omits child readouts. Both new results concern only κ=1, the exact cubic trial, nonzero real b, two fixed finite nonnegative integer ages and the six-step map in a sufficiently small common native domain. No κ≠1, arbitrary trial, abstract factor, singular set, physical carrier/dimension, uniform-age, physical clock, new scientific owner RID, grade promotion or adoption result follows. C1 is a polynomial instance label; C¹ refers to differentiability. Keep raw and class-C chart distinctions. No Stage-2/G6 campaign or certificate authorized.

**Next:** independent reviewer verifies the source captures, proof text, coefficient script/output and raw/native correction at the exact head; supplies the missing reviewer-native evidence and their own verdict if available. PI confirms contributor attribution, decides integration of this SESSION record, and separately decides any S2 scientific use. No R1 custodian decision or 18+2 enlargement is inferred. #421/#423 remain unchanged; their stacked orientation updates and C-1 correction remain in that separate review lane. This record and its PR provide the current durable checkpoint without editing the competing orientation branches.
