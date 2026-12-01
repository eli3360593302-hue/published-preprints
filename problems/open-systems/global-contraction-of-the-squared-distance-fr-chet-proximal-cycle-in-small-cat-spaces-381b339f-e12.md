# Global contraction of the squared-distance Fréchet proximal cycle in small CAT(κ) spaces

**Result with limited scope**

## Original problem

Let κ>0 and let (G,d) be a symmetrically perpendicular CAT(κ) space whose diameter is small enough for the positive-curvature setting considered here. Given m≥1 data points x_1,...,x_m∈G and weights ω_j∈(0,1) with ∑_{j=1}^mω_j=1, consider the Fréchet function F(x)=∑_{j=1}^mω_jd(x,x_j)^2. For λ_j>0, define P_j(x)=prox^2_{f_j,λ_j}(x)=argmin_{y∈G}{f_j(y)+(2λ_j)^{-1}d(y,x)^2}, where f_j(y)=ω_jd(y,x_j)^2. For any fixed-point iteration x^{k+1}=T(x^k) in which T is a finite composition either of the P_j or of their geodesic relaxations (1-τ_j)Id⊕τ_jP_j with τ_j∈(0,1], prove that the iterates converge R-linearly to a fixed point of T, without assuming the self-mapping/existence and stability requirements of Assumption 2.5 (in particular, without assuming a set D with T(D)⊂D, Fix(T)∩D≠∅, and an error bound d(x,Fix(T)∩D)≤G(d(x,T(x))).

[Section 6, Conclusion and Open Problems](https://arxiv.org/abs/2605.03484v1)

## Result

Every $S_j$ is an everywhere-defined self-map since its output is on a geodesic within $G$. Each $q_j<1$ since $0<s_j<1$ and $\rho_j\le\pi/2$. The composition is therefore a strict contraction on a complete space, giving the unique fixed point and the global rate by Banach's theorem. It also gives the actual linear error bound from the original assumption,
$$
d(x,z)\le (1-\prod_j q_j)^{-1}d(x,Tx),
$$
by adding and subtracting $Tx$ in the distance. Bounded compactness and symmetric perpendicularity are unnecessary once this diameter bound and completeness are in place. The same contraction proof in CAT(0) has $q_j=s_j$ from convexity of distance along two geodesics with common endpoint.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
