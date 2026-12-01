# A disjoint bilinear program that defeats every finite slack-product RLT level

**Independently checked answer**

## Original problem

For every disjoint bilinear program min {x^T Qy : x in P, y in P^y}, where Q is in R^(n x n_y), P is a polytope in R^n, and P^y = {y in R^(n_y) : A^y y <= b^y} is a polytope, does the standard reformulation-linearization technique (RLT) hierarchy have a finite level whose relaxation is the convex hull for that DBP? Equivalently in scope, can finite convergence be established despite RLT, unlike disjunctive programming, not restricting attention to faces of P or P^y, rather than only the asymptotic convergence currently known for RLT-based relaxations?

[Section 1, Introduction](https://arxiv.org/abs/2405.11068v2)

## Result

A fixed rational bilinear objective on two square pyramids, each of dimension three and each presented by its five facets, has true minimum zero but a strictly negative lower bound at every finite slack-product RLT level. This remains true if any finitely many additional valid affine inequalities on either block or their product are used as generators, even with repeated factors. In particular no finite level yields the convex hull of the lifted bilinear graph for this instance. The argument uses exact signs and no numerical certificate.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
