# The exact corner coefficient of the singular Toeplitz-cycle max-det path

**Independently checked answer**

## Original problem

For every integer n\geq4, consider the n\times n partial symmetric Toeplitz matrix whose specified diagonals have pattern P=\{1,n-1\} and data \{t_0,t_1,t_{n-1}\}=\{1+\alpha,\cos(\pi/(n-1)),-1\} for each \alpha>0. Let X(\alpha) be its maximum-determinant positive definite completion, and define \bar{Z}=\lim_{\alpha\searrow0}\alpha X(\alpha)^{-1}. Prove or disprove that \bar{Z} is the rank-one matrix satisfying (\bar{Z})_{11}=(\bar{Z})_{nn}=(\bar{Z})_{1n}=(\bar{Z})_{n1}=(n-1)/4, with all other entries equal to zero.

[Section 4, The Singularity Degree of Some Toeplitz Cycles](https://arxiv.org/abs/1802.00653v1)

## Result

Normalize any feasible Gram's vectors to be unit, dividing by $\sqrt d$. The spherical distance of adjacent vectors is $\theta_\alpha=\arccos(c/d)$; that between the first and last is $\phi_\alpha^0=\arccos(-1/d)$. For $i<j$, the angular distance $\beta_{ij}$ of vectors i and j is bounded by the two applications of the spherical triangle inequality

$$
\phi_\alpha^0-(i-1+n-j)\theta_\alpha
      \le \beta_{ij}\le (j-i)\theta_\alpha.
$$

As $\alpha\downarrow0$, $\theta_\alpha=\theta+O(\alpha)$ and $\phi_\alpha^0=\pi-O(\sqrt\alpha)$. Hence all the entries of the unnormalized Gram matrix $G$ satisfy $G_{ij}=\cos((i-j)\theta)+O(\sqrt\alpha)$, uniformly over feasible G for fixed n. Its third and all smaller eigenvalues are $O(\sqrt\alpha)$ by the operator-norm bound on $G-\bar X$ and rank $\bar X=2$. The smallest eigenvalue is additionally at most $\alpha$ by the Rayleigh quotient of $e_1+e_n$, because its squared norm is 2 and $(e_1+e_n)^{\mathsf T}G(e_1+e_n)=2\alpha$. The largest two eigenvalues are bounded, for example by $\operatorname{tr}G=nd$. We obtain

$$
\det G\le C_n \alpha^{(n-1)/2}. \tag{1}
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
