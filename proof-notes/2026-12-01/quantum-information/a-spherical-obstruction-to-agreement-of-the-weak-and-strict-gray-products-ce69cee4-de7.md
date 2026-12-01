# A spherical obstruction to agreement of the weak and strict Gray products

[Research question card](../../../problems/quantum-information/a-spherical-obstruction-to-agreement-of-the-weak-and-strict-gray-products-ce69cee4-de7.md)

## Original problem

For every pair C,D of gaunt strict omega-categories, meaning strict omega-categories in which every invertible k-morphism is an identity for each k >= 1, regard C and D as (infinity,infinity)-categories via the fully faithful inclusion Gaunt into Cat_(infinity,infinity). Does Campion's lax tensor product C tensor D in Cat_(infinity,infinity), the colimit-preserving extension of the tensor product on Gray cubes, again lie in Gaunt? Equivalently, does the restriction of this infinity-categorical tensor product to Gaunt agree with the strict Crans--Gray lax tensor product C tensor^strict D of strict omega-categories?

[Section 2.3](https://arxiv.org/abs/2508.16787)

## Result

A spherical obstruction to agreement of the weak and strict Gray products.

For the pair $C=D=B^2\mathbb N$ of gaunt strict $2$-categories, the lax Gray product $C\otimes D$ in $\mathrm{Cat}_{(\infty,\infty)}$ is not gaunt, and it is not equivalent there to $C\otimes_{\mathrm{str}} D$. The latter is itself gaunt. The weak product has groupoidification with $\pi_4=0$. The strict product has a spherical class detected with value $1$ by a map to a model of $K(\mathbb Z,4)$ after groupoidification.

## Proof and verification

**Scope.** For the pair \(C=D=B^2\mathbb N\) of gaunt strict \(2\)-categories, the lax Gray product \(C\otimes D\) in \(\mathrm{Cat}_{(\infty,\infty)}\) is not gaunt, and it is not equivalent there to \(C\otimes_{\mathrm{str}} D\). The latter is itself gaunt. The weak product has groupoidification with \(\pi_4=0\). The strict product has a spherical class detected with value \(1\) by a map to a model of \(K(\mathbb Z,4)\) after groupoidification.

## Target and conventions

Theo Johnson-Freyd and David Reutter, *How to build a Hopf algebra*, [arXiv:2508.16787v2](https://arxiv.org/pdf/2508.16787v2#page=13), §2.3, Warning 2.8 (PDF p. 13), asks whether the strict Crans–Gray and the weak Campion lax Gray products agree on all gaunt strict \(\omega\)-categories. Their §2.4 Lemma 2.17(2) and its proof identify the gauntification of the weak product with the **strict** product on gaunt inputs. We show the strict target is gaunt in this example and distinguish its homotopy type from the weak product, settling the closure wording as well. This is the full \((\infty,\infty)\) problem.

Write \(U(X)\) for groupoidification to spaces, \(D_j\) for the free strict \(j\)-globe, and \(\partial D_j\) for its globular boundary. For a commutative monoid \(M\), \(B^j M\) has one cell below degree \(j\), the degree-\(j\) cells \(M\), composition given by addition, and only identities in higher degrees. Thus \(C=B^2\mathbb N\) is gaunt. It is free on one object and one \(2\)-cell whose two boundary \(1\)-cells are the identity: equivalently \(C=D_2\amalg_{\partial D_2}D_0\) in strict \(\omega\)-categories. Indeed interchange on endomorphisms of the unique \(1\)-cell forces the two compositions there to agree and commute, and the free commutative monoid on one generator is \(\mathbb N\).

## 1. Groupoidification of the weak product

Groupoidification for Campion's weak Gray tensor is strong monoidal. Here is a check of the applicable localization. In the flagged model, forcing the collapse maps \(\Sigma^i([1]\to D_0)\) to be equivalences for \(i\ge0\) imposes that all degeneracy maps between successive globular mapping spaces are equivalences. The globular components are then constant at the space in degree \(0\). The Segal description on \(\Theta\) gives the constant presheaf for that space, since the diagram expressing each object of \(\Theta\) as its globular pasting is connected and contractible. Conversely every such constant presheaf is local. These are the spaces as flagged categories, and they are already Rezk complete. Equivalently the localization inverts all cells. This family of maps is of the form allowed by [Campion, arXiv:2311.00205v1, Theorem 3.14](https://arxiv.org/pdf/2311.00205#page=15), and the weak tensor on Rezk-complete categories is the reflected tensor of Cor. 3.15. The resulting monoidal structure on spaces is cartesian: both the reflected product and the cartesian product preserve colimits per variable, and the natural comparison given by projection to the unit is an equivalence at the pair \((*,*)\). The point generates spaces by colimits, so this gives \(U(X\otimes Y)\simeq U(X)\times U(Y)\).

We use the natural comparison of the homotopy type of a gaunt strict \(\omega\)-category \(A\) to its Street nerve \(N_{\rm St}A\). On \(\Theta\), the image of a gaunt \(A\) is its discrete cellular nerve \(\operatorname{Hom}_{\mathrm{str}}(-,A)\), and the groupoidification is the space-valued colimit of this presheaf, by adjunction with constant presheaves. This colimit is the classifying space of the category of elements. [Ara–Maltsiniotis, *Comparaison des nerfs n-catégoriques*, arXiv:2010.00266v2, Theorem 5.8 and Remark 5.10](https://arxiv.org/pdf/2010.00266v2#page=32), compare exactly that homotopy type with \(|N_{\rm St}A|\), by natural weak equivalences on categories of elements. In particular [Ara, *A Quillen Theorem B for strict infinity-categories*, arXiv:1808.02650v2, Theorem 4.9 and Example 4.10](https://arxiv.org/pdf/1808.02650v2#page=26) compute \(U(B^2\mathbb N)\simeq K(\mathbb Z,2)\). Consequently
\[
 U(C\otimes C)\simeq K(\mathbb Z,2)\times K(\mathbb Z,2),\qquad
 \pi_4 U(C\otimes C)=0 .
\tag{1}
\]

## 2. A 4-cell in the strict product and a cell count

Put \(T=C\otimes_{\mathrm{str}}C\), and denote the image of the generating \(2\)-cell of \(D_2\to C\) by \(a=1\in\mathbb N\). The strict product is cocontinuous in each variable. Using the two displayed pushouts for \(C\), it follows that \(T\) is generated by the images of all atoms of \(D_2\otimes_{\mathrm{str}}D_2\). More explicitly, the additional pushout objects \(D_0\otimes_{\mathrm{str}} D_2,\ D_2\otimes_{\mathrm{str}}D_0,\ D_0\otimes_{\mathrm{str}}D_0\) map to \(T\) through \(D_2\otimes_{\mathrm{str}}D_2\) by choosing vertices in the relevant factors. A colimit of strict categories is generated by the images of the cells of its diagram: the subcategory they generate receives the cocone and hence its inclusion into the colimit has a section whose composite with the inclusion is the identity of the colimit.

In the Steiner chain model the product of the two globes is strong Steiner, freely generated by the atoms of the tensor basis \(e\otimes e'\) in bidegrees \(0\le \deg e,\deg e'\le2\); [Ara–Lucas, *The folk model category structure on strict \(\omega\)-categories is monoidal*, §2, Theorems 2.8 and 2.10, §2.11](https://arxiv.org/pdf/1909.13564v2#page=16). Any atom having a degree-one factor maps to an identity in \(T\). Indeed its map from the appropriate tensor of smaller globes factors through the degeneracy \(D_1\to D_0\) in that factor. Under Steiner this map kills the corresponding top-degree basis chain. The image of a Steiner atom with zero top chain is an identity. For the factoring of the atom maps and degeneracies see [Ara–Maltsiniotis, *Join and slices for strict infinity-categories*, Appendix A.7–A.8](https://arxiv.org/pdf/1607.00668#page=160). The surviving positive-dimensional generators can only have types \((2,0),(0,2),(2,2)\). Write \(z\in T_4\) for the image of the single \((2,2)\) atom. Both its \(3\)-source and \(3\)-target are identities, since every \(3\)-atom has a degree-one factor. Parallelism then ensures that they are the **same** identity \(1_b\) on a \(2\)-cell \(b\). In particular the boundary of the strict map \(j:D_4\to T\) specified by \(z\) factors through \(D_2\to T\) specified by \(b\): on the boundary use the fold to \(D_3\) followed by the degeneracy to \(D_2\).

Let \(\lambda\) denote ordinary strict abelianization, in which a composite of positive-degree cells adds their symbols in its degree. It is strong monoidal for \(\otimes_{\rm str}\) by [Ara–Maltsiniotis, Prop. A.19](https://arxiv.org/pdf/1607.00668#page=167); see also [Guetta–Métayer, arXiv:2609.29967, Prop. 6.2.4](https://arxiv.org/pdf/2609.29967#page=28). Here \(\lambda C\) has \(\mathbb Z\) in degrees \(0,2\) and zero differential. It follows by naturality on \(D_2\to C\) twice that
\[
  \lambda T\cong\lambda C\otimes \lambda C,\qquad
 [z]=[a]\otimes[a]\quad\text{in degree 4}.
\tag{2}
\]
The class of \(z\) is \(+1\) in that rank-one group. Degree-four abelianization followed by the projection to \(\mathbb Z[4]\) gives a strict detector \(q:T\to B^4\mathbb Z\); explicitly a \(4\)-cell goes to its integral count of copies of \(z\), and lower cells go to the unique cells. All counts are nonnegative and additive under each composition, so \(q\) factors through the gaunt \(B^4\mathbb N\).

The same counts prove that \(T\) is gaunt. It has one object, only identity \(1\)- and \(3\)-cells, and no generators above degree \(4\). Any nonidentity \(2\)-cell has a positive count in at least one of the two degree-two components of \(\lambda T\). This is because the \((2,0)\) and \((0,2)\) atoms have counts \((1,0)\) and \((0,1)\); an expression using only identities is an identity. Any nonidentity \(4\)-cell has strictly positive count in degree four by (2). In neither dimension can a nonidentity have an inverse, because identities have count zero and compositions add counts.

## 3. The counted cell yields a nonzero spherical class of the realized strict product

The ordinary realization of \(N_{\rm St}\partial D_4\) has the homotopy type \(S^3\), and both \(N_{\rm St}D_4\) and \(N_{\rm St}D_2\) have contractible realization. For globes, the gaunt cellular nerve is representable on \(\Theta\). For the boundaries use the two \((n-1)\)-globes glued along \(\partial D_{n-1}\), beginning with \(\partial D_1=D_0\amalg D_0\). Such globular inclusions are cell-attachment pushouts of strong Steiner categories, which remain pushouts in Campion's model by Thm. 2.8 / Prop. 2.5 and under Rezk completion. Groupoidification preserves these pushouts and the result follows recursively as the homotopy suspension of \(S^0\). The comparison in §1 gives the Street realizations.

The factorization of \(\partial j\) through \(D_2\) therefore induces a sphere map
\[
 S^4\simeq
 |N_{\rm St}D_4|\ \mathop{\cup\nolimits^{h}}\limits_{|N_{\rm St}\partial D_4|}\
 |N_{\rm St}D_2|
 \longrightarrow |N_{\rm St}T|.
\tag{3}
\]
On composing with \(|N_{\rm St}q|\), the whole \(D_2\)-piece maps constantly, so the composite is the map on the homotopy cofiber of the boundary induced by \(qj\). Since a nerve of a strict monomorphism is a simplicial monomorphism, the simplicial quotient \(N_{\rm St}D_4/N_{\rm St}\partial D_4\) realizes to this cofiber.

For clarity, the relative class maps to a generator and not just a formal symbol of \(\lambda T\). The Street nerve of \(B^4\mathbb Z\) is the Dold–Kan simplicial abelian group of \(\mathbb Z[4]\), viewed as a simplicial set. In fact \(\mathcal O_p=\nu(C_*(\Delta^p))\) is the standard oriental, so its maps to \(B^4\mathbb Z=\nu(\mathbb Z[0]\oplus\mathbb Z[4])\) are positive augmented chain maps by Steiner adjunction. Degree zero is fixed by augmentation, and degree four has all of \(\mathbb Z\) as its positive monoid, leaving just chain maps \(C_*(\Delta^p)\to\mathbb Z[4]\). This is the Dold–Kan description. The universal \(4\)-cocycle assigns to a \(4\)-simplex the integer labelling its top cell. It is normalized and is a cocycle by the chain-map condition on \(5\)-simplices.

There is a Street \(4\)-simplex in the globe \(D_4\) sending the top cell of the oriental to the globe generator. Here is a direct positive-chain construction for all \(n\). Let \(e_i^\pm\) be the two degree-\(i\) basis cells of \(\lambda D_n\) for \(i<n\), and \(e_n\) its top basis cell. Their nonzero-degree differential is \(e_{i-1}^+-e_{i-1}^-\) on either basis cell. Inductively send the first vertex of \(\Delta^n\) to \(e_0^-\), other vertices to \(e_0^+\), and positive-dimensional faces omitting the first vertex to zero. For a face containing the first vertex and at least one further vertex, apply the previously constructed map for \(\Delta^{n-1}\to\lambda D_{n-1}\) to the tail face on the remaining vertices, then shift degree up by one, swap the signs on each lower pair \(e_i^\pm\mapsto e_{i+1}^{\mp}\) and send the old top basis cell to the new top cell. For positive-dimensional tail faces the swap makes the shift anticommute with differential; the minus sign is precisely the one in the differential of a first-vertex cone. For a single-vertex tail, each shifted basis element has boundary \(e_0^+-e_0^-\), as required. Start at \(n=0\) with the map on the unique point. The resulting map preserves augmentation and sends basis elements to basis elements or zero, so the Steiner adjunction and the oriental construction give the asserted simplex.

All faces of this \(4\)-simplex lie in \(\partial D_4\): any orientals in degree at most three can use only cells of dimension at most three. This simplex is therefore a normalized relative \(4\)-cycle in the quotient. The composite \(qj\) assigns label \(1\) to its top, by (2). The pullback of the universal cocycle has pairing \(1\) with the relative cycle, so the map \(S^4\to |N_{\rm St}B^4\mathbb Z|\simeq K(\mathbb Z,4)\) induced by (3) is non-null. In particular (3) gives a nonzero \(\pi_4\) class of \(|N_{\rm St}T|\), hence of \(U(T)\) by the gaunt nerve comparison.

## 4. Return to the two wordings of the original problem

Equation (1) precludes an equivalence \(C\otimes C\simeq T\). The comparison of gauntification is the calculation in the proof of Johnson-Freyd–Reutter Lemma 2.17(2): gauntification is compatible with the weak tensor by Campion Cor. 3.15, and the resulting tensor on gaunt categories agrees on cubes and hence, by density and separate cocontinuity, with the strict tensor. Thus if \(C\otimes C\) were gaunt, gauntification would be an equivalence on it and identify it with \(T\), contrary to (1)–(3). The strict product being gaunt here was checked by actual cell counts.

## Closest scope and reusable step

Campion's [December 2024 reply](https://mathoverflow.net/questions/483810/strict-versus-weak-gray-tensor-product) gives equivalence on strong Steiner inputs, and Johnson-Freyd–Reutter treat the monoidal closure of the pasting diagrams. \(B^2\mathbb N\) is a free polygraph but its generator has repeated degenerate boundary, and it is not strong Steiner: its degree-two basis element has zero differential and fails the unital-atom condition in the linearization. Loubaton [arXiv:2606.27574v2](https://arxiv.org/abs/2606.27574v2) gives the lax-grid model for the weak product, and Geiß [arXiv:2610.38949v1](https://arxiv.org/pdf/2610.38949v1), Thm. 4.13, uses agreement only on the needed Steiner/cubical inputs. Guetta's thesis §4.5.2 and the source Ara Example 4.10 already use \(B^2\mathbb N\) for the difference between *polygraphic and singular homology of one object*. They do not compute the strict square's spherical class or the strict-versus-weak comparison. The original authors' public records, cited successors, arXiv, the equivalent MathOverflow question, and searches of GitHub/Lean were checked for the same product and input class. No same-contract resolution was located within this search. The new dependency is the actual sphere of the strict square, which uses the degenerate globular boundary and tensor monoidal cell count together. A nonzero abelianization count alone, without the spherical return, would not distinguish the classifying spaces in this example.
