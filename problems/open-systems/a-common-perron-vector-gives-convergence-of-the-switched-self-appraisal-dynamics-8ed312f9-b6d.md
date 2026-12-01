# A common Perron vector gives convergence of the switched self-appraisal dynamics

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-common-perron-vector-gives-convergence-of-the-switched-self-appraisal-dynamics-8ed312f9-b6d.md)

**Independently checked answer**

## Original problem

Let n >= 3, V={1,...,n}, and Delta_n={x in R^n: x_i >= 0 for every i in V and sum_{i=1}^n x_i=1}. For switching times 0=t_0<t_1<..., let C(t)=C(t_k) for t in [t_k,t_{k+1}), where every C(t_k)=[c_ij(t_k)] is a nonnegative row-stochastic n-by-n matrix with zero diagonal, and let x(t) solve dot{x}(t)=-(I-diag(x(t)))x(t)+C(t_k)^T(I-diag(x(t)))x(t) on t in [t_k,t_{k+1}). Assume that there is an integer B >= 1 such that, for every integer l >= 0, the union of the directed graphs associated with C(t_l),...,C(t_{l+B-1}) is strongly connected, and that there are constants 0 < underline{tau}_D <= bar{tau}_D such that underline{tau}_D <= t_{k+1}-t_k <= bar{tau}_D for every k >= 0. If there exists one vector p such that p^T C(t_k)=p^T for every k >= 0, must every trajectory of this system with initial condition x(0) in Delta_n converge as t tends to infinity?

[Section VI, Discussions](https://arxiv.org/abs/1703.05444v1)

## Result

Xia–Liu–Başar–Sun [arXiv:1703.05444v1, §VI and system (6)](https://arxiv.org/pdf/1703.05444v1#page=8). Every trajectory from the full simplex converges under the stated common-left-eigenvector hypothesis and Assumptions 2 and 3. The theorem also allows measurable switching when a common strictly positive stationary vector is given directly.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
