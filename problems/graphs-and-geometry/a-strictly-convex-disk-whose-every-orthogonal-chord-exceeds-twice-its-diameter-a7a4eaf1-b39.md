# a strictly convex disk whose every orthogonal chord exceeds twice its diameter

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/a-strictly-convex-disk-whose-every-orthogonal-chord-exceeds-twice-its-diameter-a7a4eaf1-b39.md)

**Independently checked answer**

## Original problem

Does there exist a Riemannian 2-disk M with convex boundary, with diameter d, such that every orthogonal geodesic chord of M—namely, every geodesic segment contained in the interior of M except for its endpoints and meeting the boundary ∂M orthogonally at those endpoints—has length strictly greater than 2d?

Theorem 1 gives four alternatives; in cases (1),(2),(4) some simple index-zero chord has length <= 2d, but case (3) only gives chords of length <= 4d+P and <= 6d+2P (P = boundary ... [full: claude_qdl/session_mathph7/notes.md#arxiv:2507.07797#1]

[Section 1, Introduction, after Theorem 1 and Corollaries 1-2 ('We do not expect this to be possible in all cases ... It seems plausible that a similar example would hold for a shortest orthogonal geodesic chord on a 2-disk')](https://arxiv.org/abs/2507.07797v1)

## Result

Choose $0<\eta<\min(\operatorname{inj}_g(p),T/4)$. For a unit vector $v\in T_pS^2$, let $\gamma_v(t)=\exp_p(tv)$. For $t\in[0,\eta]$, $d_g(p,\gamma_v(t))=t$. For $t\in[T-\eta,T]$, this distance is $T-t$, since $\gamma_v(T)=p,\ \gamma_v'(T)=v$ and the final segment reverses a radial minimizing geodesic. On the compact set of $v$ and $t\in[\eta,T-\eta]$, the distance to $p$ has a strictly positive minimum. Choose $r>0$ below this minimum and below $\eta$. Thus every $\gamma_v$ lies strictly outside the closed ball of radius $r$ during $r<t<T-r$, and crosses the radius-$r$ circle radially outwards and inwards at $t=r$ and $t=T-r$, respectively.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
