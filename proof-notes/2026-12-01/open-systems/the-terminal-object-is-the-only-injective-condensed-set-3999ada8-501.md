# The terminal object is the only injective condensed set

[Research question card](../../../problems/open-systems/the-terminal-object-is-the-only-injective-condensed-set-3999ada8-501.md)

## Original problem

Let Cond be the category of condensed sets, equivalently the sifted cocompletion of the category Extr of extremally disconnected compact Hausdorff spaces. Does there exist an object I of Cond not isomorphic to the terminal one-point condensed set * such that, for every regular monomorphism X -> Y in Cond and every morphism X -> I, there is an extension Y -> I? Equivalently, are there injective condensed sets other than *? The known baseline is that every such I admits an epimorphism from a compact Hausdorff space; the canonical candidate is the unit interval [0,1].

[Section 2.5.1](https://arxiv.org/abs/2503.22699)

## Result

In the full size-varying category $\mathrm{Cond}$ of condensed sets used by the notes, the terminal object is the only object injective with respect to all regular monomorphisms. The proof detects nonterminal objects by sections on extremally disconnected compact spaces and therefore also covers objects with only one ordinary point.

## Proof and verification

Noa Bihlmaier, Nick Ruoff, and Philipp Schmale, [*Aspects of Condensed Mathematics — From Abstract Nonsense to Ergodic Theory*, arXiv:2503.22699v1, Question 2.5.4](https://arxiv.org/pdf/2503.22699v1#page=148).

**Scope.** In the full size-varying category \(\mathrm{Cond}\) of condensed sets used by the notes, the terminal object is the only object injective with respect to all regular monomorphisms. The proof detects nonterminal objects by sections on extremally disconnected compact spaces and therefore also covers objects with only one ordinary point.

## A compact cover of an injective object

Suppose \(I\) is injective. Choose an epimorphism \(\coprod_i E_i\to I\) from a set-indexed coproduct of extremally disconnected compact Hausdorff spaces; these are projective generators by the source's Proposition 2.5.2 and preceding paragraph. Its topological disjoint union \(Q\) is completely regular. As a condensed set \(Q\) is the coproduct \(\coprod_i E_i\): a continuous map from a compact test space meets only finitely many components and splits on their clopen preimages, which is exactly the coproduct sheaf description. The inclusion \(Q\to\beta Q\) is a monomorphism in \(\mathrm{Cond}\) by sectionwise injectivity, hence regular by Proposition 2.4.14(i). Extend the epimorphism to a map \(K=\beta Q\to I\); it is again epic since its composite with \(Q\to K\) is epic. This is the compact-cover reduction already described immediately after Question 2.5.4.

Injectivity against \(\varnothing\to *\) supplies a point of \(I\). If \(I\) is nonterminal, there must be an extremally disconnected compact Hausdorff \(E\) and two distinct maps \(i_0,i_1:E\to I\). If every represented \(I(E)\) were a singleton, \(I\to *\) would be an isomorphism on the whole extremally disconnected test category, which determines the sheaf. A point guarantees that none of the \(I(E)\) is empty.

## Too many extensions over a single large compact test

Choose any infinite cardinal \(\kappa\ge\max\{|K|,|E|\}\). Let \(D\) be a discrete set of size \(\kappa\), let \(S=\beta D\), and write \(S_{\rm disc}\) for its underlying set with the discrete topology. The map \(S_{\rm disc}\to S\) is a monomorphism in Cond (sectionwise injection), and thus regular. Its product with \(E\) is also regular. Since products distribute over coproducts in Cond (Lemma 2.4.12(i)),
\[
S_{\rm disc}\times E\simeq\coprod_{s\in |S|} E.
\]
Consequently every assignment \(s\mapsto i_0\) or \(i_1\) yields a distinct morphism \(S_{\rm disc}\times E\to I\). All extend over \(S\times E\) by injectivity:
\[
\bigl|\operatorname{Hom}_{\mathrm{Cond}}(S\times E,I)\bigr|\ge 2^{|S|}.
\tag{1}
\]

There is a competing upper bound. The discrete set \(D\times|E|\) has size \(\kappa\) and maps densely into \(S\times E\) by the natural inclusion; \(E\) is nonempty because its section set has distinct elements. The map extends to a continuous surjection
\[
P=\beta(D\times|E|_{\rm disc})\ \longrightarrow S\times E
\]
by the universal property of Stone–Čech and compactness. Here \(D\times|E|_{\rm disc}\) means the entire product is discrete. A continuous surjection of compact Hausdorff spaces is an epimorphism in \(\mathrm{Cond}\), as every extremally disconnected test lifts along it. Precomposition therefore embeds \(\operatorname{Hom}(S\times E,I)\) into \(\operatorname{Hom}(P,I)\). The test \(P\) is extremally disconnected and projective in \(\mathrm{Cond}\), so composing with \(K\twoheadrightarrow I\) yields a surjection \(\operatorname{Hom}(P,K)\twoheadrightarrow\operatorname{Hom}(P,I)\). Maps between these represented compact Hausdorff spaces are ordinary continuous maps. Since \(K\) is Hausdorff, each such map is determined by its restriction to the dense discrete subset of size \(\kappa\). Therefore
\[
\bigl|\operatorname{Hom}(S\times E,I)\bigr|\le |K|^\kappa\le 2^\kappa.
\tag{2}
\]

For completeness \(|S|\ge 2^\kappa\). Identify \(D\) with the set of finite subsets of \(\kappa\). For each \(a\in\kappa\) let \(U_a=\{F\in D:a\in F\}\). Any consistent choice of one of \(U_a,U_a^\complement\) for every \(a\) has the finite intersection property, realized for any finite requirements by the finite set of required positive coordinates. Extend each such family to an ultrafilter on \(D\). Distinct choices give distinct points of \(\beta D\). Thus \(2^{|S|}\ge 2^{2^\kappa}>2^\kappa\), contradicting (1)–(2). The terminal object is injective by uniqueness of all arrows into it.

## Comparison with prior scope

The source itself contains the compact-cover argument and the categorical facts used above. The new implication uses a represented section to distinguish two choices, then compares arbitrary assignments to the points of a Stone–Čech compactification against the number of continuous lifts determined on its small dense set. It does not assume that point evaluations distinguish arbitrary condensed morphisms. [Scholze's related result for condensed abelian groups](https://mathoverflow.net/questions/352448/are-there-enough-injectives-in-condensed-abelian-groups/356261) appears in the notes as Lemma 4.2.39; it treats an additive category and its splitting argument does not establish the set version. The small \(\kappa\)-condensed Grothendieck topoi have injective objects, while the displayed test here may be chosen after the size of the compact cover in the full \(\mathrm{Cond}\). Checked current arXiv source, its publicly linked supervision/author record, discussions of injective condensed objects, and targeted GitHub and Lean queries did not identify an exact prior solution of Question 2.5.4.
