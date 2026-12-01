# explicit polarized weights from two finite collision trees

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/explicit-polarized-weights-from-two-finite-collision-trees-94d161ed-68e.md)

**Independently checked answer**

## Original problem

For every k in N_+, every mu in (0,2k), and every classical solution q(t)=(q_0(t),...,q_{2k}(t)) with q(0) in S_mu={q in P({0,...,2k}): sum_{n=0}^{2k} n q_n=mu}, consider the fully repulsive mean-field IPP system q'_0=(1-q_0-q_1)q_1, q'_n=q_{n-1} sum_{j=0}^{n-2}q_j+q_{n+1} sum_{j=n+2}^{2k}q_j-q_n(1-q_n) for 0<n<2k, and q'_{2k}=(1-q_{2k-1}-q_{2k})q_{2k-1}. Does there exist a unique gamma=gamma(q(0)) in [0,1] such that q(t) converges as t tends to infinity to gamma delta_0+(1-gamma)delta_{2k}; and, if so, can gamma(q(0)) be expressed explicitly in terms of the initial probability vector q(0)?

Classical solutions on the simplex.

[Section 3.2, Emergence of polarized society for α=0](https://arxiv.org/abs/2408.00148v1)

## Result

**Range.** For every integer $k\ge1$, put $d=2k$ and $p=q(0)$ on the simplex on $\{0,\ldots,d\}$. Every initial law with at least two support points tends to an endpoint mixture. Its mixing weight is the absolutely convergent series (1) in the entries of $p$, with a certified two-sided truncation rule and explicit error bound. A point mass remains itself. Thus the universally quantified endpoint-convergence statement including the interior point masses is false, while the question of the explicit endpoint weights is answered for every initial law for which polarization holds. A finite elementary form is not asserted.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
