# Diagonal stability gives global asymptotic stability of the firing-rate ODE

**Independently checked answer**

## Original problem

Let N be a positive integer, let D in R^{N x N} be diagonal and positive definite, let W in R^{N x N}, and, for each constant input u in R^N, consider dot{x}=-Dx+Phi(Wx+u). Assume Phi:R^N to R^N is continuous and diagonal with Phi_i(x)=phi(x_i), where for some M>0 the scalar function phi:R to [0,M] is weakly increasing and non-expansive: for all y>=z, 0<=phi(y)-phi(z)<=y-z. Define X={x in R^N:Dx in [0,M]^N}. Suppose W-D is Lyapunov diagonally stable, meaning that there exists a diagonal P positive definite such that (W-D)P+P(W-D)^T is negative definite. Without assuming WD=DW (the additional hypothesis used for the established global-convergence theorem), is the unique equilibrium x* of the network globally asymptotically stable on X; that is, for every x(0) in X, does the solution satisfy x(t)->x* as t->infinity?

[Supporting information, Section 3.2.2 Global stability](https://arxiv.org/abs/2512.05252)

## Result

Betteti, Retnaraj, Davydov, Cortés and Bullo, *Competition, stability, and functionality in excitatory-inhibitory neural circuits*, [arXiv:2512.05252v2, supplementary §3.2.2, Conjecture 1](https://arxiv.org/html/2512.05252v2#S3.SS2.SSS2), Eq. (57) and Assumption 3, asks whether $W-D$ being Lyapunov diagonally stable suffices for global asymptotic stability on $\mathcal X=\{x:Dx\in[0,M]^N\}$. The statement occurs in the same location in [v1](https://arxiv.org/html/2512.05252v1#S3.SS2.SSS2), with the dynamics in Eq. (63). The answer is yes for every positive diagonal $D$, every allowed activation, every constant input, and every initial state in $\mathcal X$. It also holds for every initial state in $\mathbb R^N$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
