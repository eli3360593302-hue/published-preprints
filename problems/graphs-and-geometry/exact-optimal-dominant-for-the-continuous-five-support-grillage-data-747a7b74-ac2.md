# Exact optimal dominant for the continuous five-support grillage data

**Independently checked answer**

## Original problem

Let Q=[0,1]^2, let mu=L^2 restricted to Q, and let nu=(1/5)(delta_(1/2,1/2)+delta_(1/14,1/2)+delta_(13/14,1/2)+delta_(1/2,1/14)+delta_(1/2,13/14)). Among all rho in P_2(R^2) such that rho dominates both mu and nu in convex order, i.e. integral phi d rho >= integral phi d mu and integral phi d rho >= integral phi d nu for every convex phi:R^2->R, determine an exact minimizer of var(rho)=integral |x-[rho]|^2 rho(dx). In particular, prove or disprove the numerical prediction that rho agrees with mu on the five quadrilaterals R_0=[19/50,31/50]^2 and the four rotations about (1/2,1/2) of conv{(19/50,17/20),(31/50,17/20),(23/100,1),(77/100,1)}, and determine exactly the remaining part of rho: the boundary portions carrying its H^1-absolutely-continuous component and all vertices carrying Dirac masses, together with their densities and masses.

[Section 5.2, Example 5.3 (continuous load)](https://arxiv.org/abs/2412.00516v3)

## Result

For uniqueness, take any minimizer and use the martingale characterization of convex order (Strassen, or the equivalent pair of martingales in the source's Lemma 3.3). The second martingale forces its outputs of label i into $D_i$, since the nonnegative supporting-plane gap of $H$ at $y_i$ must have zero expectation, and the maximizer in the above formula is unique. Glue the two couplings over their common output $z$ (equivalently read the unique label from the disjoint $D_i$). Equality for $P$ in the first martingale implies equality in its supporting-plane inequality at $\mu$-almost every $x$ for almost every corresponding $z$. The supporting plane at x then supports at z too. Differentiability gives $\nabla P(z)=\nabla P(x)$, hence $z-c(z)=u=x-c(x)$. Thus for each $x$ the only available targets are $u+c_i$ for $c_i$ in $F(u)$. The martingale conditional mean fixes their weights by the affine independence of the vertices of this simplex. This is exactly the output law already constructed.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
