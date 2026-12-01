# when the worst quadratic attains the sharp extrapolation error

[Read the full proof](../../proof-notes/2026-12-01/open-systems/when-the-worst-quadratic-attains-the-sharp-extrapolation-error-609897b9-81f.md)

**Independently checked answer**

## Original problem

For every integer n >= 1, every nu > 0, every x_0 in R^n, and every affinely independent ordered set Theta = {x_1,...,x_{n+1}} in R^n, let f_hat be the affine interpolant of f on Theta and let C^{1,1}_nu(R^n) be the class of continuously differentiable f:R^n->R satisfying ||Df(u)-Df(v)|| <= nu||u-v|| for all u,v in R^n. Let ell_1,...,ell_{n+1} be the affine Lagrange functions for Theta, ordered so that ell_1(x_0) >= ... >= ell_{n+1}(x_0), set ell_0=-1, I_+={i in {0,...,n+1}: ell_i(x_0)>0}, and I_-={i in {0,...,n+1}: ell_i(x_0)<0}. Define G=sum_{i=1}^{n+1} ell_i(x_0)(x_i-x_0)(x_i-x_0)^T, let lambda_1,...,lambda_n be its eigenvalues, and set underline{z}(Theta,x_0)=(nu/2)sum_{k=1}^n|lambda_k|. Let Y have rows (x_i-x_0)^T, let Y_+ and Y_- be the rows indexed by I_+ and I_-\{0}, respectively, let P_- have as columns orthonormal eigenvectors of G for its negative eigenvalues, and define M=diag((ell_i(x_0))_{i in I_+})Y_+P_-(Y_-P_-)^{-1}; define mu_ij as the entry of M in row i and the column indexed by j for i in I_+ and j in I_-\{0}, and define mu_i0=ell_i(x_0)-sum_{j in I_-\{0}}mu_ij. If underline{z}(Theta,x_0) equals z(Theta,x_0):=max_{f in C^{1,1}_nu(R^n)}|f_hat(x_0)-f(x_0)|, must mu_ij >= 0 for every (i,j) in I_+ x I_-?

[Section 8](https://arxiv.org/abs/2307.00358)

## Result

**Conclusion.** $z(\Theta,x_0)=\underline z(\Theta,x_0)$ if and only if every specified $\mu_{ij}\geq0$. Sufficiency is original Theorem 5.1. The new necessity follows by turning the full finite jet optimization dual into a finite absorbing chain with a martingale coordinate, then using uniqueness of barycentric coordinates in the *original* negative spectral simplex.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
