# A proper small-time diffusion mean limit on the circle

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/a-proper-small-time-diffusion-mean-limit-on-the-circle-725b0642-330.md)

**Independently checked answer**

## Original problem

Is there a complete Riemannian manifold M and a law P on M such that the t→0 limit set of diffusion mean sets is a proper subset of the intrinsic Fréchet mean set?

[Section 3.4, Diffusion means on manifolds](https://arxiv.org/abs/2402.12290)

## Result

For $|y-v|\le1/48$, $d(0,y)\le11/48$ and $d(a,y)\le3/48$. At the reflected point, $d(a,Ry)\ge13/48$. In fact the corresponding distances at the centers are $5/24,1/24,7/24$, respectively. Applying (1) and using nonnegativity of the remaining term at $Ry$ gives

$$
H_t(Ry)-H_t(y)
 \ \ge\ \tfrac18 e^{-(11/24)/(2t)}
       -\tfrac34 C e^{-(13/24)/(2t)}
 \ >\ 0
$$

for every sufficiently small $t>0$, uniformly in the full neighborhood. Thus (2) strictly improves there on reflection. No diffusion mean at those times can belong to that neighborhood of $v$. The mean sets are nonempty and compact by continuity and compactness. Uniform convergence and the exclusion imply all their elements converge to $u$, uniformly over the set as $t\downarrow0$, since a sequence of elements staying away from $u$ would have a cluster point at $v$ or outside the intrinsic mean set. In particular the upper and lower Kuratowski limits along any sequence $t_k\downarrow0$ are both $\{u\}$, strictly contained in $\{u,v\}$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
