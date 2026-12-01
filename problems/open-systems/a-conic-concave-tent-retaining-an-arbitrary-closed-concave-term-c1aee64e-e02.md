# A conic concave tent retaining an arbitrary closed concave term

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-conic-concave-tent-retaining-an-arbitrary-closed-concave-term-c1aee64e-e02.md)

**Independently checked answer**

## Original problem

Let n,q >= 1, let h:R^n->R be closed, proper, and concave, let U subset R^q be nonempty, compact, and convex, let A in S^n, B in R^{q x n}, C in S^q, a in R^n, and c in R^q, and define f(x)=h(x)+x^T A x+2a^T x+max_{u in U}{2u^T Bx+u^T Cu+2c^T u}. For a set S, write GG(S)=cl conv{[1;y][1;y]^T:y in S}. Suppose X={x in R^n: L(xx^T,x)=b}, where L:S^n x R^n->R^m is linear, b in R^m, {X in S^n_+:L(X,0)=0}={0}, and let Ccal be closed and convex with S^{n+q+1}_+ superset Ccal superset GG(U x X). When h=0, the paper's conic tent is g(x)=sup{A bullet X+2a^T x+2B^T bullet Psi+C bullet Ubar+2c^T u : [[1,u^T,x^T],[u,Ubar,Psi^T],[x,Psi,X]] in Ccal, [[1,u^T],[u,Ubar]] in GG(U), L(X,x)=b}; it is proved to be the concave envelope of f over X when X is closed and Ccal=GG(U x X), and to satisfy g(x)<=g_c(x,lambda) for every x in R^n and every lambda in T, where g_c(x,lambda)=f(x)-lambda^T(L(xx^T,x)-b) and T={lambda in R^m:g_c(.,lambda) is concave}. Does there exist a suitably modified conic definition of a concave tent g_h for the full objective with arbitrary h as above such that, respectively, g_h is the concave envelope of f over X when X is closed and Ccal=GG(U x X), and g_h(x)<=g_c(x,lambda) for all x in R^n and all lambda in T?

[Section 6](https://arxiv.org/abs/2409.18451)

## Result

For every admissible compact convex $\mathcal U$, every original quadratic constraint map with the no-recession condition (10), every permitted $\mathcal C$, and every closed proper concave $h$, a single finite-dimensional conic lift gives both the exact concave envelope at the exact moment cone and comparison on all of $\mathbb R^n$ against every concave quadratic update. Extended values $h=-\infty$ are allowed. Properness of the resulting tent is assured if $\mathcal X$ contains a point where $h$ is finite.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
