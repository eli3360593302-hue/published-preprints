# A map of distinguished triangles with unequal vertical cone objects

[Research question card](../../../problems/open-systems/a-map-of-distinguished-triangles-with-unequal-vertical-cone-objects-ea05168e-523.md)

## Original problem

Let C be a triangulated category in the sense of Verdier, and let
A --f--> B --g--> C --h--> A[1]
|a        |b        |c        |a[1]
v         v         v         v
A' --f'-> B' --g'-> C' --h'-> A'[1]
be a commutative diagram whose two rows are distinguished triangles, with a:A->A' an isomorphism. Must a cone of b:B->B' be isomorphic in C to a cone of c:C->C'? No compatibility of this isomorphism with the displayed diagram is required.

[Section 2](https://arxiv.org/abs/0708.4386)

## Result

Canonaco–Künzer Question 2.2, without either head-finiteness hypothesis. The universal assertion has a counterexample in the triangulated homotopy category of bounded complexes of projective modules over a commutative rational algebra.

## Proof and verification

**Scope.** Canonaco–Künzer Question 2.2, without either head-finiteness hypothesis. The universal assertion has a counterexample in the triangulated homotopy category of bounded complexes of projective modules over a commutative rational algebra.

## Original problem

[Author copy, Proposition 2.1 and Question 2.2, pp. 3–4](https://pnp.mathematik.uni-stuttgart.de/lexmath/kuenzer/crit_cart.pdf#page=3), also [arXiv v1](https://arxiv.org/pdf/0708.4386#page=4). In a morphism of distinguished triangles \((a,b,c)\) with \(a\) an isomorphism, the question asks if the cone objects of \(b\) and \(c\) must be abstractly isomorphic. Neither head-finiteness condition is retained. No compatibility of the proposed isomorphism is imposed.

## A diagram of the stated type

Use cohomological complexes, \(X[1]^i=X^{i+1}\), and let
\[
 R=\mathbb Q[t,x]/(x^2,t^2x),\qquad
 {\cal C}=K^b(\operatorname{proj}R).
\]
Here each copy of \(R\) is a finite free module. For a scalar \(r\) write \(C_r\) for the usual cochain mapping cone of \(r:R[0]\to R[0]\). It has terms \(R\) in degrees \(-1,0\), differential multiplication by \(r\), inclusion \(i_r:R[0]\to C_r\) in degree zero and projection \(p_r:C_r\to R[1]\) in degree \(-1\). Consider the two standard distinguished triangles for \(r=t\) and \(r=xt\). Take \(a=1_R\) on their first terms, \(b=x\) on their second terms and \(c:C_t\to C_{xt}\) given by \(1+t\) in degree \(-1\) and \(x\) in degree zero.

This is a chain map because \(xt(1+t)=xt\). The first square commutes by \(bt=(xt)a\), and the second commutes by the degree-zero component of \(c\). The last square commutes in \(K^b\): the difference \(p_{xt}c-a[1]p_t\) in degree \(-1\) is multiplication by \(t\). It is the coboundary of the degree-\(-1\) homotopy whose only component \(C_t^0\to R[1]^{-1}\) is the identity. Thus these are precisely the original diagram hypotheses.

## The two cone objects

The cone of \(b\) is the two-term \(C_x\). The cone of the indicated representative of \(c\) is the three-term complex in degrees \(-2,-1,0\)
\[
 R\xrightarrow{(1+t,-t)^{\mathsf T}} R^2 \xrightarrow{(xt,x)}R.
\]
In degree \(-1\), put \(u=a_1+b_1\) and \(w=b_1+t u\), where \(a_1,b_1\) are the old coordinates. The transformation is invertible, with \(b_1=w-tu\) and \(a_1=(1+t)u-w\). In the new coordinates the first differential is \((1,0)^{\mathsf T}\). The second sends
\[
 (u,w)\longmapsto
 [xt(1+t)-xt]u+[x-xt]w = x(1-t)w.
\]
Consequently the cone of \(c\) is the direct sum of a contractible complex in degrees \(-2,-1\) and \(C_{x(1-t)}\) in degrees \(-1,0\).

Suppose \(C_x\simeq C_{x(1-t)}\) in \(K^b(\operatorname{proj}R)\). A chain map realizing this equivalence has components \(z_{-1},z_0\in R\), with a chain homotopy inverse. Reduce the inverse identities modulo \((x)\). The two reduced complexes have zero differential, so that the two components \(z_{-1},z_0\) reduce to units of \(R/(x)=\mathbb Q[t]\), hence to nonzero constants \(\lambda_{-1},\lambda_0\). The chain-map identity is \(z_0 x=x(1-t)z_{-1}\). The \(\mathbb Q[t]\)-linear kernel of \(f(t)\mapsto x f(t)\) is exactly \((t^2)\): this follows from the monomial relations defining \(R\). Since \(x^2=0\), the identity would give
\[
 \lambda_0=(1-t)\lambda_{-1}\pmod {t^2}.
\]
Comparing the coefficient of \(t\) contradicts \(\lambda_{-1}\ne0\). Hence even an abstract isomorphism of the cone objects is impossible. This answers Question 2.2 in the negative.

Both corner endomorphism rings fall outside the head-finite cases: reduction modulo \(x\) gives \(\operatorname{End}(R[0])\twoheadrightarrow\mathbb Q[t]\) and reduction followed by the degree-zero component gives \(\operatorname{End}(C_{xt})\twoheadrightarrow\mathbb Q[t]\). For the latter, homotopies reduce to zero and scalar multiples of the identity give surjectivity. The Jacobson radical maps into the zero radical of \(\mathbb Q[t]\). Its non-Artinian quotient therefore rules out an Artinian semisimple head in either case.

## Prior result boundary

The source Section 3 proves failure of a cone isomorphism compatible with the diagram. Its displayed vertical triangles have the same third object in that counterexample. The two different abstract cone objects above use the polynomial unit condition after homotopy reduction. [Christensen–Frankland, On good morphisms of exact triangles, Section 6](https://arxiv.org/pdf/2008.03643#page=16), relates good maps of triangles and homotopy-cartesian squares, and does not provide the abstract nonisomorphism here. Exact-title, authors, question-language, arXiv, GitHub and Lean searches did not surface a same-scope answer. Question 2.3 requires an induced isomorphism in each direction and is a separate problem.
