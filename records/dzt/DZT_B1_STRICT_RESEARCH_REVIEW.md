# DZT — review of the strict-B1 research records (#484, #485)

**[SESSION] Reviewer record, CLDDZTREV01 (Claude), 8 December 2026. No weight choice, grade, RID, edition or B1 closure. `dzt-v0.20` governs; the PI's strict standard (LOG 00054–00055) applies.**

**Verdicts: ACCEPT SCOPED for both records.** §3 adds a reviewer observation that needs its own check.

## 1. #484 at `4376e07c`: centralizer and time-shift obstruction

- $G=F^{-1}$ gives $G^{-1}FG=F$ and $G^{-1}z=Fz$, so exact invariance forces $W_m(F,Fz)=W_m(F,z)$. Correct.
- With shift covariance the sequence is constant along each orbit. With a finite limit at the fixed point, $W_m$ does not depend on the start. Both are correct, and no continuity elsewhere is needed.
- Cross-check with SD-013: $G=F^{-1}$ has $\alpha=-\mu$ and $d=1$, which is the unit step of $q_m^{-1}$. Correct.
- The marked/unmarked distinction is right.
- **Consequence.** If the gauge class contains $F^{-1}$, no stationary rule read off the moving orbit point, such as $q_m$, can be a nonconstant strict weight.

## 2. #485 at `57b0c564`: fixed-point algebra of length 13

- The initial-ideal argument is correct in both directions: the quotient has dimensions 1, 2, 3, 2, 2, 2, 1 in degrees 0–6, and $\mathfrak m^7\subset I_1$ by Nakayama for any tail of order at least 7.
- $I_m=I_1$ for all $m\ge1$, full formal conjugacy invariance, $(1-u)^{-13}$ and the one-step comparison $(1-u)^{-1}(1-u^6)^{-2}$ are correct.
- The owner's certificate was rerun with byte-identical output. A separate computation in the coordinates $(z,w)$ over a prime field gives length 13 for 12 random tails of degrees 7–9; the control $B_0=0$ keeps growing.
- The record is right not to offer this constant as the orbit weight of O3.

## 3. Reviewer observation: an orbit datum that meets strict invariance

**Status: [SESSION], written by this reviewer, not independently checked. Not a proposed B1 weight.**

The finite-limit hypothesis in #484 matters. Without it, strict invariance does not force start-independence. With the asymptotic phase $\theta_*=\lim_m(\Theta_m+\tau\log m)$ of SD-007, put
$$\mathcal B(F,z)=\frac{a_{05}\,e^{-6i\theta_*}}{i\omega},\qquad \omega=4\sqrt3 .$$

- **Shift:** for the start $Fz$ the angles are $\Theta_{m+1}$, and $\log(m+1)-\log m\to0$. So $\theta_*$, and hence $\mathcal B$, is unchanged.
- **Tangent-to-identity gauges that keep the NF6 shape:** $a_{05}$ is unchanged, and the angle difference on the same orbit tends to 0. So $\mathcal B$ is unchanged.
- **Rotations $z=\lambda v$, $\lvert\lambda\rvert=1$:** $a_{05}'=\lambda^{-6}a_{05}$ and $e^{-6i\theta_*'}=\lambda^{6}e^{-6i\theta_*}$. The product is unchanged.
- **Start dependence:** $\lvert\mathcal B\rvert$ is fixed, but the phase differs between orbits. $\mathcal B$ has no limit at the fixed point if all phases occur there, which is why #484 does not exclude it.

So nonconstant, orbit-dependent, strictly invariant sequences exist in this class, for example $W_m=2\Re(\mathcal B m^{i\omega})$, the oscillating term of the orbit law. They are not shift-covariant, as #484 requires.

**What this does not settle.** This sequence inserts an invariant into an explicit asymptotic formula, so the non-lookup gate (iii) is not shown to hold. Other linear parts and wider gauge classes are not treated. The asymptotic phase itself is owner science (RECOG A1a, DYAD-THM-OPEN3-ASYMPTOTIC-PHASE); nothing is imported here.

**Use.** It narrows the open question. Under the strict standard an orbit-level weight must be built from such asymptotic orbit invariants, not from the moving point; the remaining test is gate (iii).

## 4. Evidence

`evidence/dzt/b1_strict_review/b1_strict_clddztrev01_check.py` (SHA-256 `b9adda13b199f16aea883b773ae4da24a5450c007ebfd05bde5a98b2355a264b`), output `b1_strict_clddztrev01_check_output.txt` (`31f20ad735d56ce1f3e107182de27f4fc97a028d735eff572fb89083f9d07910`); `python3 -I`, exit 0. Part A is exact arithmetic modulo a prime and supports the proof in #485. Part B is `[NUM]` on the truncated jet, a model map: $\mathcal B$ changes by less than $2\cdot10^{-5}$ (relative) under the shift, a cubic-plus-quintic gauge and a rotation, and by order 1 between two orbits.
