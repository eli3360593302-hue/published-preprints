# Exact mixed guarantees for strongly convex proximal gradient at step $1/L$

**Independently checked answer**

## Original problem

Let 0<\mu\le L<\infty, let f:\mathbb{R}^d\to\mathbb{R} be closed, proper, differentiable, L-smooth, and \mu-strongly convex, and let h:\mathbb{R}^d\to\mathbb{R}\cup\{+\infty\} be closed, proper, and convex; set F=f+h and let x_\star be its unique minimizer. From a feasible x_0 with s_0\in\partial h(x_0), generate x_{i+1}=\operatorname{prox}_{h/L}(x_i-L^{-1}\nabla f(x_i)) for i\ge0, and define s_{i+1}=L(x_i-x_{i+1})-\nabla f(x_i)\in\partial h(x_{i+1}) and r_i=\nabla f(x_i)+s_i. With \rho=1-\mu/L, prove that, for every integer k\ge1, the exact global worst-case bounds for each pairing of initial measure D_0=\|x_0-x_\star\|^2, E_0=F(x_0)-F(x_\star), or R_0=\|r_0\|^2 and final measure D_k=\|x_k-x_\star\|^2, E_k=F(x_k)-F(x_\star), or R_k=\|r_k\|^2 are precisely: D_k\le\rho^{2k}D_0, D_k\le(2/\mu)\rho^{2k}E_0, D_k\le\mu^{-2}\rho^{2k}R_0; E_k\le[\mu D_0]/[2(\rho^{-2k}-1)], E_k\le\rho^{2k}E_0, E_k\le(2\mu)^{-1}\rho^{2k}R_0; R_k\le\mu^2D_0/(\rho^{-k}-1)^2, R_k\le2\mu E_0/(\rho^{-2k}-1), and R_k\le\rho^{2k}R_0? Equivalently, establish matching universal upper bounds for all nine expressions and show that none can be decreased over this class.

[Section 4](https://arxiv.org/abs/1705.04398)

## Result

For coordinates ordered $(a,b,B)$, let $M$ be the symmetric Hessian of the part after the $A$-square, so that part equals $\frac12\sum_{i,j}M_{ij}\langle v_i,v_j\rangle$. With $w=1+\mu T$, its entries and leading principal minors are

$$
M=\begin{pmatrix}
 Tw& -\rho Tw/(\rho T-1) & w/[\rho(\rho T-1)]\\
 -\rho Tw/(\rho T-1)&(\mu\rho T+1+\rho)/(\rho T-1)&-1/[\rho(\rho T-1)]\\
 w/[\rho(\rho T-1)]&-1/[\rho(\rho T-1)]&(2\rho T-1)/(\rho^3T^2)
 \end{pmatrix},
$$

$$
\Delta_1=Tw,\qquad
 \Delta_2=\frac{TwQ}{(\rho T-1)^2},\qquad
 \Delta_3=\frac{wQ}{\rho^3 T(\rho T-1)} .
$$

These follow by multiplying the displayed small matrix; their denominators are positive on the stated interval because $T\ge(1+\rho)/\rho^2$. Thus $Q>0$ gives positive definiteness, and $Q=0$ follows by $T$ decreasing to its lower endpoint and $F_Q(q)\uparrow F(q)$. This proves (3).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
