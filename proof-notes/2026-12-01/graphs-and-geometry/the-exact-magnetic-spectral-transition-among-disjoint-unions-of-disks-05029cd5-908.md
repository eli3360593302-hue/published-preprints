# The exact magnetic spectral transition among disjoint unions of disks

[Research question card](../../../problems/graphs-and-geometry/the-exact-magnetic-spectral-transition-among-disjoint-unions-of-disks-05029cd5-908.md)

## Original problem

For every integer n >= 2, let lambda_n(Omega,B) be the n-th eigenvalue, counted with multiplicity, of the Dirichlet realization on an open set Omega subset R^2 of (-i∇+A)^2 with A(x_1,x_2)=(B/2)(-x_2,x_1), and minimize lambda_n(Omega,B) over all Omega that are disjoint unions of finitely or countably many disks and have |Omega|=1. Prove that there exists epsilon_n>0 such that, for 2πn-epsilon_n < B < 2πn, a minimizer is the union of n disks each of area 1/n; that at B=2πn both a single disk of area 1 and a union of n disks each of area 1/n are minimizers; and that for every B>2πn every minimizer consists of a single disk of area 1. (For |Omega|=1, the normalized magnetic flux is phi=B/(2π), so these regimes are respectively phi just below n, phi=n, and phi>n.)

[Appendix A](https://arxiv.org/abs/2412.06533)

## Result

Here is the needed positive-energy neighborhood just above 3B for each fixed n, uniformly over all disks with flux at most n. Choose η_n>0 sufficiently small with η_n<min{1,1/(2n)} and suppose 1<ν<1+η_n. For b=1,...,n the analytic Kummer functions in z converge in C¹([0,n+1]) to 1−z/b as ν↓1, uniformly for this finite set of b. Thus each is strictly decreasing on the interval for small enough η_n, with a unique first root close to b, and these finitely many roots are strictly ordered in b. This proves there are no secondary radial crossings in the interval. For b≥n+1 the sign of the coefficients at r≥2 gives M(-ν,b,z)≥1−ν z/b>0 on [0,n], since ν<1+1/(2n). For ℓ≥2 the positive parameter a prevents any eigenvalue at or below the target, because all energies differing at most by taking a larger a still give positive terms. For ℓ=1 the parameter 1−ν is near 0 and M(1−ν,2,z) tends to 1 uniformly on [0,n], so there is no crossing in this interval. Its radial branches tend to infinity as z↓0, by the disk Dirichlet scaling and positivity of the zero-field radial Laplacian; equivalently this follows from the exact Baur–Weidl radial branch result. Therefore no already-present ℓ=1 eigenvalue was missed. This proves the same count criterion via the ordered first thresholds z_k(ν) for every component flux ≤n, above 3B in the indicated sufficiently small band. At ν=1 the thresholds are exactly k and all other sector branches stay above Λ.

## Proof and verification

Original problem: Matthias Baur, Numerical optimization of eigenvalues of the planar magnetic Dirichlet Laplacian with constant magnetic field, J. Math. Phys. 66 (2025), 072104, DOI 10.1063/5.0253311, arXiv:2412.06533v2 Appendix A, last two paragraphs after Figure 13, https://arxiv.org/html/2412.06533v2#A1. The three numerical predictions concern every integer n≥2 and unions of arbitrarily many disjoint disks of total area 1. This is separate from §4.2's all-domain conjectures. We prove the prediction and classify all critical ties by integer partitions.

**Scope.** 任意 n≥2，面积 1 的有限或可数不交圆盘并。磁通略低于 n 恰由 n 个等面积盘达到最小，磁通等于 n 时恰由 n 的整数分拆所对应的盘面积组达到，磁通严格大于 n 时恰由单盘达到。所有取等形状可任意平移各互不相交分支。

## 1. Disk flux thresholds and their order

The total normalized flux is φ=B/(2π); a disk of area t has flux z=φ t=BR²/2. We work in the regimes near or above φ=n, so B>0. At energy Λ=B(1+2ν), the radial boundary condition for angular index ℓ∈Z is

    M(max(ℓ,0)−ν, |ℓ|+1, z)=0,
    M(a,b,z)=∑_{r≥0} (a)_r z^r / ((b)_r r!).

This is Baur's Appendix A Eq.(A.2) with its parameters (and Baur–Weidl, Anal. Math. Phys. 15 (2025), DOI 10.1007/s13324-024-01008-8, Theorem 2.1 and equation for Kummer roots). In each angular sector the radial eigenvalue branches decrease strictly and continuously with disk flux, and a positive zero in z gives a crossing of the target energy by one radial branch. The ordering via radial nodes and strictly decreasing branches is detailed in Baur–Weidl Lemma 3.1 and §§3–4. These statements also follow by the radial Sturm–Liouville principle. Translating a disk leaves the constant-field spectrum unchanged by gauge equivalence.

For 0<ν<1, sectors ℓ≥1 have positive a and thus no crossings or eigenvalues at or below Λ, since they have Landau bottom at least 3B (Baur–Weidl Theorem 2.1). For ℓ≤0 put b=|ℓ|+1≥1. All the terms of M(-ν,b,z) after the constant are negative, so there is exactly one positive zero z_b(ν) and it is the threshold for the first radial branch of that sector. At any z>0, each absolute nonconstant coefficient decreases strictly when b increases, so M(-ν,b,z) increases and z_b(ν) increases strictly with b. Thus a disk supplies k eigenvalues at or below Λ exactly when its flux is at least z_k(ν), and no radial multiplicities beyond these first branches occur in this band.

Now scale the argument by b. The series is

    M(-ν,b,b x)= 1−νx + ∑_{r≥2} [(-ν)_r/r!] x^r ∏_{j=0}^{r-1} b/(b+j).   (1)

For r≥2 each product strictly increases in b at fixed r, since it contains at least one strictly increasing positive factor b/(b+j). Thus for 0<ν<1 and x>0 the function in (1) strictly decreases in b. Its first zero z_b(ν)/b therefore strictly decreases in b. At ν=1, M(-1,b,z)=1−z/b and z_b=b. At ν∈(1,2) all coefficients in the sum in (1) are positive, so the function now strictly increases in b at each x>0. Whenever the first positive roots exist, z_b(ν)/b strictly increases in b: for b'>b the continuous M with b' is positive everywhere up to and including the first zero of the one with b. This reasoning does not assume a global angular-order result above 3B.

Here is the needed positive-energy neighborhood just above 3B for each fixed n, uniformly over all disks with flux at most n. Choose η_n>0 sufficiently small with η_n<min{1,1/(2n)} and suppose 1<ν<1+η_n. For b=1,...,n the analytic Kummer functions in z converge in C¹([0,n+1]) to 1−z/b as ν↓1, uniformly for this finite set of b. Thus each is strictly decreasing on the interval for small enough η_n, with a unique first root close to b, and these finitely many roots are strictly ordered in b. This proves there are no secondary radial crossings in the interval. For b≥n+1 the sign of the coefficients at r≥2 gives M(-ν,b,z)≥1−ν z/b>0 on [0,n], since ν<1+1/(2n). For ℓ≥2 the positive parameter a prevents any eigenvalue at or below the target, because all energies differing at most by taking a larger a still give positive terms. For ℓ=1 the parameter 1−ν is near 0 and M(1−ν,2,z) tends to 1 uniformly on [0,n], so there is no crossing in this interval. Its radial branches tend to infinity as z↓0, by the disk Dirichlet scaling and positivity of the zero-field radial Laplacian; equivalently this follows from the exact Baur–Weidl radial branch result. Therefore no already-present ℓ=1 eigenvalue was missed. This proves the same count criterion via the ordered first thresholds z_k(ν) for every component flux ≤n, above 3B in the indicated sufficiently small band. At ν=1 the thresholds are exactly k and all other sector branches stay above Λ.

For completeness both the spectrum at and below Λ on any fixed-area union and the allocation argument below apply to countable unions: the form and operator are orthogonal sums over the disjoint open disks. At any fixed energy only finitely many of these disks can contribute. Below and near our threshold this follows from the strictly positive smallest possible disk flux z_1 at that energy. More generally a small disk has divergent ground energy by diamagnetic inequality plus the ordinary Dirichlet scaling, so the disk direct sum has no hidden finite-energy spectrum from the infinitely many small pieces. For an arbitrary comparison union it is enough to allocate n eigenvalues at or below a target. That means choosing positive integers k_i summing to n on finitely many participating disks, each with flux at least z_{k_i}; extra disks or extra eigenvalues can be ignored when deriving the necessary total flux inequality.

## 2. The three regimes

**Above.** Let φ>n and take ν∈(0,1) so that z_n(ν)=φ. Such ν exists: at fixed z=φ the value of M(-ν,n,z) changes from 1 at ν=0 to 1−φ/n<0 at ν=1, and for any 0<ν<1 its positive root in z is unique. By the disk count criterion the single disk's nth eigenvalue is Λ=B(1+2ν). If a comparison union has at least n eigenvalues ≤Λ distributed with k_i<n for each participating disk, (1) gives

    ∑_i z_{k_i}(ν) > ∑_i k_i z_n(ν)/n = φ,

which exceeds its total flux. The only remaining allocation is one disk already paying z_n=φ. It occupies the whole area, so the single disk uniquely minimizes up to position.

**Exactly at.** If φ=n, at ν=1 the disk thresholds are z_k=k. A union has at least n eigenvalues ≤3B precisely when its disk fluxes are positive integers summing to n. To see necessity, allocate integers k_i summing to n and use each z_i≥k_i; since total φ=n, all these inequalities are equalities and no extra disk is possible. Conversely these allocations realize the count. The nth eigenvalue cannot be below 3B for any union: for each 0<ν<1 strict radial decrease of the first branch as a function of flux implies z_k(ν)>z_k(1)=k, so its required total exceeds n. Dirichlet eigenvalues are above B by the known Landau bound (or by the radial formula for ν≤0). This gives, at exactly B=2πn, one spectrum-minimizing area multiset for every integer partition of n, with areas k_i/n and arbitrary disjoint placements. In particular the one disk and n equal disks are both minimizers.

**Just below.** By continuous strictly decreasing dependence of the disk's ground-sector energy on its flux, if φ/n is just below 1 its energy is Λ=B(1+2ν) with 1<ν<1+η_n and z_1(ν)=φ/n. Shrink the interval if necessary so that this uniform band holds for all such φ. The n equal disks then have nth eigenvalue exactly Λ. For any competing union, the count criterion and reversed monotonicity from (1) give

    ∑_i z_{k_i}(ν) ≥ ∑_i k_i z_1(ν)=φ,

strictly if any k_i≥2. Thus attaining Λ or less requires all k_i=1 and each of those n disks to have precisely the flux φ/n. These disks have their nth eigenvalue equal to Λ, so there is no strictly better union and this is the unique area multiset of minimizers. Translating the interval of fluxes back by B=2πφ yields the requested positive ε_n.

## Prior scope

Baur's Appendix A (A.12)–(A.22) already reduces the disk-union problem to integer allocations, but explicitly leaves the full transition at the end of Appendix A without a rigorous proof. Baur–Weidl, Anal. Math. Phys. 15 (2025) Theorems 2.1–2.2, Lemma 3.1 and §4.1, DOI 10.1007/s13324-024-01008-8, provides individual disk branches and crossings at 3B and their strong-field asymptotic estimates. It gives no relative cost order across different numbers of levels in a disk at the same target energy. The sign reversal in (1) supplies precisely this comparison and the proofs for all integer partitions, also giving all ties on the threshold line. Lotoreichik–Morin, J. Geom. Anal. (2026), DOI 10.1007/s12220-026-02363-7, Thm.1, addresses strong-field asymmetry for simply connected domains and does not give this finite-flux classification. Source author publications, the source's GitHub mssopython and its exact title/identifier with equivalent flux-allocation and normalized Kummer-root aliases across arXiv, GitHub/Lean, MathDB, and clawrXiv showed no direct earlier full coverage. Same-version independent audit pending.
