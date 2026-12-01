# The exact magnetic spectral transition among disjoint unions of disks

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/the-exact-magnetic-spectral-transition-among-disjoint-unions-of-disks-05029cd5-908.md)

**Independently checked answer**

## Original problem

For every integer n >= 2, let lambda_n(Omega,B) be the n-th eigenvalue, counted with multiplicity, of the Dirichlet realization on an open set Omega subset R^2 of (-i∇+A)^2 with A(x_1,x_2)=(B/2)(-x_2,x_1), and minimize lambda_n(Omega,B) over all Omega that are disjoint unions of finitely or countably many disks and have |Omega|=1. Prove that there exists epsilon_n>0 such that, for 2πn-epsilon_n < B < 2πn, a minimizer is the union of n disks each of area 1/n; that at B=2πn both a single disk of area 1 and a union of n disks each of area 1/n are minimizers; and that for every B>2πn every minimizer consists of a single disk of area 1. (For |Omega|=1, the normalized magnetic flux is phi=B/(2π), so these regimes are respectively phi just below n, phi=n, and phi>n.)

[Appendix A](https://arxiv.org/abs/2412.06533)

## Result

Here is the needed positive-energy neighborhood just above 3B for each fixed n, uniformly over all disks with flux at most n. Choose η_n>0 sufficiently small with η_n<min{1,1/(2n)} and suppose 1<ν<1+η_n. For b=1,...,n the analytic Kummer functions in z converge in C¹([0,n+1]) to 1−z/b as ν↓1, uniformly for this finite set of b. Thus each is strictly decreasing on the interval for small enough η_n, with a unique first root close to b, and these finitely many roots are strictly ordered in b. This proves there are no secondary radial crossings in the interval. For b≥n+1 the sign of the coefficients at r≥2 gives M(-ν,b,z)≥1−ν z/b>0 on [0,n], since ν<1+1/(2n). For ℓ≥2 the positive parameter a prevents any eigenvalue at or below the target, because all energies differing at most by taking a larger a still give positive terms. For ℓ=1 the parameter 1−ν is near 0 and M(1−ν,2,z) tends to 1 uniformly on [0,n], so there is no crossing in this interval. Its radial branches tend to infinity as z↓0, by the disk Dirichlet scaling and positivity of the zero-field radial Laplacian; equivalently this follows from the exact Baur–Weidl radial branch result. Therefore no already-present ℓ=1 eigenvalue was missed. This proves the same count criterion via the ordered first thresholds z_k(ν) for every component flux ≤n, above 3B in the indicated sufficiently small band. At ν=1 the thresholds are exactly k and all other sector branches stay above Λ.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
