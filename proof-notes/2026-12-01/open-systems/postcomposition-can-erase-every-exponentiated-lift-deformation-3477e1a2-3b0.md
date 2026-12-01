# Postcomposition can erase every exponentiated lift deformation

[Research question card](../../../problems/open-systems/postcomposition-can-erase-every-exponentiated-lift-deformation-3477e1a2-3b0.md)

## Original problem

Let A and B be cohomologically unital A∞-categories over a field k of characteristic 0, let f: H^0(A) → H^0(B) be a k-linear functor admitting a lift F: A → B (so H^0(F) is naturally isomorphic to f), and let HH^1_+(A,A) be the subgroup of first Hochschild cohomology consisting of classes of Hochschild weight greater than 1, with its Baker-Campbell-Hausdorff product. For each h in HH^1_+(A,A), let exp(h) be the A∞-endofunctor of A supplied by the pre-Lie exponential construction, which induces the identity on H^0(A). Does h ↦ [F ∘ exp(h)] define a well-defined injective map from HH^1_+(A,A) to the set of homotopy classes of A∞-functors A → B?

[Section 7, Remark 7.3](https://arxiv.org/abs/2405.14448v3)

## Result

The proposed universal injectivity is false, over every field of characteristic zero. In the example the original absolute exponential of the source is injective even modulo weak equivalence, the lifted $k$-linear $H^0$-functor has a unique lift up to the paper's homotopy, and $HH^1_+(A,A)\ne0$.

## Proof and verification

Sebastian Opper, [*Integration of Hochschild cohomology, derived Picard groups and uniqueness of lifts*, arXiv:2405.14448v3, Remark 7.3](https://arxiv.org/pdf/2405.14448v3#page=50). It proposes injectivity of \(h\mapsto[F\circ\exp(h)]\) for general liftable \(f\), and anticipates a vanishing obstruction to uniqueness of lifts.

**Scope.** The proposed universal injectivity is false, over every field of characteristic zero. In the example the original absolute exponential of the source is injective even modulo weak equivalence, the lifted \(k\)-linear \(H^0\)-functor has a unique lift up to the paper's homotopy, and \(HH^1_+(A,A)\ne0\).

## 1. A nonzero weight-two class

Use one-object strictly unital dg categories, or equivalently dg algebras. Let
\[
A=k1\oplus kx\oplus ky,\quad |1|=0,\quad |x|=|y|=1,\quad
(kx\oplus ky)^2=0,\quad d=0,\qquad B=k,\quad F=\epsilon:A\to k.
\]
Here \(\epsilon(1)=1,\epsilon(x)=\epsilon(y)=0\). This is a strict lift of the identity of the one-object \(k\)-linear category \(H^0(A)=H^0(B)=k\).

Define the only nonzero Taylor coefficient of a Hochschild cochain \(u\) by \(u_2(x,x)=y\), with the other basis inputs zero. Its ordinary internal degree is \(-1\), so its shifted Hochschild degree is \(0\) (total Hochschild degree \(1\) in Definition 3.23). Its weight is two. In arity three on the augmentation ideal the Hochschild differential is zero: all adjacent products and the left/right products with \(u_2\)'s output vanish. On a unit input the differential vanishes because the normalized Hochschild subspace is a subcomplex (source Definition 3.24 and Proposition 3.25). There are no other differential components since only binary multiplication is present. Thus \(u\) is closed.

Even in the full Hochschild complex the arity-two output of a coboundary at \((x,x)\) lies in \(kx\). In fact only the arity-one part \(v_1\) of a potential primitive can contribute, \(v_1\) has internal degree \(-1\), and the formula uses \(xv_1(x),v_1(x)x,v_1(x^2)\) with signs. The last is zero and \(v_1(x)\in k1\). Hence \(u_2(x,x)=y\) proves \(0\ne[u]\in W_2HH^1(A,A)=HH^1_+(A,A)\), without any assumption about an allowable primitive's normalization or higher components.

## 2. Distinct deformations have identical compositions

Any term \(u\star u\) is zero because every nonzero inner evaluation lands in \(ky\) and the outer cochain only acts on \(x,x\). The source pre-Lie exponential of \(u\) has linear coefficient identity, binary coefficient \(u_2\) in the corresponding shifted convention, and all higher Taylor coefficients zero. The same formulas give an inverse using \(-u\). In postcomposition with strict \(F\), every Taylor coefficient is obtained by \(\epsilon\) acting on the corresponding coefficient of the self-functor. Therefore \(F\circ\exp(u)=F=F\circ\exp(0)\) as actual functors, hence in particular in homotopy classes. As in Theorem 6.23(1) of the source, the exponential is already defined on cohomology modulo homotopy; postcomposition preserves that homotopy by composing the representing bar coderivation with the outer dg cofunctor. Its arity-zero identity component remains identity under the cohomologically unital outer functor, at the level of cohomology (for the displayed strict example it remains exactly identity). The counterexample only needs the identical Taylor coefficients just computed.

## 3. The uniqueness expectation also fails

Every cohomologically unital \(A_\infty\)-functor \(G:A\to k\) is homotopic to a strictly unital one by [Canonaco–Ornaghi–Stellari, arXiv:2404.06610v3, Remark 1.11, Definition 1.12 and Lemma 4.1](https://arxiv.org/pdf/2404.06610v3#page=32). Over a field cohomologically unital and unital agree for the purpose of that result, and \(A\) has a split unit as a complex. With strict units any higher component vanishes on a unit input. On \(n\) degree-one inputs its unshifted output degree is \(n+(1-n)=1\), absent in \(k\). The linear component sends \(1\) to \(1\) and annihilates the positive-degree subspace. Thus the only strictly unital representative is \(F\), giving uniqueness up to homotopy and in particular weak equivalence. One can check compatibility of the two references directly: the strictification homotopy has identity object components and is a closed degree-zero coderivation in the bar model, which is a homotopy in Opper's convention.

The degree-zero graded center of \(H^\bullet(A)=A\) equals \(k1\). Every element there is represented by the arity-zero cochain given by the corresponding scalar unit, which commutes with binary multiplication and is closed. Thus Opper's \(\Pi_0\) has the invertible elements in its image. Corollary 6.24 gives injectivity of the source \(\exp_A\) even after weak equivalence. Hence this is a counterexample also with the absolute exponential hypothesis mentioned after Remark 7.3.

## Source boundary

The source's Theorem 7.2 requires uniqueness of lifts of an equivalence and a weakly invertible lift in its argument. Although \(H^0(F)\) is the identity in this example, \(F\) is not a quasi-equivalence since it kills \(H^1(A)\); in fact \(F\) is not weakly invertible, and this distinction is decisive when using that cancellation argument. The counterexample addresses Remark 7.3 and its proposed right action. The author's current publication list, the source arXiv v3, later author papers arXiv:2601.06018 and 2510.11543, and targeted title/identifier/remark searches in GitHub and Lean were checked for same-scope coverage. The later papers study graded gentle algebras or Fukaya autoequivalences; neither provided this failure for arbitrary lifts in the checked scope. The proof uses the established strictification and exponential results only in the roles stated above.
