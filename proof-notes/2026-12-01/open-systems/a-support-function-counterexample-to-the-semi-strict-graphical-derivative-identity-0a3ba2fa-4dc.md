# A support-function counterexample to the semi-strict graphical derivative identity

[Research question card](../../../problems/open-systems/a-support-function-counterexample-to-the-semi-strict-graphical-derivative-identity-0a3ba2fa-4dc.md)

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

## Proof and verification

Original question: Hang and Sarabi, [Convergence of Augmented Lagrangian Methods for Composite Optimization Problems, arXiv:2307.15627v2](https://arxiv.org/html/2307.15627v2#S3), Eq. (3.14) and the open question immediately after the proof of Theorem 3.9. Does every convex $C^2$-decomposable function satisfy
$$
\widehat D(\partial g)(\bar u,\bar y)(w)
 =\operatorname{cl}\big(D(\partial g)(\bar u,\bar y)(w)-K_g(\bar u,\bar y)^*\big)
$$
for every $w$ in the critical cone? The answer is negative.

**Scope.** An exact counterexample in three dimensions, for a finite convex globally Lipschitz sublinear function. The direction lies in the original critical cone. The identity decomposition $\Xi=\mathrm{Id}$ is surjective and satisfies the source's basic constraint qualification (3.9) and nondegeneracy (3.13). No assertion about convergence of the augmented Lagrangian method is inferred.

## Construction and critical cone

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

## Ordinary derivative and its polar subtraction

The subdifferential $\partial g(d)$ is the exposed maximizing face of $C$ for the linear form $d$, so $\partial g(0)=C$ and $\partial g(t d)=\partial g(d)$ for $t>0$. For every $(A,B,L)$ in a neighborhood of $w$, we have $L<0$ and $B+L<0$. At any maximizer of $A u+Bv+Lz$ over $C$, first $z=\max(u^2,v)$, since lowering $z$ at fixed $(u,v)$ increases the objective until that value. If $v>u^2$, simultaneously lowering $(v,z)$ to $(u^2,u^2)$ at fixed $u$ would increase the objective by $(B+L)(u^2-v)>0$. Therefore every such maximizing point satisfies $0\le v\le u^2$ and $z=u^2$.

In the ordinary graphical derivative at $(0,0)$ in direction $w$, every representing sequence has $d_t\to w$, $p_t\in\partial g(t d_t)$ and $p_t/t$ convergent. In particular $u_t=O(t)$, so its second and third quotient coordinates tend to zero by the preceding inequalities. The ordinary derivative is exactly
$$
D(\partial g)(0,0)(w)=\mathbb R_{\ge0}e_1.
\tag{2}
$$
For attainment of $\alpha e_1$ with $\alpha\ge0$, set $s=t\alpha$ and $d_t=(2s,0,-1)$. The point $(s,0,s^2)$ maximizes $2su-z$ over $C$, since $2su-z\le 2su-u^2\le s^2$, with equality there. This gives the required limit including $\alpha=0$. Combining (1) and (2) shows that the right hand side of the original identity is
$$
\{(a,b,c): a\in\mathbb R,\quad b\le0,\quad c\le b\}.
\tag{3}
$$
Indeed it is already closed, and any real first coordinate is the difference of two nonnegative first coordinates.

## Semi-strict witness

For $0<t<1$ put $s=\sqrt t$, $d_t=(2s,0,-1)$,
$$
 p_t=(s,s^2,s^2),\qquad \widehat p_t=(s,0,s^2).
$$
Both points tend to zero and belong to $C$. Moreover $p_t\in\partial g(t d_t)$ since it attains the maximal value $s^2$ with direction $d_t$ by the preceding quadratic inequality. The baseline $\widehat p_t$ belongs to $\partial g(0)$. With $d_t\to w$, the semi-strict quotient in Definition 3.1 is
$$
 (p_t-\widehat p_t)/t=e_2
 \quad\Longrightarrow\quad
 e_2\in\widehat D(\partial g)(0,0)(w).
$$
This vector violates $b\le0$ in (3), refuting the equality (3.14). The first component of each individual dual trajectory is of order $\sqrt t$, so it does not belong to an ordinary first-order tangent sequence at scale $t$. Their difference cancels that component and preserves the width $s^2=t$ of the exposed segment.

The source proves the equality for convex piecewise linear-quadratic functions and the second-order cone indicator, and provides a chain rule requiring the equality for the outer function. For this example the outer function is the same support function, so the surjective representation alone does not make the chain rule's outer premise true. Recent work on limiting graphical derivatives or neighboring multipliers, including [arXiv:2610.11491](https://arxiv.org/abs/2610.11491), addresses related stability questions rather than this identity. The exact-source and follow-up check did not locate the same counterexample or a covering result.
