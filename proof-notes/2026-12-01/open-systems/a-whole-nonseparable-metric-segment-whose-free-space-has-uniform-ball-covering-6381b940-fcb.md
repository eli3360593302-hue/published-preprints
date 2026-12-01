# A whole nonseparable metric segment whose free space has uniform ball covering

[Research question card](../../../problems/open-systems/a-whole-nonseparable-metric-segment-whose-free-space-has-uniform-ball-covering-6381b940-fcb.md)

## Original problem

If a nonseparable metric space is the entire metric segment [p,q], must its Lipschitz-free space fail the ball-covering property?

All x in M satisfy d(p,x)+d(x,q)=d(p,q), with p,q∈M. This is a metric interval, without a unique path or a tree premise. BCP means the unit sphere is covered by countably many balls avoiding zero under the source convention.

[The Ball-Covering Property in Lipschitz-Free Spaces, arXiv:2609.27485v1 §2.3 Q3.](https://arxiv.org/abs/2609.27485v1)

## Result

For the error, replacing exactly one infinite endpoint of a molecule costs at most 1/d(x_i,y_i). Replacing both costs at most 2/d(x_i,y_i). Either is at most 1, since distinct infinite words have distance 2. If the molecule is incident to p or q, at most one point moves and the original distance is at least 2, so the cost is at most 1/2. If D is the sum of |a_i| over molecules incident to either new endpoint, this yields ||gamma-nu||<=||nu||-D/2. Also s(nu)<=D: an incident molecule contributes to the sum of absolute endpoint coordinates at most 1/2 if it touches one endpoint, and at most 2/4 if it joins p to q. This proves (1).

## Proof and verification

Ramón J. Aliaga, Colin Petitjean, Antonín Procházka and Daniele Puglisi, *The Ball-Covering Property in Lipschitz-Free Spaces*, [arXiv:2609.27485v1, §2.3, Question 3](https://arxiv.org/html/2609.27485v1#S2.SS3). They ask whether every nonseparable metric space M=[p,q] has a free space failing the ball-covering property. The answer is no. We use their Theorem 18 only for the subspace with the endpoints removed, and verify separately the covering for all vectors involving the new endpoints.

## The metric

Take their Section 3.1 complete metric space M0 on the finite and infinite binary words, based at the empty word. Edges of length 1 join each infinite word to every finite prefix. Use its path metric. For two distinct infinite words the distance is 2. From an infinite word to a finite word it is 1 for a prefix and 3 otherwise. Two distinct finite words have distance 2 if compatible and 4 otherwise. These rules follow directly by using a common infinite extension or the empty prefix when compatible, and noting that a shorter path of the necessary parity does not exist otherwise.

Adjoin distinct new points p,q. Keep the old distances, set d(p,z)=d(q,z)=2 for every old point z, and set d(p,q)=4. The triangle inequalities hold since the old diameter is 4 and the two new distances to each old point add to 4. The space M is complete and nonseparable, because its distinct points have distance at least 1 and the uncountably many infinite words remain 2-separated. Every point of M lies in [p,q], by the distance definition of the segment.

Write X=F(M), X0=F(M0) considered isometrically as a subspace, and Y=F(S) where S consists of the finite words and p,q. The isometric inclusions follow from real McShane extension. The space Y is separable.

## A transport estimate for vectors with endpoint coefficients

The functions 1_{p},1_{q} on M vanish at the base point and each has Lipschitz norm 1/2. For nu in X set c_p(nu)=<1_p,nu>, c_q(nu)=<1_q,nu> and s(nu)=|c_p(nu)|+|c_q(nu)|. Thus |s(nu)-s(mu)|<=||nu-mu||. We claim that for each finitely supported nu one can find gamma in Y with

    ||nu|| <= ||gamma|| <= 2||nu||,
    ||gamma-nu|| <= ||nu|| - s(nu)/2.                  (1)

Fix an optimal finite molecule decomposition nu=sum_i a_i m_{x_i y_i}, with sum |a_i|=||nu||, using points in the support and the base point. Such a decomposition comes from a minimizing finite transport plan for the corresponding signed zero-mass vector. Choose N larger than the lengths of all finite words that appear and large enough that the N-prefixes distinguish all the infinite words that appear. Send every infinite word in the finite support to its N-prefix, and leave all other points fixed. Denote this map on the finite support (including the base point) by J. It is injective and never decreases distances there. In fact distinct infinite words become incompatible prefixes at distance 4 instead of 2. An infinite word and an old finite word move from distance 1 to 2, or 3 to 4 according as the word is a prefix or not. Distances involving p and q are preserved.

Use gamma=sum_i a_i (delta(J x_i)-delta(J y_i))/d(x_i,y_i). This lies in Y. Transferring a norming Lipschitz function for nu along the injective map J and extending from its image gives ||gamma||>=||nu||. Each replacement changes distances by a factor at most 2 in the above list, giving ||gamma||<=2||nu||.

For the error, replacing exactly one infinite endpoint of a molecule costs at most 1/d(x_i,y_i). Replacing both costs at most 2/d(x_i,y_i). Either is at most 1, since distinct infinite words have distance 2. If the molecule is incident to p or q, at most one point moves and the original distance is at least 2, so the cost is at most 1/2. If D is the sum of |a_i| over molecules incident to either new endpoint, this yields ||gamma-nu||<=||nu||-D/2. Also s(nu)<=D: an incident molecule contributes to the sum of absolute endpoint coordinates at most 1/2 if it touches one endpoint, and at most 2/4 if it joins p to q. This proves (1).

## Uniform ball covering of the full unit sphere

The original Theorem 18, using its Lemma 20, provides a countable set of centres in 2 S_{X0} with every unit vector of X0 at distance at most 3/2 from some centre. Those norms and distances are unchanged in X.

Let ||mu||=1. If s(mu)<1/16, put mu0=mu-c_p(mu)delta(p)-c_q(mu)delta(q). This belongs to X0. Indeed the bounded subtraction map sends the dense set of finite vectors to F(M0), so its image lies in the closed subspace X0. Since both endpoints are at distance 2 from the base point, ||mu-mu0||<=2s(mu). In particular mu0 is nonzero, and ||mu-mu0/||mu0||||<=4s(mu)<1/4. The old countable centres now give one of norm 2 within 7/4 of mu.

If s(mu)>=1/16, choose a finite unit vector nu within 1/512 of mu. By (1) and the bound on s, its gamma satisfies

    ||gamma||-||gamma-mu||
      >= s(nu)/2-||nu-mu||
      > 1/32 - 3/1024
      = 29/1024.

Use a countable dense subset of the radius-2 closed ball of Y to approximate gamma within 1/512. The difference of norm and distance decreases by less than 1/256, so the resulting centre a still satisfies ||a||-||a-mu||>25/1024. The union of both sets of centres is countable, with norms at most 2. Retain the centres whose norms exceed 1/64, assigning the open radius ||a||-1/64. The two estimates prove coverage of S_X, and each ball stays at distance at least 1/64 from zero. Its radii are uniformly bounded. Thus F(M) has UBCP.

## Use of earlier results

The old construction alone does not have the requested whole-segment identity. Its BCP can be used for X0, which is insufficient for endpoint-containing vectors; (1) supplies the additional uniform gap. The source's preceding example proves failure for one different whole-segment distance and does not transfer to M. Exact title, author, later arXiv versions, and GitHub/Lean searches did not locate a same-scope answer. This proof concerns the source's real Lipschitz-free space.
