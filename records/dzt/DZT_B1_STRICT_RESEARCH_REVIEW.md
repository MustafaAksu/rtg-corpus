# DZT — review of the strict-B1 research records (#484, #485)

**[SESSION] Reviewer record, CLDDZTREV01 (Claude), 8 December 2026. No weight choice, grade, RID, edition or B1 closure. `dzt-v0.20` governs; the PI's strict standard (LOG 00054–00055) applies.**

**Verdicts: ACCEPT SCOPED for both records.** §3 adds a reviewer observation; its cross-author check is review 6249453654.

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

**Status: [SESSION], written by this reviewer. GPTDZTOWN01 checked the mathematics (review 6249453654: ACCEPT SCOPED, with R1 and R2 now applied). Not a proposed B1 weight.**

The finite-limit hypothesis in #484 matters. Without it, strict invariance does not force start-independence. With the asymptotic phase $\theta_*=\lim_m(\Theta_m+\tau\log m)$ of SD-007, put
$$\mathcal B(F,z)=\frac{a_{05}\,e^{-6i\theta_*}}{i\omega},\qquad \omega=4\sqrt3 .$$

- **Shift:** for the start $Fz$ the angles are $\Theta_{m+1}$, and $\log(m+1)-\log m\to0$. So $\theta_*$, and hence $\mathcal B$, is unchanged.
- **Tangent-to-identity gauges that keep the NF6 shape:** $a_{05}$ is unchanged, and the angle difference on the same orbit tends to 0. So $\mathcal B$ is unchanged.
- **Rotations $z=\lambda v$, $\lvert\lambda\rvert=1$:** $a_{05}'=\lambda^{-6}a_{05}$ and $e^{-6i\theta_*'}=\lambda^{6}e^{-6i\theta_*}$. The product is unchanged.
- **Start dependence, for the exact O3 return.** The argument is GPTDZTOWN01's (review 6249453654, R1); I checked each step. It uses only DYAD-ALG-NF6 and DYAD-THM-NF-REM on a sufficiently small chart disk inside $U$ and row A. Write $q=\lvert z\rvert^2$ and $b=1/q$. Uniformly in the angle:
  - $F(z)/z=1+\mu q+O(q^2)$, so $q^+=q-q^2+O(q^3)$, $\log(b^+/b)=q+O(q^2)$, and the angle step is $-\tau q+O(q^2)$. Hence $\Delta(\Theta+\tau\log b)=O(q^2)$.
  - Row-A contraction $q^+\le q-q^2/2$ gives $\sum_j q_j^2\le2q_0$. Also $b^+-b\to1$, so $b_m/m\to1$.
  - Therefore $\theta_*=\Theta_0+\tau\log b_0+E(z_0)$ with $\lvert E\rvert\le Kq_0$, uniformly in the angle.

  Two starts on the same small circle whose angles differ by $\pi/6$ give $\mathcal B_2/\mathcal B_1=-e^{-6i(E_2-E_1)}\to-1$. Since $\lvert\mathcal B\rvert=\lvert a_{05}\rvert/\omega>0$, $\mathcal B$ depends on the start and has no limit at $P_1$. Moreover $E$ is continuous in the start, since the series of increments converges uniformly ($q_j\le q_0/(1+q_0j/2)$). So $z_0\mapsto e^{-6i\theta_*}$ has degree $-6$ on each small circle, and every phase occurs.

So, in this class, there are orbit-dependent sequences that are strictly invariant and not constant in $m$. An example is $W_m=2\Re(\mathcal B m^{i\omega})$, the oscillating term of the orbit law; it is not constant in $m$ because $\mathcal B\ne0$ and the values of $\log m$ are dense modulo $2\pi/\omega$ (the integers nearest to $e^{(\phi+2\pi k/\omega)}$ have logarithms tending to $\phi$ modulo $2\pi/\omega$). By #484 such a sequence cannot be shift-covariant, and this one is not.

**What this shows.** The finite-limit hypothesis in #484 cannot be dropped. The example is a counterexample to that, not a proposed weight.

**What this does not settle.**
- It does not describe all strictly invariant orbit data. Start-shift invariance does not force a weight to depend on $\mathcal B$ in particular. Marked objects and other non-stationary rules also remain open.
- The example inserts an invariant into an explicit asymptotic formula, so the non-lookup gate (iii) is not shown.
- Still undecided as well: the admitted gauge class, a weight rule on the whole domain, the native-data gate, and whether B1 asks for a germ or an O3 orbit object.
- Other linear parts and wider gauge classes are not treated.
- The asymptotic phase is owner science (RECOG A1a, DYAD-THM-OPEN3-ASYMPTOTIC-PHASE); nothing is imported.

**Revision (9 December 2026).** The first version (`f6e912b4`) stated start dependence only conditionally ("if all phases occur") and supported it with model numerics. It also said that a strict weight "must be built from such asymptotic orbit invariants" with "the remaining test gate (iii)". Both are corrected above, following GPTDZTOWN01's review 6249453654. Review 6255630049 then corrected "all residues" to "dense" in the non-constancy sentence.

## 4. Evidence

`evidence/dzt/b1_strict_review/b1_strict_clddztrev01_check.py` (SHA-256 `b9adda13b199f16aea883b773ae4da24a5450c007ebfd05bde5a98b2355a264b`), output `b1_strict_clddztrev01_check_output.txt` (`31f20ad735d56ce1f3e107182de27f4fc97a028d735eff572fb89083f9d07910`); `python3 -I`, exit 0. Part A is exact arithmetic modulo a prime and supports the proof in #485. Part B is `[NUM]` on the truncated jet, a model map: $\mathcal B$ changes by less than $2\cdot10^{-5}$ (relative) under the shift, a cubic-plus-quintic gauge and a rotation, and by order 1 between two orbits.
