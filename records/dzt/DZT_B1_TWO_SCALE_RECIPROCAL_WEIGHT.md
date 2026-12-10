# DZT — strict B1 candidate from two-scale reciprocal differences

**[SESSION] GPTDZTOWN01, 9 December 2026. A full weight construction in an explicitly proposed normalized analytic NF6 category, for scientific review. Governing dzt-v0.20. No weight adoption, canonical RID/grade allocation, edition, RECOG import or OPEN closure. The PI's strict standard is retained.**

## 1. Scientific question and pins

The PI chose the actual O3 six-step chart orbit (records/dzt/DZT_B1_OBJECT_DEFINITION.md §5, §9, blob 5713efe09d58c7ef7812a7b201582b44e76fc384) and retained exact whole-weight gauge invariance (LOG 00054–00055). The adopted B1 wording is dzt-v0.20 §2, DZT-OPEN-LOCAL-FORMAL-ZETA (DSN blob a7acac26d82e6ae1f7b56e2905169fc1552d4168); no change of that wording is assumed. The proposed weight below is an exact renormalized difference of reciprocal amplitudes along the actual O3 orbit, not the moving-point weight $q_m$, a germ-only constant, or an arbitrary sampling of an invariant coefficient.

Preparation base baf036aab6bbaf08df8a7c16108d343d728bfdf0. Inputs:
- dyad-v6.4.24 (DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3), DYAD-ALG-NF6, DYAD-THM-NF-INV and DYAD-THM-NF-REM row A, and the O3 contraction domain. The actual return is $F=\widehat F=h^{-1}F_Wh$, not $J$ or the primitive amplitude. No owner theorem recertification.
- SD-007/013 and their proof/owner assessments #474/#479/#483: records/dzt/DZT_SD007_SD013_PROOF_REVIEW.md (blob 19df134c33fcf04f26f7642b571c863dc46e82fa), DZT_SD007_SD013_B1_OWNER_ASSESSMENT.md (blob 989d4841ad75d5ae4a6792d7b7294073e33d8c1e). Credit GPTLITOWN05/14 for the reciprocal tail and gauge analysis. In §3 below the needed tail is derived directly from the NF6 jet and local contraction, so no additional RECOG numerical bound is invoked. This is not a claim of independence from or novelty over SD-007.
- Corrected #477/#479 shape-preserving identity-linear gauge result, records/dzt/DZT_NF6_GAUGE_SHAPE_OWNER_CHECK.md (blob 3b2abc135f52f7e64007a279f1b2fd6f7ca653d1), with original observation authored by CLDDZTREV01. The PI-found elimination correction is essential; the original faulty derivation is not used.
- Merged #484, DZT_B1_STRICT_WEIGHT_CENTRALIZER_OBSTRUCTION.md (blob 852ac324ddefc7e089666d0dc9ba2d9ecb65c828), and #486, DZT_B1_STRICT_RESEARCH_REVIEW.md (blob 3f757eb9f6af1ba332836d617588b1815750a905), including the asymptotic datum and the exact start-dependence proof checked across authors. #485's fixed-point algebra is a separate germ construction, not a premise here.
- RECOG's wider gauge question and intended-use notice remain open. No RECOG answer or adoption inferred.

## 2. A proposed complete normalized NF6 analytic category

An object is an exact real-analytic local return and a nonzero orbit tending to zero, with the six-step clock and a normalized jet
$$F(z)=z+\mu z|z|^2+A z|z|^4+B_0\bar z^5+O(|z|^7),\qquad \Re\mu=-1/2.$$
The original owner chart has $\mu=-1/2-i\tau$, $\tau=2\sqrt3/3$, $A=-97/432+197i\sqrt3/324$, $B_0=-49/8640-307i\sqrt3/25920\ne0$. All original O3 starts of the admitted row-A orbit domain are allowed. The orbit may be restricted to its sufficiently late nonzero tail; there is no need to evaluate an inverse chart at initial points outside its local domain.

Admit every invertible real-analytic coordinate germ $G$ fixing zero such that $F'=G^{-1}FG$ again has the displayed normalized NF6 shape, with the same block clock and the actual transported orbit wherever defined. Both signs of the imaginary cubic coefficient are allowed at definition. There is no assumption of full-germ equivariance, identity-linear part, arbitrary metric, marked normalizer or auxiliary phase section. The maps are morphisms between such representations, not an assertion that all coordinate changes preserve NF6. This is a proposed category for the PI to consider, not a selection of the final B1 gauge class. Conjugacy between arbitrary non-NF6 representatives and arbitrary formal maps acting on actual orbits is not claimed.

**Linear-part classification (SESSION).** Every admitted $G$ has orthogonal real-linear part $L=DG(0)$. In particular no nonconformal linear part or nonunit scaling remains.

Proof: let $C_\mu$ denote the real matrix of complex multiplication by $\mu$, and use $FG=GF'$ at cubic degree. Since the lower nonlinear terms of both returns vanish,
$$|Lv|^2 C_\mu Lv=|v|^2 L C_{\mu'}v.$$
Multiplying by $(C_\mu L)^{-1}$ gives
$$|Lv|^2v=|v|^2 Dv,\qquad D=L^{-1}C_\mu^{-1}LC_{\mu'}.$$
Every nonzero real vector is an eigenvector of the fixed matrix $D$. Comparing two independent vectors and their sum makes $D=\rho^2 I$ with $\rho>0$. Thus $L^TL=\rho^2 I$ and $C_{\mu'}=\rho^2 L^{-1}C_\mu L$. Taking the trace and using $\Re\mu'=\Re\mu=-1/2$ gives $\rho^2=1$. Hence $L$ is a rotation or reflection, and $\mu'$ is $\mu$ or $\bar\mu$. This proves necessity in the entire declared class; it does not assert that every higher jet can be realized by a gauge.

Factor $G=L H$, $DH(0)=I$, so $F_L=L^{-1}FL$ and $F'=H^{-1}F_LH$. Rotations and reflections preserve the displayed NF6 shape: under $L(v)=\lambda v$, $|\lambda|=1$, the coefficients are $\mu_L=\mu$, $A_L=A$, $B_L=\lambda^{-6}B_0$; under $L(v)=\lambda\bar v$, they are $\mu_L=\bar\mu$, $A_L=\bar A$, $B_L=\lambda^6\bar B_0$. For $H$ the corrected #477/#479 identity-linear result applies (conjugate the coordinates back in the reflection case):
$$H(v)=v+\alpha v^2\bar v+O(|v|^5),\quad
\mu'=\mu_L,\quad A'=A_L+\mu_L\bar\alpha-\alpha\bar\mu_L,\quad B'_0=B_L.$$
The change in $A_L$ is purely imaginary. Thus
$$c=|\mu|^2+2\Re A-1=29/216,\qquad
\Omega=6|\Im\mu|=4\sqrt3,\qquad |B_0|$$
are invariant throughout this normalized category. For transported tails put $q_n=|z_n|^2$, $r_n=|v_n|^2$, $z_n=G(v_n)$, $d=2\Re\alpha$. Orthogonality of $L$ and the absence of quadratic/quartic terms of $H$ give
$$q_n=r_n+d r_n^2+O(r_n^3),\qquad r_n^{-1}=q_n^{-1}+d+O(q_n).$$
In particular, the reciprocal change is a single constant plus a vanishing remainder, not equality of moving weights. No finite radius or owner numerical error constant is transferred.

## 3. Exact orbit tail used by the construction

Here $\tau=-\Im\mu$ is signed (it is positive in the original chart), $\omega=6\tau$ and $\Omega=|\omega|$. Let $b_n=q_n^{-1}$ and choose a continuous-increment angle lift along the late orbit. Dividing the actual jet by $z$ gives
$$F(z)/z=1+\mu q+(A+B_0e^{-6i\Theta})q^2+O(q^3).$$
Squaring and taking a reciprocal yields
$$b_{n+1}-b_n=1-c q_n-2\Re(B_0e^{-6i\Theta_n})q_n+O(q_n^2),\qquad
\Theta_{n+1}-\Theta_n=-\tau q_n+O(q_n^2).$$
The angle relation follows from the small argument of the quotient near 1. The error estimates hold uniformly in angle on a sufficiently small disk in each chart; no common numerical remainder constant is needed. The leading negative radial increment gives $0<q_{n+1}\le q_n-q_n^2/2$ for a sufficiently late tail. This also follows from the certified row-A contraction in the original chart. Thus $q_n=O(n^{-1})$ and $b_n=n+O(\log n)$ by summing $b_{n+1}-b_n=1+O(q_n)$. Hence $q_n=n^{-1}+O((1+\log n)n^{-2})$.

As in SD-007, the increments of $\Theta_n+\tau\log n$ are summable with tail $O((1+\log n)/n)$. Therefore $\Theta_n=\theta_*-\tau\log n+O((1+\log n)/n)$ (phase modulo $2\pi$). Substitute in the reciprocal increment; relative to
$$1-c/n-2\Re(B_0e^{-6i\theta_*}n^{-1+i\omega})$$
the error is $O((1+\log n)n^{-2})$. Comparing sums of $x^{-1}$ and $x^{-1+i\omega}$ to their integrals on unit intervals has a limiting difference with tail $O(1/n)$ because their derivatives are integrable. The result is
$$b_n=n-c\log n+C-2\Re(\mathcal B n^{i\omega})+O((1+\log n)/n),\qquad
\mathcal B=\frac{B_0e^{-6i\theta_*}}{i\omega}.$$
Constants and the phase may depend on the start; no uniformity across all starts is asserted. The derivation is valid also with the conjugated sign of $\omega$, and with $B_0=0$ for the control. This proof uses only the NF6 form, real-analytic local remainder and contraction, rederives the needed portion of the reviewed SD-007 tail, and does not require the unanswered RECOG invariance claim or import of its finite-time drift bounds.

## 4. All-index exact weight and strict invariance

Set $N_j=\lfloor\exp(2\pi j/\Omega)+1/2\rfloor$. For each positive integer $m$ define the **two-scale reciprocal weight**
$$W_m(F,z_0)=\lim_{j\to\infty}
\left[b_{mN_j}-b_{N_j}-(m-1)N_j+c\log m\right].$$
This is a fixed rule on the actual orbit tail. The grid is determined by the block clock and the invariant frequency **together with an explicitly chosen phase-zero convention**; rounding is asymptotically immaterial. Equivalently any positive integer sequence tending to infinity with $N_j^{i\omega}\to1$ gives the same limit. The phase-zero scale is part of this rule, not a transported coordinate mark. No uniqueness among possible invariant weights or phase selections is claimed.

Substitution of the exact-map tail cancels the orbit constant $C$ and yields for every $m\ge1$
$$W_m=-2\Re\left(\mathcal B(m^{i\omega}-1)\right).$$
This is a consequence of the definition, not an independently fitted sequence. In particular $W_1=0$ and $|W_m|\le4|\mathcal B|$. The expression in the limit has error tending to zero for each fixed $m$; no interchange with an unbounded family of $m$ is used. It is defined on all original admitted O3 starts with a nonzero contracting tail, and on all their admitted transformed tails. It is not defined at the fixed point itself.

For every admitted $G$ the two orbit representations have the same $c,\Omega$, hence the same grid. On the common tail $b'_n-b_n=d+o(1)$ by §2. Subtracting at indices $mN_j$ and $N_j$ cancels $d$, giving exact equality of the limiting weights for **each** $m$. If the start is shifted by a fixed integer $k$ along the same orbit, then $b_{n+k}-b_n\to k$ from the unit reciprocal increment; the same cancellation proves independence of that shift. This handles finite truncation of the orbit or choosing any starting index in the common late tail, without defining arbitrary early weights. In particular for actual conjugate starts in common local domains,
$$W_m(F',G^{-1}z_0)=W_m(F,z_0)\quad\text{for all }m\ge1.$$
This proves strict weight equality in the declared analytic category including rotations, reflections and every identity-linear shape-preserving change. It is not merely equality of boundary signatures. It does not claim invariance of $b_n$ itself. As required by #484, the resulting nonconstant sequence is not shift-covariant in its weight index: its start-shift invariance is a different property.

**Phase convention (review 6278331316 R2).** To describe the convention without a hidden orientation choice, use $\Omega=|\omega|$ and the positive-frequency amplitude $\mathcal B_+=\mathcal B$ if $\omega>0$, $\mathcal B_+=\overline{\mathcal B}$ if $\omega<0$. The reviewed reflection law conjugates $\mathcal B$ and reverses the sign of $\omega$, so $\mathcal B_+$ is unchanged under reflection. More generally the same constant-cancellation proof works with any fixed phase $\phi$ modulo $2\pi$ and grid $N_j(\phi)=\lfloor\exp((2\pi j+\phi)/\Omega)+1/2\rfloor$. The resulting exact weights are
$W_m^{(\phi)}=-2\Re\left(\mathcal B_+e^{i\phi}(m^{i\Omega}-1)\right).$
In the signed-frequency convention the grid contributes $e^{i\,\mathrm{sgn}(\omega)\phi}$, not always $e^{i\phi}$; this distinction is needed for reflection invariance. The present candidate is $\phi=0$. No mathematical necessity for that particular phase selection is shown.

Define the formal local generating function $L(u)=\sum_{m\ge1}W_m u^m/m$ and $Z(u)=\exp L(u)$. Every coefficient is fixed by the same rule, and the whole formal $Z$ is invariant. Boundedness gives analytic series on $|u|<1$. One may write
$$L(u)=(\mathcal B+\bar{\mathcal B})\operatorname{Li}_1(u)-\mathcal B\operatorname{Li}_{1-i\omega}(u)-\bar{\mathcal B}\operatorname{Li}_{1+i\omega}(u),$$
using only the defining power series for each polylogarithm, not a continuation theorem. This is a generating function of real, potentially signed renormalized reciprocal differences, not a positive counting measure or orbit visitation count.

## 5. Structural test: exact scale recurrence and nonzero Hankel determinant

The two-scale definition derives the weight sequence from the reciprocal orbit limit, with frequency fixed by the cubic owner coefficient. The following structural identities hold for its resulting harmonic sequence; they do not themselves prove information beyond the asymptotic invariant. For any integer scale $r\ge2$ and index $m\ge1$, put
$$\vartheta_r=\omega\log r,\quad
D_j=W_{r^{j+1}m}-W_{r^jm},\quad
\xi=-\mathcal B m^{i\omega}(r^{i\omega}-1).$$
Then $D_j=\xi e^{ij\vartheta_r}+\bar\xi e^{-ij\vartheta_r}$. Hence, for all $j\ge0$,
$$D_{j+2}-2\cos\vartheta_r D_{j+1}+D_j=0,\qquad
D_jD_{j+2}-D_{j+1}^2=-4|\xi|^2\sin^2\vartheta_r.$$
The determinant identity follows by expanding: the square terms cancel, leaving $2|\xi|^2(\cos2\vartheta_r-1)$. For $r=2$, $2/3<\log2<3/4$ by midpoint and trapezoid bounds on the integral of $1/x$ on $[1,2]$, and $5/3<\sqrt3<7/4$. Thus $\pi<|\vartheta_2|<2\pi$, so both $\sin\vartheta_2$ and $e^{i\vartheta_2}-1$ are nonzero. Because the owner $B_0\ne0$, the displayed determinant is strictly negative. It is independent of start and $m,j$ for the fixed scale, since $|\xi|=|B_0||r^{i\omega}-1|/\Omega$. The difference recurrence genuinely has two modes, not a constant or one-mode rule. This also proves nonconstancy of $W_m$.

There is an exact generating-series functional relation. On a formal series $\sum_{m\ge1}a_m u^m$ define the coefficient operator $\mathscr D_r$ by $\mathscr D_r(\sum a_m u^m)=r\sum_{m\ge1}a_{rm}u^m$. On $L$ it replaces $W_m$ by $W_{rm}$. With the identity operator denoted by $I$ (unrelated to the identity of the cascade field),
$$(\mathscr D_r-I)(\mathscr D_r^2-2\cos\vartheta_r\,\mathscr D_r+I)L=0.$$
This follows by applying the difference recurrence coefficientwise; no fractional power of $u$ or branch convention is needed. The recurrence, determinant identity and functional relation are exact, but hold automatically for any sequence of the form $a+2\Re(\xi m^{i\omega})$ on the geometric scale. They cannot by themselves distinguish an orbit-limit construction from a lookup that substitutes its asymptotic amplitude into a formula.

**Information-equivalence check (review 6278331316 R1).** Fix the owner frequency $\Omega=4\sqrt3$ and phase convention $\phi=0$. Write $\theta_r=\Omega\log r$. The map
$\mathcal B_+\longmapsto(W_2,W_3)=-2\left(\Re[\mathcal B_+(e^{i\theta_2}-1)],\ \Re[\mathcal B_+(e^{i\theta_3}-1)]\right)$
is invertible as a real-linear map on complex amplitudes. To see the required independence exactly, midpoint/trapezoid bounds for the integral of $1/x$ give $2/3<\log 2<3/4$ and $2/5<\log(3/2)<5/12$. Using $5/3<\sqrt3<7/4$ and $3<\pi<22/7$, it follows that $\pi<\theta_2<2\pi$, $2\pi<\theta_3<3\pi$ and $0<\theta_3-\theta_2<\pi$. The identity $e^{i\theta}-1=2i e^{i\theta/2}\sin(\theta/2)$ then shows that the two nonzero complex factors are real-linearly independent. Thus $W_2,W_3$ recover $\mathcal B_+$ uniquely, and that amplitude determines the entire weight sequence and $Z$ at the fixed frequency. These are two real linear coordinates for one complex amplitude; on the actual pinned map the modulus is fixed, $|\mathcal B_+|=|B_0|/\Omega$, so only its phase varies independently between starts. The nonzero dyadic Hankel determinant is equivalent here to $B_0\ne0$, not an additional orbit invariant. The genuinely new part relative to #486 is the limit rule on the actual orbit and its all-index gauge equality, not extra information in its closed-form harmonic sequence. Whether this construction satisfies the intended non-lookup gate remains a PI scientific decision.

**Negative and distinctness controls.** For the normalized NF6 control with $B_0=0$, keeping the cubic and isotropic quintic coefficients and arbitrary $O(|z|^7)$ remainder, the same written argument gives $\mathcal B=0$, every $W_m=0$, $Z=1$, and zero determinant. Thus the nonzero determinant specifically witnesses the certified sixth harmonic in this family, rather than just the linear part or contraction coefficient. This does not classify all higher-order effects. For the actual map the proof of #486 shows that the phase of $\mathcal B$ takes every value on each sufficiently small circle of original starts. Since $2^{i\omega}-1\ne0$, $W_2$ varies with those starts. The full generating function is genuinely orbit-dependent, not a germ-only fixed-point multiplicity zeta; its strict gauge equality is for transported starts, not equality across all starts. No identification of this weight with physical events or a transfer operator is implied.

## 6. Gate audit and exact remaining decision

| Strict B1-0 test | What is established for this precise candidate |
|---|---|
| (i) Whole-weight invariance | All-index equality for every conjugacy of the declared normalized analytic NF6 category, including both orthogonal linear orientations and common transported tails. The final category itself still needs an explicit PI/owner decision. |
| (ii) Native local data | The rule uses the actual six-step O3 reciprocal orbit and the invariant normalized cubic/isotropic quintic data; existence and nontriviality follow from the pinned NF6 form and contraction, not imported raw averages or an auxiliary metric. |
| (iii) Non-lookup structure | **UNDECIDED / PI judgment.** Derived from an actual-orbit limit rule, but informationally equivalent to $\mathcal B_+$ at the fixed frequency and phase convention. The exact dilation recurrence, Hankel determinant, functional relation and zero-harmonic control verify the harmonic shape, not independent information or a non-lookup PASS. |

The construction is nonstationary, uses the entire asymptotic local contracting orbit (not a finite moving-point observable), can have signed weights, and depends on the start. It therefore is not the previous failed radial weight, a new all-order formal normalizer, or a germ-only invariant. It obeys the strict invariance requirement without weakening it to a boundary equivalence. The class definition and all-index proof are explicit. Do **not** substitute a different object merely to obtain closure. The PI and owner must still settle whether normalized NF6 analytic representations constitute the required full gauge class, whether the actual-orbit asymptotic scale rule is admissible for B1, whether phase zero (or another explicitly fixed phase) is scientifically justified, and whether the intended native/structural objective is met despite the information equivalence in §5. A later edition would have to restate the precise B1 question and assumptions. No arbitrary-conjugacy or all-formal-gauge orbit statement, no uniqueness of a strict weight, no proof of absence of other invariants, no RECOG owner answer, no physical or global Ruelle/periodic-point interpretation.

## 7. Executed evidence and review boundary

New native local standard-library exact algebra check: evidence/dzt/b1_two_scale/dzt_b1_two_scale_algebra_check.py (SHA-256 121ff347c974261f696525bb219bd2e97f69296d2f584a63c4303a2569930e31, Git blob b2080037a36e6f9cfbf9fa58ade6b441243a524a); output dzt_b1_two_scale_algebra_check_output.txt (SHA-256 e558ae8556ae2fe06cba5a00a09f8cbe88cdba5f185be3c62c2033d7d05d2cbc, blob 3fae4e7058841a9a7c6c7981c82d6095305b83b2). Run: python -I dzt_b1_two_scale_algebra_check.py; exit 0. Integer Laurent-polynomial coefficient arithmetic with independent constant and harmonic amplitudes and an invertible formal scale variable. For eight shifts, second-order difference recurrence, Hankel determinant and cubic weight recurrence all pass; reversed recurrence-sign controls are rejected in all eight. Repository blob identities checked against the executed bytes. This checks the algebraic identities, not the analytic limit, chart classification or unknown higher Taylor terms. The latter are established by the written arguments. No numerical exact-map orbit experiment or native whole-repository suite claimed. **Dated reproduction, 10 December 2026:** this owner reconstructed the pinned source in a local directory, verified its Git blob and SHA-256 before executing it in Python 3.13.5 with `-I`, and obtained exit 0, empty stderr and the exact archived stdout blob and SHA-256 above. This is a new confirmed execution, not verification of the historical execution trace. The reviewer independently reports a byte-identical certificate rerun and a truncated-jet model check in review 6278331316; the latter is not an archived exact-map experiment.

Cross-author mathematics ACCEPT SCOPED at 6a032486 (review 6278331316). This revision addresses R1 (information equivalence and gate (iii) undecided) and R2 (explicit phase convention, with signed-frequency reflection orientation); request exact-head receiving of this delta. The accepted core proof and certificate files are unchanged. Prior SD-007/013, #477/#479 and #486 authorship/exposure must remain disclosed; the owner is not an independent reviewer of the owner's new proof, and no fresh independent review of the earlier jointly checked observations is implied. This is not an external novelty assertion or a request for a partial-result edition. No grade/RID allocation, adopted weight, pipe-state change, DSN edit, B1/B2 closure, merge or tag.
