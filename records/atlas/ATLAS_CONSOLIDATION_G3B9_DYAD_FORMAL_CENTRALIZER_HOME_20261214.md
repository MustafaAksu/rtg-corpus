# G3-B9.11b.37 — DYAD-THM-FORMAL-CENTRALIZER

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00281

Parent `e26db58d54f1069ea820304d70da308a191f8401` · Scientific freeze `41f14723bd7dab301a1e2f541476e76eadadfa99`

## Proposed disposition

Keep D2.L2 L425 as the sole proposed home for Theorem C. Specify real formal germs fixing zero with DG(0)=I, F=T⁶ in the raw linear frame, X=log F, and the dependency on Lemma K with the r1 boundary correction. The formula concerns F. D4a.L2 L963 discusses a larger centralizer of T in FMS-R3 and is reference only. No nonzero fifth-degree coefficient is needed for C.

DYAD v6.4.24 §6.16 L1005–1007 matches the checked .22 and .23 passages and agrees with the archived v1.2 proof §2. Preserve RRF I-22 L533 and use L196 including local guards. The historical v6.4.12 lookup returned 404 and remains UNVERIFIED.

### [THM] Owner result and proof check

F=id+X₃+O(4), X₃(z)=μz²z̄, μ=−1/2−2i√3/3. In the real formal category, the centralizer of F among maps tangent to the identity is exactly {exp(sX) | s∈ℝ}. On each finite jet, ad X raises degree by at least two. Thus ψ(ad X) with ψ(t)=(exp(t)−1)/t has constant term one and a finite inverse there. Passing through compatible jets justifies the cancellation in the owner proof. The identity corresponds to Y=log G=0. Otherwise Lemma K applied first to Y and then to Y−sX proves necessity. Time maps commute by addition and the cubic coefficient sX₃ distinguishes all times.

### [ALG] SESSION finite precision result

Write Jⁿ for truncation through total degree n. For N≥5 and any real N-jet G tangent to the identity,

    Jᴺ(G ∘ F − F ∘ G) = 0
      ⇔ there exists a unique s∈ℝ with J^(N−2)G = J^(N−2)exp(sX).

To see this directly, put Hₛ=exp(sX). If G−Hₛ starts at degree k≥2 with term Pₖ, subtract the zero defect of Hₛ. Write F=id+f and D=G−Hₛ. The difference is

    D ∘ F − D − (f ∘ (Hₛ+D) − f ∘ Hₛ)
      = DPₖ X₃ − DX₃ Pₖ + O(k+3).

Here DPₖ and DX₃ denote Jacobians. The two linear Taylor contributions have degree k+2. The higher terms from the second difference have degree at least 2k+1≥k+3, and those from the first have degree at least k+4. The formula uses only coefficients through degree k+2.

Take s=0 initially. Vanishing through degree four kills the quadratic term by Lemma K. Vanishing through five gives G₃=sX₃ for a unique real s, allowing s=0. Now subtract Hₛ. Any first discrepancy of degree 4≤k≤N−2 would give a nonzero defect at degree k+2 by the same lemma. Conversely a discrepancy starting at N−1 cannot affect the defect through N. This proves both directions and also gives an alternative all-orders proof by compatibility of the cubic clock.

### [ALG] Sharpness and extension

The last two homogeneous components are arbitrary, giving real dimension 1+2N+2(N+1)=4N+3 for the commuting N-jets. Only the time-map jet at each s extends to a commuting (N+2)-jet. Extension by one order forces agreement at N−1, and extension by two forces agreement at N. Both sufficiency statements follow from the same criterion, with the remaining high coefficients free. For a concrete obstruction add z̄^(N−1) to Hₛ. Its first defect at degree N+1 has pure z^(N+1) coefficient −μ, unaffected by any extension. At N=4 the cubic is still arbitrary, so the uniqueness threshold cannot be lowered.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_formal_centralizer_session_check_20261214.py` at repository root with frozen archive inputs listed in `evidence/atlas/corpus_review_20261130/g3b9_dyad_formal_centralizer_home_20261214.json`. SHA-256 verified for the certificate and engine. At N=6,8,12 the archived script passed 21/21 checks. Another 35/35 exact checks over ℚ(i√3) used the same return map. For Δh=h∘F−h the finite binomial sum (I+Δ)^s z agrees with Hₛ by polynomial interpolation from nonnegative integer iterates. Tests cover the return jet, addition, commutation, cubic clock and perturbations z̄ᵏ for k=2,…,N.

The finite precision and extension statements are SESSION deductions pending independent review. The archived R₀ checks are supporting evidence for related identities only. No convergence, smooth or analytic realization, physical exchange, factor contract or separate Corollary U disposition follows here. DRAFT_REFERRAL_NOT_SENT. No owner edit, repin, original finding closure, adoption or application.

DYAD 59/155 drafted, 96 remain (6 claim/local, 15 lifecycle, 75 artifacts). Overall 464/725 including three UNVERIFIED, 261 remain including RECOG 165. Zero independently reviewed or applied. G3-B OPEN_PARTIAL, G8 NOT_READY. Next DYAD-THM-FORMAL-INVOLUTION-UNIQUE after fresh checks.
