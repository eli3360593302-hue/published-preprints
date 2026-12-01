# A globally optimal off-segment route under constant short-hop path loss

**Independently checked answer**

## Original problem

Let d be a positive integer, r>0, W=the closed Euclidean ball B_r(o) in R^d, and let mu be a finite, nonzero, absolutely continuous Borel measure on W that is rotationally invariant. Let ell:[0,infinity)->(0,infinity) be continuous and monotone decreasing but not strictly monotone decreasing, define g(x,y)=(integral_W ell(|z-y|) mu(dz))/ell(|x-y|), and fix k_max>=2. Does there exist such a choice of ell, mu, x_0 in W, a hop number k in {1,...,k_max}, and relays x_1,...,x_{k-1} in W, with x_k=o, attaining m_{k_max}(x_0)=min_{j in {1,...,k_max}} min_{y_1,...,y_{j-1} in W} sum_{l=1}^j g(y_{l-1},y_l) (where y_0=x_0 and y_j=o), for which the minimizing trajectory is not contained in the segment [x_0,o], thereby showing that the Proposition 4.1(A) conclusion that every minimizer has x_l=c_l x_0 with 1>c_1>...>c_{k-1}>0 fails in general without strict monotonicity?

[Section 4.1, Strong interference penalization makes message trajectories straight](https://arxiv.org/abs/1801.04985v3)

## Result

König–Tóbiás arXiv:1801.04985v3 §4.1 immediately after Proposition 4.1, PDF p.19, and Tóbiás TUB thesis 2019 §5.3.1.3 pp.119–120, explicit open question after Proposition 3.3.1(A). With the original cost functional, positive radial absolutely continuous intensity of full support, and continuous positive nonincreasing path loss, the example has an off-segment exact global minimizer for every allowed upper hop budget $k_{\max}\ge2$. The same data and witness serve every budget.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
