# G3-B9.11b.26 — DYAD-THM-OPEN3-SPIRAL-REM

[SESSION] DRAFT_UNAPPLIED · 2026-12-14 · GPTATLASOWN09 · CLAIM00259  
Parent d9c2719b01fc305279d9114a127839babaad9980 · freeze 41f14723bd7dab301a1e2f541476e76eadadfa99

## Disposition

Retain sole D2.L2 L376. Specify row radii, C7, punctured disks, principal increments and normalized evaluation point. Label both rows of sampled maxima as NUM only. Preserve existing RECOG and OFN uses.

[THM] DYAD v6.4.24 §6.14 L825–837. One block is T⁶. Write s=|z|>0, q=s², W=h(z), Q=|W|², B=F̂. The two errors are |S_Θ−L_Θ|≤K_Θ s⁴ and |S_Q−[S_Q]₅|≤K_Q s⁶. D(w)=|h(w)|²−|w|² and A(w)=Arg(h(w)/w) give S_Q=D(B)−D(z) and S_Θ=A(B)−A(z). Use principal block angles with intermediate winding excluded.

| r | Adopted C₇ | Adopted K_Θ | Adopted K_Q | SESSION K_Θ | SESSION K_Q |
|---|---:|---:|---:|---:|---:|
| 1/20 | 100 | 0.984 | 2.353 | 0.304714 | 1.390997 |
| 1/40 | 30 | 0.909 | 2.064 | 0.257745 | 1.255676 |

The owner static pairs (c₁,c₂) are (0.261,0.786) and (0.255,0.768), with c₃=2/3. Multiplication by (256/225)² and (256/225)³ and outward rounding of the adopted rows gives primitive pairs (1.274,3.466) and (1.177,3.041), evaluated at z=h⁻¹(W). Forward invariance follows from NF-REM. Keep q distinct from Q.

## A tighter one-block estimate

[ALG] [SESSION] This calculation uses the adopted NF6 polynomial h, jet J, and |B−J|≤C₇s⁷. It does not use any earlier SESSION improvements. For a polynomial P write M(P,t)=Σ|p_ab|t^(a+b), using the rational upper moduli in the script. Combine signed coefficients before taking moduli. All polynomial products are complete: h(J) has degree ≤30, D(J) degree ≤60, and the angular numerator below degree ≤42.

For each fixed r let β=M(J−id,r)/r+C₇r⁶, t=(1+β)r. Both endpoints J(z), B(z) lie within βs of z. Their segment avoids zero since β<1/2, and t≤1/10. Put G=M(h−id,t)/t<1/16 and G′=Σ |h_ab| (|a−1|+b)t^(a+b−2) over nonlinear terms. Then ‖DA‖≤G′/(1−G) along the segment by logarithmic differentiation. These estimates also ensure principal arguments of h(w)/w are small.

**Radial estimate.** P=D(J)−D−[S_Q]₅ starts at degree six, verified against the owner harmonics. Put D′₊(t)=Σ(a+b)|D_ab|t^(a+b−1). Segment integration gives

K_Q,required ≤ M(P,r)/r⁶ + D′₊(t) C₇ r

as a sufficient bound on the required coefficient. The second term accounts for replacing J by B.

**Angular estimate.** Define H=J(z)h(z), N=h(J(z))z−H and U=N/H. The ratio 1+U compares h(J)/J with h(z)/z. Since both lie within 1/16 of 1, the difference A(J)−A(z) equals Im Log(1+U) on the principal branch. Let

ℓ=(1−M(J−id,r)/r)(1−M(h−id,r)/r),  u=M(N,r)/(r⁵ℓ).

Then |H|≥ℓs² and |U|≤u s³<1/2 because N starts at degree five. Form the signed polynomial

V=(N conjugate(H)−conjugate(N) H)/2 − i L_Θ H conjugate(H).

It starts at degree eight. Thus |Im U−L_Θ|=|V|/|H|². The logarithm tail is at most |U|²/[2(1−|U|)]. Combining with the segment estimate gives a sufficient coefficient

M(V,r)/(r⁸ℓ²) + u²r²/[2(1−ur³)] + G′ C₇ r³/(1−G).

In both estimates the shifted modulus sums have nonnegative powers after removing the verified leading zeros, so evaluation at r bounds all 0<s≤r. The script compares the exact fractions against the six-decimal ceilings. It verifies the NF6 modulus coefficients without tolerance and separately checks the original static and primitive conversions. Rational square roots are handled exactly before applying directed bounds to irrational moduli.

## Replay and scope

[ALG] All seven inputs matched DYAD L1221–1222 SHA-256 values. The P3 certificate replay passed 18 checks, exited zero and reproduced the JSON byte for byte. Controls neg_K, neg_h2 and neg_mu each exited 1. The session harness passed 33/33 gates.

[NUM] The illustration reproduced the archived JSON byte for byte, using 4 radii × 72 angles per row. Sample maxima (angular, radial) were (0.196159,0.949296) and (0.189156,0.908657). These do not establish true suprema. The owner estimates bound majorants and the new proposals carry no optimality claim.

[OPEN] .22 and .23 theorem blocks through the proof outline match .24 L825–835. The .14 tag returned 404 UNVERIFIED. RECOG v0.3.27 L1181 imports the .23 row-A angular bound for A1c. Historical N10 L1200 records earlier non-use. Preserve OFN IMP-O10-05 edgewise lock-surface scope. No asymptotic transfer follows solely from a one-block estimate.

## Reproduction and limits

Run `python evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_spiral_rem_session_check_20261214.py` from repository root. See `evidence/atlas/corpus_review_20261130/g3b9_dyad_open3_spiral_rem_home_20261214.json` for inputs, owner replay results and the 33 session checks.

Same-session calculation using the owner's hash-pinned arithmetic kernel and NF6 reconstruction. Independent review pending. DRAFT_REFERRAL_NOT_SENT for both proposed rows. No receiver substitution, phase-law or artifact disposition, source repin, new RID, adoption or original-finding closure.

[OPEN] DYAD 48/155 draft dispositions, 107 remaining (17 claim/local, 15 lifecycle, 75 artifacts). Inherited 452 + 1 = 453/725 including three UNVERIFIED cases. Remaining 272 including RECOG 165. Zero independently reviewed or applied. Next candidate DYAD-ALG-OPEN3-PHASE-OFFSET.
