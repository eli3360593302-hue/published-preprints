# Uniform sufficient decrease can fail for the exponential retraction on a complete curve

[Read the full proof](../../proof-notes/2026-12-01/open-systems/uniform-sufficient-decrease-can-fail-for-the-exponential-retraction-on-a-complete-curve-d10fd583-421.md)

**Independently checked answer**

## Original problem

Let M be a non-compact Riemannian submanifold of a Euclidean space, let f:M -> R have a Euclidean gradient that is Lipschitz continuous on conv(M), and let R(t)=R(X,tE) be a retraction curve for every X in M and E in T_X M, with R(0)=X and R'(0)=E. Writing grad f(X) for the Riemannian gradient defined by <grad f(X),V>_X=<nabla f(X),V> for every V in T_X M, does there exist a universal T_R>0 and a universal positive constant Lhat such that, for every X in M, every E in T_X M, and every t in [0,T_R], f(R(X,tE)) <= f(X)+t<grad f(X),E>_X+(Lhat/2)t^2||E||_F^2? This inequality is known when M is a compact Riemannian submanifold and f has Lipschitz-continuous gradient on conv(M).

[Section 3.1](https://arxiv.org/abs/1705.09059)

## Result

A counterexample to the universal noncompact extension of (3.4). The submanifold is smooth, closed, connected and complete with its induced Euclidean metric. The retraction is the globally defined Riemannian exponential, and the objective has a constant ambient gradient, bounded objective values on the curve and an attained minimum. The failure holds with unit tangent directions.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
