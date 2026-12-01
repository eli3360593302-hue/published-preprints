# A support-function counterexample to the semi-strict graphical derivative identity

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-support-function-counterexample-to-the-semi-strict-graphical-derivative-identity-0a3ba2fa-4dc.md)

**Independently checked answer**

## Original problem

Let Y be any finite-dimensional real Hilbert space and let g:Y→R∪{+∞} be proper, lower semicontinuous, and convex. Fix any ū∈dom g at which g is C^2-decomposable, meaning that there exist a finite-dimensional real Hilbert space Z, an open neighborhood O of ū, a proper lower semicontinuous sublinear function θ:Z→R∪{+∞}, and a twice continuously differentiable mapping Ξ:O→Z such that Ξ(ū)=0 and g(u)=g(ū)+θ(Ξ(u)) for every u∈O. Fix any ȳ∈∂g(ū), where ∂g is the convex subgradient mapping. For w∈Y, define dg(ū)(w)=liminf_{t↓0,w′→w}[g(ū+tw′)−g(ū)]/t and K_g(ū,ȳ)={w∈Y:dg(ū)(w)=⟨ȳ,w⟩}. Use the polar convention K*={z∈Y:⟨z,w⟩≤0 for every w∈K}. Define D(∂g)(ū,ȳ)(w) to consist of all η∈Y for which there exist sequences t_k>0 decreasing to zero, w_k→w, and η_k→η with ȳ+t_kη_k∈∂g(ū+t_kw_k) for every k. Define the semi-strict graphical derivative Ď(∂g)(ū,ȳ)(w) to consist of all η∈Y for which there exist sequences t_k>0 decreasing to zero, w_k→w, y_k→ȳ, and ŷ_k→ȳ such that y_k∈∂g(ū+t_kw_k), ŷ_k∈∂g(ū), and (y_k−ŷ_k)/t_k→η. The identity Ď(∂g)(ū,ȳ)(w)=cl(D(∂g)(ū,ȳ)(w)−K_g(ū,ȳ)*) is already established for convex piecewise linear-quadratic functions and for indicators of the second-order cone; convex piecewise linear-quadratic functions need not be C^2-decomposable. Here cl denotes closure in Y and A−B={a−b:a∈A,b∈B}. Does this identity hold for every w∈Y, for every g, ū, and ȳ satisfying the C^2-decomposable setting above?

[Section 3](https://arxiv.org/abs/2307.15627)

## Result

For Euclidean coordinates $(u,v,z)$ put
$$
C=\{(u,v,z):0\le u\le1,\quad v\ge0,\quad u^2\le z\le1,\quad v\le z\}.
$$
This is a compact convex set containing the origin. Take $g=\sigma_C$, its support function, with $\bar u=\bar y=0$ and $w=-e_3=(0,0,-1)$. The function is $C^2$-decomposable at zero by choosing $\vartheta=g$, $\Xi=\mathrm{Id}$ in source Eq. (3.6). For every direction $w'$ the derivative at zero equals $\sigma_C(w')$, by continuity and positive homogeneity. Since $z\ge0$ and $0\in C$, $g(w)=0$ and thus $w$ belongs to $K=K_g(0,0)$. More generally,
$$
K=C^*,\qquad
K^*=\operatorname{cl}\operatorname{cone} C
   =\{(u,v,z):u\ge0,\ v\ge0,\ z\ge v\}.
\tag{1}
$$
The first identity follows since $\sigma_C$ vanishes exactly on $C^*$; the second follows by bipolarity. For the last, every ray from $C$ satisfies the displayed linear inequalities. Conversely, for any $(u,v,z)$ satisfying these inequalities, the points $(su,sv,sz+s^2u^2)$ belong to $C$ for all sufficiently small $s>0$, and division by $s$ gives the desired limit.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
