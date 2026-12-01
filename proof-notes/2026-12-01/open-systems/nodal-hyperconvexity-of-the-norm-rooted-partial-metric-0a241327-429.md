# Nodal hyperconvexity of the norm-rooted partial metric

[Research question card](../../../problems/open-systems/nodal-hyperconvexity-of-the-norm-rooted-partial-metric-0a241327-429.md)

## Original problem

Let (E,||.||) be any normed space and define p:E x E -> [0,infinity) by p(x,y)=(||x-y||+||x||+||y||)/2. For x in E and r>0, write B̄_p(x,r)={y in E:p(x,y)<=p(x,x)+r}. Example 13 shows that (E,p) is AP-hyperconvex. Is (E,p) also nodally hyperconvex; that is, for every index set I and every family {B̄_p(x_i,r_i)}_{i in I} with x_i in E, r_i>0, and p(x_i,x_j)<=r_i+r_j for all i,j in I, does there exist x in E such that p(x,x_i)<=p(x,x)+r_i for every i in I?

[Section 5](https://arxiv.org/abs/2601.02279)

## Result

Every normed space $E$, without restrictions on dimension or completeness, and every admissible indexed family for the original nodal definition. The answer to question (1) is yes.

## Proof and verification

Original: Bugajewski, Kasprzak and Olela-Otafudu, *Hyperconvexity in Partial Metric Spaces: Challenges and Outlooks*, [arXiv:2601.02279v2, §5 question (1)](https://arxiv.org/html/2601.02279v2#S5), using Definition 5 and Example 13.

**Scope.** Every normed space \(E\), without restrictions on dimension or completeness, and every admissible indexed family for the original nodal definition. The answer to question (1) is yes.

## A root criterion

Suppose a partial metric \(p\) on a nonempty set \(X\) has a point \(o\) satisfying
\[
p(o,x)\le p(o,o)+p(x,x)\qquad (x\in X).
\]
Let \((x_i,r_i)_{i\in I}\) be an arbitrary family from the original definition, so \(r_i>0\) and \(p(x_i,x_j)\le r_i+r_j\) for all \(i,j\). If some \(i\) has \(r_i\le p(x_i,x_i)\), then \(z=x_i\) works, since for every \(j\),
\[
p(z,x_j)\le r_i+r_j\le p(z,z)+r_j.
\]
(The \(j=i\) inequality also follows just from positivity of \(r_i\).)
In the remaining case all \(r_i>p(x_i,x_i)\), so \(z=o\) gives
\[
p(z,x_i)\le p(z,z)+p(x_i,x_i) < p(z,z)+r_i.
\]
The latter choice also handles the empty family. This proves nodal hyperconvexity.

For Example 13,
\[
p(x,y)=\tfrac12(\|x-y\|+\|x\|+\|y\|),\qquad
p(0,x)=\|x\|=p(x,x),\qquad p(0,0)=0.
\]
The criterion applies with the origin. The move from the AP witness in Example 13 to a nodal witness is the switch of center at the self-distance threshold. There is no assertion that general AP-hyperconvex partial metrics are nodally hyperconvex.

## Prior-work check

The precise question is present in the current public arXiv v2. The [coauthor's publication list](https://sites.google.com/view/olivierolelaotafudu/accueil/publications) lists this item as a preprint. Exact title, author/topic, and public GitHub/Lean-oriented queries found the source and related presentations, with no same-question proof exposed in the records returned. Example 13 supplies the root identity, and Definition 5 supplies the contractual hypotheses. The argument above shows why the stated AP observation alone can be completed to the requested nodal assertion.
