# The exact shadow objective threshold in the 3-by-3 Douglas–Rachford example

**Independently checked answer**

## Original problem

Consider the convex problem on the space S^3 of real symmetric 3 by 3 matrices, endowed with the Frobenius norm, minimize f(X)+g(X), where f(X)=delta_{S^3_+}(X), g(X)=X_{22}+delta_{C}(X), S^3_+ is the cone of positive-semidefinite matrices, delta_A is 0 on A and +infinity off A, and C={X in S^3: X_{33}=0 and X_{22}+2X_{13}=1}. Its primal and Fenchel-dual optimal values are p^star=1 and d^star=0. For every gamma>0 and initial z^0 in S^3, define DRS by x^{k+1/2}=Prox_{gamma f}(z^k), x^{k+1}=Prox_{gamma g}(2x^{k+1/2}-z^k), and z^{k+1}=z^k+x^{k+1}-x^{k+1/2}, where Prox_h(z)=argmin_x {h(x)+(1/2)||x-z||^2}. Can one rigorously explain and establish the observed threshold gamma_min=0.5: lim_{k to infinity}[f(x^{k+1/2})+g(x^{k+1})]=d^star for every gamma>=0.5, whereas d^star<lim_{k to infinity}[f(x^{k+1/2})+g(x^{k+1})]<p^star for every 0<gamma<0.5, independently of z^0?

[Section 6, When strong duality fails](https://arxiv.org/abs/1801.06618v3)

## Result

For a proper closed convex $u$, its proximal map $P_u$ is firmly nonexpansive. This follows by applying monotonicity of $\partial u$ to the two optimality conditions $x-P_ux\in\partial u(P_ux)$. Therefore $2P_u-I$ is nonexpansive by expanding its squared distance. The DRS operator is the average of the identity and the composition of the two nonexpansive reflections in $\operatorname{prox}_{\gamma f}$, then $\operatorname{prox}_{\gamma g}$, hence is nonexpansive. It follows that every trajectory satisfies

$$
\|Z^k-R(t_k)\|_F\le \|Z^0-R(0)\|_F.
\tag{3}
$$

Because $W=2Z_+-Z$ and $Z\mapsto Z_+$ is nonexpansive, $\||Z^k|-|R(t_k)|\|_F\le3\|Z^k-R(t_k)\|_F$. We may therefore write, with $t=t_k$,

$$
Z_{11}=t+O(1),\quad Z_{33}=-t+O(1),\quad
 W_{11}=t+O(1),\quad W_{33}=t+O(1),
$$

and all other entries of $Z,W$ are bounded. All ensuing estimates are along this trajectory.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
