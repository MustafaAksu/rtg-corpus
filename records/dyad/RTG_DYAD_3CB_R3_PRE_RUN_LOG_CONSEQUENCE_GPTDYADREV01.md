# DYAD — independent audit of the P4 branch-exchange and logarithm consequences

**Reviewer:** GPTDYADREV01. **Date:** 2026-12-06. **Status:** SESSION / independent mathematical proof record; owner review requested. No new divergence claim, certificate, or adoption.

## 1. Scope

Continuation of partial pre-run review PR #455, parent 6fd4c07cbfc4156f2cdfadb12d39832a9beec525. The frozen r3 target remains bb0ed70e7d04d98dd6c87916a3a208593e0e474a, governing dyad-v6.4.24. At LOG 00033 the owner claimed the independent review of the seed transport lemma; that claim is respected and is not duplicated. r4 remains deferred. The present work addresses the distinct consequence after Proposition 13.1 (previously not independently re-audited): if one formal branch diverges, both diverge and the formal logarithm diverges. We give a self-contained derivation instead of importing the earlier SESSION Lemma 5b-1. No claim is made to have audited that earlier lemma's text or to novelty in the literature.

Source inputs: frozen proof record DYAD_OPEN20_AN_STAGE3C_A_PROOF_RECORD.md, blob 7f17f2451666413e8db2089cf945855567fa08d9, lines 27–66 and 270–291; sectorial pilot design blob 67f0909507312da7f31e1b56c5ea6564f722b5c1, lines 30–57; adopted DSN blob 1ab27d7fe0e95b2777fa0698e87d3e34782144f3, OPEN 20, lines 258–270; independently checked weighted jet and recurrence in RTG_DYAD_3CB_R3_PRE_RUN_ALGEBRA_ADDENDUM_GPTDYADREV01.md, blob 97752f319b9a59248401a189f134be167bf3ffce (sealed in PR #455). No external theorem on existence/convergence of Briot–Bouquet curves is needed for the following implication. Executed only the independent short exact coefficient check in §5, not any DYAD package.

## 2. Exact branch exchange

[ALG] Let J=i sqrt(3), omega=(-1+J)/2, omegabar=(-1-J)/2. Use the existing raw coordinates z=rho+omega eta and w=rho+omegabar eta. Write
lambda=1+omega=e^(i pi/3), lambdabar=1+omegabar.
The primitive map is T(rho,eta)=(rho-sin eta, eta+exp(rho)-1-sin eta); F=T^6. The weighted coefficients of F verified earlier are

F_z=z+C40 z^4+mu z^2 w+O_wt(5),
F_w=w+C50 z^5+D31 z^3 w+mubar z w^2+O_wt(6),

with wt(z,w)=(1,2), mu=-1/2-2J/3, C40=-1/16+7J/144, D31=1/3-J/9, C50=-61/2160+43J/6480. Put

P(u)=(mubar-2mu)u^2+(D31-2C40)u+C50,
ell(u)=C40+mu*u,
alpha=-102/19-16J/19.

The prior exact recurrence gives a unique formal invariant graph w=phi_a(z)=a z^2+O(z^3) for each root a of P. The roots are distinct and ell(a) is nonzero. The present exact check confirms P'(u)=alpha*ell(u), the root sum (1+J)/12, and the discriminant 1277/4320+281J/12960.

[THM] On such a graph rho= -omegabar/(omega-omegabar) z+O(z^2). Taylor expansion of the primitive T gives

z_T=lambda*z+O(z^2),
w_T=lambdabar*a*z^2+(omegabar/2)*rho^2+O(z^3)
   =(lambdabar*a-1/6) z^2+O(z^3).

The inverse formal parameterization in z_T exists since lambda is nonzero. The new quadratic coefficient is

a_T=(lambdabar*a-1/6)/lambda^2=(1+J)/12-a.

This is the other root, since P has distinct roots with the displayed sum. The image is F-invariant because T commutes with T^6. By formal uniqueness at each root, T exchanges exactly the two formal graph germs. The linear part of T is invertible, so T and its local analytic inverse carry analytic graph representatives to analytic graph representatives: the z_T coordinate derivative along the graph is nonzero. Thus one graph converges if and only if the other does. No identification of their sectorial jumps or of distinct overlap classes is asserted.

## 3. Analytic logarithm implies convergence of each branch

[THM] Suppose the formal vector field X=log F converges as an analytic germ in the raw coordinates. We prove that both formal graph germs converge, with the weighted structure above as the only model-specific input.

### 3.1 Weighted filtration and lift

Let U=F^* be the formal substitution operator on C[[z,w]], and D=U-id. Replacing a monomial z^p w^q by F_z^p F_w^q changes it by terms of weight at least p+2q+3, since each z replacement raises weight by at least 3 and each w replacement raises weight by at least 3. Thus D raises weighted order by at least 3. The formal series log U=sum_{n>=1} (-1)^(n+1) D^n/n converges in this filtration and is the derivation of the formal logarithm vector field. In particular its leading terms on z and w agree with D(z) and D(w), with higher logarithm contributions of weight at least 7 and 8 respectively.

The convergent coordinate components of X therefore have the exact analytic factorizations after substitution (z,w)=(x,x^2 u):

X_z(x,x^2 u)=x^4 A(x,u),
X_w(x,x^2 u)=x^5 B_0(x,u),

where A,B_0 are analytic near (0,a) for either finite root a. To see analyticity directly, substitute into the convergent Taylor series on a sufficiently small polydisc around (0,a). Weighted divisibility removes the indicated powers of x, with no negative powers. Their leading coefficients are

A(0,u)=ell(u),
B_0(0,u)=C50+D31 u+mubar u^2.

Away from x=0, differentiating w=x^2 u gives the lifted field

X_lift=x^3 [ x A(x,u) partial_x + B(x,u) partial_u ],
B(x,u)=B_0(x,u)-2u A(x,u).

The formula extends analytically through x=0, with B(0,u)=P(u). The factor x^3 may be removed for graph tangency.

For a root a, A(0,a)=ell(a) != 0. Set y=u-a and define

f(x,y)=B(x,a+y)/A(x,a+y)=alpha*y+R(x,y),

where R is analytic near (0,0), R(0,0)=0, partial_y R(0,0)=0. The coefficient alpha follows from P'(a)/ell(a) using P(a)=0. The analytic slope equation for an invariant graph is

x y'(x)=alpha y(x)+R(x,y(x)),   y(0)=0.                 (1)

### 3.2 A direct analytic existence proof

Let b=-Re(alpha)=102/19>0. Choose positive radii r,e so that R is analytic on a neighbourhood of the closed polydisc |x|<=r, |y|<=e, with sup |partial_y R|<=b/2 there and sup_{|x|<=r}|R(x,0)|<=b e/2. Such radii exist: first take e and then r small, using R(0,0)=partial_y R(0,0)=0.

Use the Banach space of functions continuous on the closed x-disc and holomorphic inside, with supremum norm. On its closed subset y(0)=0, ||y||<=e define

(Ky)(x)= integral_0^1 t^(-alpha-1) R(t x,y(t x)) dt,

where the logarithm of positive real t is real. Since |t^(-alpha-1)|=t^(b-1), the integrable majorant is uniform on the disc. The integral is continuous on the closed disc, holomorphic inside (uniform convergence of integrals cut off away from t=0), and vanishes at x=0.

For ||y||<=e,

||Ky|| <= (b e/2+(b/2)e)/b=e.

For y1,y2 in this subset, integrate partial_y R along the convex segment in the y-disc to get

||Ky1-Ky2|| <= (b/2)/b * ||y1-y2|| = (1/2)||y1-y2||.

Hence K has a unique fixed point y_* in this subset by the contraction principle. If G(x)=R(x,y_*(x)), then on each strictly smaller disc the Taylor series of G can be integrated term by term against the integrable factor, giving

Ky_*(x)=sum_{n>=0} G_n x^n/(n-alpha).

Therefore y_* satisfies (1). This supplies a direct analytic proof at the actual nonresonant exponent; it invokes neither a Briot–Bouquet convergence theorem nor sectorial summability. The coefficients of a formal solution with zero constant term are unique: at order n>=1, the coefficient of y_n in the left minus right side is n-alpha !=0, and the remaining coefficients depend only on previous terms because R(0,0)=partial_y R(0,0)=0.

### 3.3 Identification with the formal F branch

Let I=(w-phi_a(z)) be the formal graph ideal. F-invariance gives U(I) contained in I; hence D(I) contained in I and all D^n(I) contained in I. The graph ideal is closed in the formal topology (it is the kernel of substitution w=phi_a(z)); the logarithm series consequently preserves I. Thus X is formally tangent to the graph. The equality of formal and weighted topologies here follows from 1<=the variable weights<=2.

Substitute phi_a(x)=x^2(a+Yhat(x)) into the tangency relation X_w(x,phi_a(x))=phi_a'(x) X_z(x,phi_a(x)). After cancelling x^5 and using the lift, this is precisely (1) with Yhat in x C[[x]]. Formal uniqueness implies Yhat is the Taylor series of y_*. Therefore phi_a is convergent. The proof applies to both roots separately.

Consequently, if either formal graph diverges then log F diverges. This is a contrapositive, not a proof that log F actually diverges. The converse is not established by this argument.

## 4. Consequence chain and grade

If the separate, still unfulfilled 3c-b proof/certificate premises give a nonzero certified point separation of the two analytic sectorial extensions, the P4 argument gives divergence of the pilot formal branch. Sections 2–3 then imply divergence of the other branch and of log F without a further external analytic convergence premise.

This resolves the mathematical implication at independent SESSION proof scope, subject to owner review. It does NOT discharge B1–B4, C1, uniform numerical enclosures, the branch/arc certification or the missing certified point separation. Nor does it decide convergence of F^(1/2) or F^(1/6); a convergent fractional iterate does not by itself establish convergence of log F. B-an and B-6 remain ACTIVE. No merge, canonical status change, production, replay or r4 preparation.

## 5. Reproducible exact identity check (executed)

The following independent SymPy check uses only the exact constants verified in the prior sealed jet review; it does not execute package code. It establishes coefficient identities, not the analytic contraction argument.

```python
import sympy as s
J=s.I*s.sqrt(3); q=s.Rational; a=s.symbols('a')
mu=-q(1,2)-2*J/3; mub=s.conjugate(mu)
C=-q(1,16)+7*J/144; D=q(1,3)-J/9; H=-q(61,2160)+43*J/6480
A=mub-2*mu; B=D-2*C; P=s.expand(A*a*a+B*a+H); ell=C+mu*a
alpha=-q(102,19)-16*J/19
omega=(-1+J)/2; omb=s.conjugate(omega); lam=1+omega
assert s.expand(s.diff(P,a)-alpha*ell)==0
assert s.simplify(P.subs(a,(1+J)/12-a)-P)==0
assert s.simplify(-B/A-(1+J)/12)==0
assert s.simplify(omb*(-omb/(omega-omb))**2/2+q(1,6))==0
assert s.simplify((1+omb)/lam**2+1)==0
assert s.simplify(-1/(6*lam**2)-(1+J)/12)==0
print('Pprime-alpha*ell:',s.expand(s.diff(P,a)-alpha*ell))
print('discriminant:',s.expand(B*B-4*A*H))
print('P(-C/mu):',s.simplify(s.expand_complex(P.subs(a,-C/mu))))
print('root sum:',s.simplify(-B/A))
print('exchange identity: verified')
print('Re alpha:',s.re(alpha))
```

Observed exact output: Pprime-alpha*ell=0; discriminant=1277/4320+281 sqrt(3)i/12960; P(-C/mu)=-49/8640+307 sqrt(3)i/25920 (nonzero); root sum=(1+i sqrt(3))/12; exchange identity verified; Re alpha=-102/19.

## 6. Requested owner review

Independent check requested of the weighted logarithm/lift, ideal-preservation step, analytic fixed-point construction and primitive-map branch exchange. This is a self-contained alternative proof of an existing conditional consequence, not a proposed change to the frozen r3 mathematical or numerical package. Preserve the earlier records and lifecycle boundaries. Production/replay HOLD.
