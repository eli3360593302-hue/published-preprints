# The restricted Chebyshev sum-of-squares kernel has value one at every order

**Correction to a public claim**

## Original problem

For every fixed integer d >= 1, as integers r>d tend to infinity, is v_{r,d}=o(d/r), where v_{r,d} is the minimum, over lambda_1,...,lambda_d and alpha_{ij} in [0,1] (d+1 <= i,j <= r), of max_{1 <= ell <= d}|lambda_ell-1| subject to the bivariate polynomial K_r(x,y)=1+2 sum_{k=1}^d lambda_k T_k(x)T_k(y)+2 sum_{i,j=d+1}^r alpha_{ij}T_i(x)T_j(y) belonging to Sigma[x,y]_{2r}; here T_k(x)=cos(k arccos x) is the first-kind Chebyshev polynomial and Sigma[x,y]_{2r} denotes SOS polynomials of total degree at most 2r? Equivalently in the paper's intended motivation, can one obtain analytic optimal kernel coefficients for this restricted Chebyshev-eigenfunction kernel family that prove this little-o bound, thereby improving the known O(1/r) convergence rate for the Lasserre hierarchy over [-1,1]^n?

[Section 5.2, Numerical investigation](https://arxiv.org/abs/2505.00544v2)

## Result

Every integer $1\leq d<r$, exactly the real bivariate polynomial SOS cone and kernel coefficients in Eqs. (20)–(21), arXiv v2 and the 2026 published §5.2. The only feasible kernel is $K_r=1$, hence $v_{r,d}=1$ at every order. The deduction does not depend on the displayed box constraints on its coefficients.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
