# The canonical Gaussian of Katsevich–Rigollet need not minimize reverse KL globally

**Mathematics checked, prior coverage under review**

## Original problem

Fix integers d,n≥1 and v∈C^4(R^d) with a unique global minimizer m_* and H=∇²v(m_*)≻0. Write ||x||_H=(xᵀHx)^{1/2}, and for a symmetric k-tensor T write ||T||_H=sup_{||u||_H=1}|T[u,…,u]|. Suppose there are q,a_3,a_4,c_0>0 such that, for k=3,4 and every x∈R^d, ||∇^k v(x)||_H≤a_k(1∨√(n/d)||x−m_*||_H)^q, with a_3d/√n≤C(q)<1 for the sufficiently small constant depending only on q in the local existence condition, and a_3d/√n+a_4d²/n≤1. Also suppose v(x)−v(m_*)≥c_0√(d/n)||x−m_*||_H whenever ||x−m_*||_H≥(1/2)√(d/n). Let V=nv, let π be the probability density proportional to e^(−V), and set H_V=nH. Among pairs (m,S) with m∈R^d and S positive definite, the equations E[∇V(m+S^{1/2}Z)]=0 and E[∇²V(m+S^{1/2}Z)]=S^(−1), where Z∼N(0,I_d) and S^{1/2} is the symmetric positive definite square root, have a unique solution (m_c,S_c) in R_V={(m,S): S≼2H_V^(−1), ||H_V^{1/2}S^{1/2}||_op²+||m−m_*||_{H_V}²≤8}. In the strongly convex case this stationary Gaussian is the global KL minimizer. Under the stated assumptions, which also allow nonconvex v, must N(m_c,S_c) minimize KL(N(m,S)||π) over all m∈R^d and positive definite S?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 2, Statement of Main Results; quote: "We expect the Gaussian distribution corresponding to this canonical solution to be the minimizer of (1.1), although we have not proved this."](https://arxiv.org/abs/2301.02168)

## Result

Use $X_R\sim N(4R,R)$ as a comparator, with variance $R$. The quadratic part contributes $(16R^2+R)/(2R^6)$. The cutoff part is at most $2R^2\,\mathbb P(X_R\le2R)\le2R^2 e^{-2R}$, by the elementary Gaussian Chernoff bound. Thus

$$
F_R(4R,R)\le (16R^2+R)/(2R^6)+2R^2 e^{-2R}-\tfrac12\log R
 \longrightarrow-\infty .
$$

For every sufficiently large fixed $R$ this value is strictly smaller than the lower bound for every Gaussian in the canonical region. This proves the negative answer under the stated assumptions, without relying on whether some other stationary point exists or on identifying a global optimizer. The source §2.4 already anticipates failure in general through a low-mass taller mode. Its qualitative observation does not supply a witness satisfying (2.3)–(2.5). Here the hidden freedom is weak global growth relative to the local curvature scale: a Gaussian can gain entropy in a broad far region while paying arbitrarily small expected potential. This does not address stronger uniform lower-growth assumptions.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
