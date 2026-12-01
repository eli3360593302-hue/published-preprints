# A two-gap counterexample to the disk Steklov–Neumann minimizer conjecture

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/a-two-gap-counterexample-to-the-disk-steklov-neumann-minimizer-conjecture-4e9ab74f-bcd.md)

**Independently checked answer**

## Original problem

Let D = {x in R^2 : |x| < 1} with boundary S^1, and fix k >= 1 and alpha in (0,1]. For a measurable Gamma_S subset S^1 with |Gamma_S| = 2 pi alpha and Gamma_N = S^1 \ Gamma_S, let sigma_k(Gamma_S) be the k-th positive eigenvalue, counted with multiplicity, of Delta u = 0 in D, partial_n u = sigma u on Gamma_S, and partial_n u = 0 on Gamma_N. Let A_alpha = {rho in L^infty(S^1) : 0 <= rho <= 1 a.e. and integral_{S^1} rho ds = 2 pi alpha}, and let lambda_k(rho) be the k-th positive eigenvalue of Delta u = 0 in D and partial_n u = lambda rho u on S^1. Define sigma_{k,alpha}^▽ = inf_{Gamma_S subset S^1, |Gamma_S|=2 pi alpha} sigma_k(Gamma_S) and lambda_{k,alpha}^▽ = inf_{rho in A_alpha} lambda_k(rho). If I_alpha^{k+1} is the union of the k+1 arcs [pi(2l-alpha)/(k+1), pi(2l+alpha)/(k+1)] of S^1 for l = 1,...,k+1, prove that sigma_k(I_alpha^{k+1}) = sigma_{k,alpha}^▽ = lambda_{k,alpha}^▽.

[Section 5.1, Minimizers for the disk](https://arxiv.org/abs/2509.15975v2)

## Result

The conjecture is false for $k=2$. Fix $0<\delta\le e^{-4000}$ and $\alpha=1-\delta/(2\pi)$. Let $G_2$ consist of two Neumann arcs of length $\delta/2$ centered at angles 0 and $\pi/2$. Let $G_3$ consist of three Neumann arcs of length $\delta/3$ at equally spaced angles. The latter is the complement of the proposed three-arc Steklov set, up to rotation. Set $\rho_m=\mathbf 1_{\mathbb S^1\setminus G_m}$, $m=2,3$. Then

$$
\lambda_2(\rho_2)<\lambda_2(\rho_3).
$$

Thus the witness violates the proposed optimum within its original discrete admissible class, and therefore within the relaxed class. Arc endpoints are immaterial to the weak eigenproblem. The specific value $\delta=e^{-4000}$ is a certified witness.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
