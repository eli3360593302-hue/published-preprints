# The three-by-three principal-block relaxation is strictly weaker on the simplex

**Independently checked answer**

## Original problem

For every n >= 2 and kappa > 1, let Delta^n={x in R_+^n:e^T x=1}, let S_P^kappa={ (x,y) in Delta^n x R^n : x_j >= y_j >= x_j^kappa for j=1,...,n }, and let X in S^n be entrywise nonnegative with Xe=x. Impose, for every j, the transformation constraint y_j >= X_jj >= y_j^(2/kappa) if 1<kappa<2, X_jj=y_j if kappa=2, and X_jj >= y_j >= X_jj^(kappa/2) if kappa>2. Is the projection onto (x,y) of the set additionally satisfying [X_ii X_ij x_i; X_ij X_jj x_j; x_i x_j 1] >= 0 for every 1 <= i < j <= n equal to the projection additionally satisfying the full semidefinite constraint [X x; x^T 1] >= 0? Equivalently, does S^kappa_{P,R,s^3}=S^kappa_{P,R,S} hold in this standard-simplex setting?

[Section 4.2.1, Aggregate Results](https://arxiv.org/abs/2510.16595v1)

## Result

At (1), $t=s=1/2$, so $L=1/20-1/9+1/18=-1/180$. Thus PRs3 is strictly weaker in the original observable $(x,y)$, independently of the choice of lifted matrix for the full relaxation. The same computation locates the obstruction: the original pairwise minors cannot jointly constrain the three residual coordinates after two coordinates have attained $y_i=x_i$. The original universal conjecture is disproved by this legal $\kappa=2$ instance.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
