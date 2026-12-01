# All ordered powers of Coulembier–Harman–Snowden's fiber-product algebra are simple

[Research question card](../../../problems/open-systems/all-ordered-powers-of-coulembier-harman-snowden-s-fiber-product-algebra-are-simple-438f0aaf-86f.md)

## Original problem

Let k be any field, let C_i be the i-th Delannoy category, put A=C_1(R), B=C_2(R), A_1=A\boxtimes 1, and A_2=1\boxtimes A, and form the pre-Tannakian 2-fiber product F of C_1 and C_1\boxtimes C_1 over C_1\boxtimes C_1 using tensor functors Phi_3(A)=A_1\oplus 1\oplus A_2 and Phi_4(A_1)=E, Phi_4(A_2)=A_2, where E=A_1\oplus 1\oplus A_2\oplus A_1^(2)\oplus A_1\oplus A_2\oplus(A_1\otimes A_2), all displayed sums being lexicographic. Let C=Phi(B) in F be the resulting type-2 Delannic algebra, where Phi is induced by Phi_1(B)=A\oplus A^(2) and Phi_2(B)=A_1\oplus A_2^(2). For every integer n>=0, let C^(n) be the ordered étale algebra of strictly increasing n-tuples from C, with its lexicographic order (and C^(0)=1). Given that C and C^(2) are simple and C has categorical dimension 0, is C^(n) simple for every n>=0?

[Section 8.2](https://arxiv.org/abs/2510.10317)

## Result

A global idempotent of $C^{(n)}$ is a compatible pair of global idempotents $p$ of $X^{(n)}$ and $q$ of $Y^{(n)}$; in the common presentation they are the same idempotent of $S^{(n)}$. This follows directly from the definition of morphisms in the 2-fiber product and the componentwise multiplication. Restrict $q$ to $Q$; it is a scalar idempotent $b\in\{0,1\}$, so the common idempotent is $b$ throughout $E^{(n)}$. The restriction of $p$ to each $L_\tau$ is a scalar idempotent $b_\tau$. Comparing on the nonzero common factor $A_1^{(m(\tau))}$ forces $b_\tau=b$ for each $\tau$. Consequently $p=b$ on all of $X^{(n)}$, and by faithfulness of $\Phi_4$ the equality in $S^{(n)}$ forces $q=b$ on all of $Y^{(n)}$.

## Proof and verification

**Original problem.** Coulembier–Harman–Snowden, [Universal properties of Delannoy categories, §8.2, after Lemma 8.4](https://arxiv.org/html/2510.10317#S8.SS2), [version of record, DOI 10.1112/jlms.70733](https://doi.org/10.1112/jlms.70733). For the specific object \(C=\Phi(B)\) in the 2-fiber product of Theorem 8.2, the paper proves \(C\) simple and says it can prove \(C^{(2)}\) simple, leaving the strictly increasing powers \(C^{(n)}\) for arbitrary \(n\). We prove the affirmative answer for every field \(k\), including all \(n\ge0\).

Use the exact ordered algebra in Lemma 8.3. In particular, its displayed direct sum for \(E\) describes its underlying étale decomposition. The order on the initial segment \(E'\) inherited from lexicographic order on pairs need not give a lexicographic concatenation of individual displayed pieces. The comparison is the specific ordered identification in the original diagram. The proof below uses only that order, not a reordering of the summands.

## 1. The two presentations

Write \(\mathcal D=\mathfrak C_1\), \(A=\mathcal C_1(\mathbb R)\), \(B=\mathcal C_2(\mathbb R)\), and \(A_1=A\boxtimes1,\ A_2=1\boxtimes A\). Put \(D=A_1\sqcup1\sqcup A_2\) in that order. The common image of the two presentations of \(C\) in \(\mathcal D\boxtimes\mathcal D\) is
\[
S=D\sqcup D^{(2)}_{\mathrm{lex}}
  =E\sqcup A_2^{(2)}_{\mathrm{lex}},
\qquad
E=D\sqcup\big(D^{(2)}_{\mathrm{lex}}\setminus A_2^{(2)}_{\mathrm{lex}}\big).
\]
Here and in the argument about membership, \(\sqcup\) denotes disjoint union in the category opposite to étale algebras, so it gives a finite product on algebras. The tail on the right really is final in the order: if the first coordinate of an increasing pair is in \(A_2\), then both are in \(A_2\); all pairs whose first coordinate is in \(A_1\sqcup1\) precede it. The left source of \(C\) is \(X=A\sqcup A^{(2)}_{\mathrm{lex}}\), to which \(\Phi_3\) applies \(A\mapsto D\); the right source is \(Y=A_1\sqcup A_2^{(2)}_{\mathrm{lex}}\), to which \(\Phi_4\) applies \(A_1\mapsto E\), \(A_2\mapsto A_2\).

The relevant general facts can be read in §§3 and 7 of the original. In the category for the first Delannoy measure, an étale algebra of the form \(\mathcal C_1(T)\) for a finitary \(G\)-set, \(G=\operatorname{Aut}(\mathbb R,<)\), has unit-valued Hom space the \(G\)-invariant \(k\)-valued functions on \(T\). Their product is pointwise, so idempotents are characteristic functions of unions of \(G\)-orbits, over any field. In fact every individual orbit of a finite order-type decomposition is a copy of \(\mathbb R^{(m)}\), on which this space is \(k\). The same statements apply to the two factors and their products. Tensor functors of the paper preserve the finite extensive and finite-limit operations on these étale objects: in particular a subobject defined by a finite list of comparisons of coordinates is transported by the ordered comparisons of the images. This is the order universality used in the source to construct \(\Phi_i\); it can be seen explicitly by building a fixed equality/order pattern as the pullback of the diagonal and of the specified strict-order subobjects, or as the image of the assignment of a sorted list of distinct underlying coordinates.

## 2. A common factor meets every left order type

Fix \(n\ge1\). The left object \(X^{(n)}\) is the étale algebra of the finitary \(G\)-set of increasing tuples on the ordered set of singletons and increasing pairs from \(\mathbb R\), as in the two presentations above. Its orbits are classified by the number of singleton entries and the finite weak order of all underlying real coordinates. This is because any two real configurations with the same weak order can be mapped to each other by a single order-preserving bijection of \(\mathbb R\). Denote the associated simple factors by \(L_\tau\), where \(\tau\) is one such type. If \(m=m(\tau)\) is the number of distinct underlying coordinates, its parametrization is obtained by assigning the ranked coordinates from \(\mathbb R^{(m)}\) to the indicated singles and pairs.

On the right \(Y^{(n)}\) there is one specific direct factor \(Q=A_1^{(n)}\), the tuples using only the first summand \(A_1\). This factor is simple, since \(\mathbb R^{(n)}\) is transitive under \(G\). In \(S^{(n)}\), its image under \(\Phi_4\) is exactly the direct factor \(E^{(n)}\).

There is a nonzero common direct factor of \(\Phi_3(L_\tau)\) and \(E^{(n)}\) inside \(S^{(n)}\), for **every** \(\tau\). Namely, apply its ranked-coordinate parametrization with each of the \(m\) distinct coordinates chosen in the ordered subobject \(A_1\subset D\). The corresponding subobject is \(A_1^{(m)}\ne0\), because that object comes from the nonempty transitive \(G\)-set of \(m\) increasing real coordinates. The strict and equality comparisons inside \(A_1\) are the original comparisons of the type \(\tau\). Each singleton entry in the resulting tuple is in \(D\subset E\), and each pair consists of elements of \(A_1\), so is outside the final \(A_2^{(2)}\) summand and is in \(E\). This yields the claimed intersection. This step uses a single \(A_1\) carrier for every underlying coordinate, so all cross-coordinate equalities and comparisons are simultaneously realized.

## 3. The idempotent test in the 2-fiber product

A global idempotent of \(C^{(n)}\) is a compatible pair of global idempotents \(p\) of \(X^{(n)}\) and \(q\) of \(Y^{(n)}\); in the common presentation they are the same idempotent of \(S^{(n)}\). This follows directly from the definition of morphisms in the 2-fiber product and the componentwise multiplication. Restrict \(q\) to \(Q\); it is a scalar idempotent \(b\in\{0,1\}\), so the common idempotent is \(b\) throughout \(E^{(n)}\). The restriction of \(p\) to each \(L_\tau\) is a scalar idempotent \(b_\tau\). Comparing on the nonzero common factor \(A_1^{(m(\tau))}\) forces \(b_\tau=b\) for each \(\tau\). Consequently \(p=b\) on all of \(X^{(n)}\), and by faithfulness of \(\Phi_4\) the equality in \(S^{(n)}\) forces \(q=b\) on all of \(Y^{(n)}\).

Thus \(C^{(n)}\) has no nontrivial idempotent, and it is a nonzero simple étale algebra. Here we use the decomposition of an étale algebra into simple étale factors in a pre-Tannakian category, as in the original proof of Lemma 8.4. The pre-Tannakian conclusion for all \(k\) follows directly for this fiber product: the projections are faithful and exact, kernels and cokernels are taken componentwise by exactness of \(\Phi_i\), and finite length follows via either faithful exact projection. Rigidity, symmetry, and the scalar endomorphism algebra of the unit are inherited componentwise. No separable closure or characteristic assumption enters the idempotent argument. Finally \(C^{(0)}=1\) is simple.

## Nearest sources

The October 2026 journal version retains the exact arbitrary-\(n\) question for this \(C\). Coulembier and Snowden, [The second Delannoy category](https://arxiv.org/abs/2601.15574), constructs an algebra with simple ordered powers in another pre-Tannakian realization; the published §8.2 itself distinguishes that object \(D\) from the fiber-product \(C\). Snowden's [ICM survey](https://doi.org/10.1137/25M1806223) and the author's [paper index](https://public.websites.umich.edu/~asnowden/papers.html) point to these two results and separate the first Delannoy classification of the factor algebras from this fiber-product claim. Searches for the exact fiber-product example and a formalization did not locate a statement closing \(n\ge3\) for this specific \(C\). The new step is the single right factor meeting every left order type by choosing all underlying coordinates in \(A_1\).
