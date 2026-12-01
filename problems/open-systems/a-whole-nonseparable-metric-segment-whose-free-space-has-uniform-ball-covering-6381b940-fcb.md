# A whole nonseparable metric segment whose free space has uniform ball covering

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-whole-nonseparable-metric-segment-whose-free-space-has-uniform-ball-covering-6381b940-fcb.md)

**Independently checked answer**

## Original problem

If a nonseparable metric space is the entire metric segment [p,q], must its Lipschitz-free space fail the ball-covering property?

All x in M satisfy d(p,x)+d(x,q)=d(p,q), with p,q∈M. This is a metric interval, without a unique path or a tree premise. BCP means the unit sphere is covered by countably many balls avoiding zero under the source convention.

[The Ball-Covering Property in Lipschitz-Free Spaces, arXiv:2609.27485v1 §2.3 Q3.](https://arxiv.org/abs/2609.27485v1)

## Result

For the error, replacing exactly one infinite endpoint of a molecule costs at most 1/d(x_i,y_i). Replacing both costs at most 2/d(x_i,y_i). Either is at most 1, since distinct infinite words have distance 2. If the molecule is incident to p or q, at most one point moves and the original distance is at least 2, so the cost is at most 1/2. If D is the sum of |a_i| over molecules incident to either new endpoint, this yields ||gamma-nu||<=||nu||-D/2. Also s(nu)<=D: an incident molecule contributes to the sum of absolute endpoint coordinates at most 1/2 if it touches one endpoint, and at most 2/4 if it joins p to q. This proves (1).

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
