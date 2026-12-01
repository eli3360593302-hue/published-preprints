# Internal categories of elements in a genuinely nonextensive category

[Research question card](../../../problems/open-systems/internal-categories-of-elements-in-a-genuinely-nonextensive-category-17fed0f5-33c.md)

## Original problem

Does there exist a category E that is not extensive, together with a small category A and a pseudofunctor D:A -> Cat(E), such that E admits an internal category of elements of D in the following sense: for every arrow phi:A -> B in A, the pullback D_phi = D(A)_0 times_{D(phi)_0,D(B)_0,s} D(B)_1 exists; the iterated pullbacks D_{phi_1;...;phi_n} associated to every composable chain (phi_1,...,phi_n) in A exist; the coproducts D_0 = coproduct_{A in A_0} D(A)_0 and coproduct_{(phi_1,...,phi_n) in A_n} D_{phi_1;...;phi_n} exist and are disjoint for every n >= 1; and, writing D_1 = coproduct_{phi in A_1} D_phi and letting s,t:D_1 -> D_0 be induced by the source and target maps, each latter coproduct is isomorphic to the n-fold pullback D_1 times_t,s ... times_t,s D_1? In other words, find a genuinely non-extensive E in which precisely the pullbacks and disjoint coproducts needed for this construction commute as required, although E is not extensive overall.

[Section 6](https://arxiv.org/abs/2407.18971)

## Result

**Answer to yes.** Salja, [*Pseudocolimits of Small Filtered Diagrams of Internal Categories*, arXiv:2407.18971v1, §6 final paragraph, PDF p.223](https://arxiv.org/pdf/2407.18971v1#page=223), asks for an ambient category failing extensivity but satisfying the pullback/coproduct requirements for a particular diagram. Below the ambient category is pointed sets, the diagram is nonconstant, the index has a nonidentity arrow, and one fiber is nondiscrete. In fact every ordinary small category-valued pseudofunctor gives such a diagram by the same construction. This answers the existence of the category of elements with the exact specified comparison maps, which is earlier than imposing the internal fractions axioms.

## Proof and verification

**Answer to yes.** Salja, [*Pseudocolimits of Small Filtered Diagrams of Internal Categories*, arXiv:2407.18971v1, §6 final paragraph, PDF p.223](https://arxiv.org/pdf/2407.18971v1#page=223), asks for an ambient category failing extensivity but satisfying the pullback/coproduct requirements for a particular diagram. Below the ambient category is pointed sets, the diagram is nonconstant, the index has a nonidentity arrow, and one fiber is nondiscrete. In fact every ordinary small category-valued pseudofunctor gives such a diagram by the same construction. This answers the existence of the category of elements with the exact specified comparison maps, which is earlier than imposing the internal fractions axioms.

## Ambient failure and a restricted compatibility

Let \(E=\mathbf{Set}_*\), whose coproduct is the wedge and whose pullbacks are computed on underlying sets with the corresponding basepoint. Wedge injections are injective, and two distinct summands intersect in the singleton initial pointed set, so the coproducts are disjoint. But consider the constant basepoint map \(X\to U\vee V\) where \(X,U,V\) each have two elements. Pullback along each injection gives \(X\). The canonical sum of these two pullbacks gives the fold \(X\vee X\to X\), not an isomorphism: the two nonbasepoints have the same image. Hence \(E\) is not extensive.

Define \(J:\mathbf{Set}\to E\) by \(J(S)=S\sqcup\{*\}\) and \(J(f)|_S=f\), \(J(f)(*)=*\). It preserves small coproducts by the wedge construction. It also preserves every pullback of a span in \(\mathbf{Set}\), by the canonical comparison
\[
 J(X\times_ZY)\ \longrightarrow\ J(X)\times_{J(Z)}J(Y).
\]
In the right-hand set, a pair either has both entries ordinary with \(f(x)=g(y)\), or both entries basepoint. The mixed cases fail because \(J(f)\) and \(J(g)\) preserve ordinary membership. Thus the comparison is a pointed bijection. This preservation of pullbacks of the *original diagrams* is enough; the ambient failure involves an ordinary point sent to the basepoint, which never occurs among maps in the image of \(J\).

## Return to all original comparison maps

For an ordinary small category \(C\), applying \(J\) to its sets of objects and arrows and its structure maps defines an internal category, because \(J\) preserves the composition pullbacks. On functors and natural transformations the same assignments respect compositions, so one may lift an ordinary category-valued pseudofunctor \(F\) to \(D=JF\). In particular take the ordinal \([1]\) as index, \(F(0)=\mathbf1\), \(F(1)=[1]\), and let the unique nonidentity arrow be sent to the inclusion of the first object. If using the equivalent contravariant display in the source, take the opposite of this indexing category. This is a strict diagram and a fortiori a pseudofunctor.

For each arrow \(\phi\) and each composable chain \(\boldsymbol{\phi}\), the objects \(D_\phi\) and \(D_{\boldsymbol{\phi}}\) of Def. 1.1.1 are canonically \(J(F_\phi)\) and \(J(F_{\boldsymbol{\phi}})\), where the latter notation uses the ordinary corresponding sets of arrows over the indicated arrow and of composable strings over the indicated chain. Indeed the defining pullbacks lift under the above pullback argument, and their maps agree on each ordinary entry and the basepoint. The wedge sums over all objects or strings give \(J(\bigsqcup F(a)_0)\) and \(J(\bigsqcup_{\boldsymbol{\phi}}F_{\boldsymbol{\phi}})\) canonically. The ordinary Grothendieck construction has object and arrow sets those sums in degrees 0 and 1, and its \(n\)-fold composable-arrow pullback decomposes as the sum over chains, by the unique ordinary underlying chain. Applying \(J\) to that bijection gives the exact comparison with the \(n\)-fold pullback of \(D_1\) over \(D_0\) for every \(n\ge1\), including chains with identities.

Equivalently, in the pointed comparison a composable string consists entirely of ordinary arrows or entirely of the basepoint arrow: mixed strings cannot match at an object. The latter case is represented precisely once in the wedge. This checks the canonical comparison without substituting an abstract isomorphism of the same cardinality. Identities and composition on the extra basepoint are its identity; on the ordinary arrows they are the ordinary Grothendieck identities and composition. The output is the Grothendieck construction with a single isolated basepoint object. All the indicated coproducts are disjoint and all the specified pullbacks exist.

## Source check

The source's [Def. 1.1.1 and Introduction](https://arxiv.org/pdf/2407.18971v1#page=9) already give the abstract conditions, and its §6 mentions Lie groupoid diagrams as a prospective direction while explicitly asking for nonextensive ambient examples. The [arXiv record](https://arxiv.org/abs/2407.18971) points to the earlier [author's Dalhousie thesis](https://hdl.handle.net/10222/81928). The public follow-up and title/GitHub/Lean searches did not show this exact pointed-set comparison and nonextensivity example. The ordinary Grothendieck construction and the elementary preservation properties of adjoining a disjoint basepoint are the ingredients; the general diagram statement above is their explicit return to each requirement of the original question.
