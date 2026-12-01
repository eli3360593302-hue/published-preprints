# Regularity descends in Dahlhausen's Milnor square

[Research question card](../../../problems/open-systems/regularity-descends-in-dahlhausen-s-milnor-square-855b4329-d98.md)

## Original problem

Consider arbitrary Milnor squares of rings with maps f: A → B, p: A → A′, q: B → B′, and f′: A′ → B′ satisfying qf = f′p, where p and q are surjective and A ≅ B ×_{B′} A′. No noetherian or coherence hypothesis is imposed. Call a ring R regular if every pseudo-coherent R-module has finite projective dimension, where pseudo-coherent means admitting an exact resolution ⋯ → P₂ → P₁ → P₀ → M → 0 with each Pᵢ finitely generated projective for every integer i ≥ 0. Regularity of A′, B, and B′ alone does not imply regularity of A, as illustrated by the normalization square of the node k[X,Y]/(Y²−X³−X²) over a field k of characteristic different from 2. If A′, B, and B′ are regular and f: A → B has finite Tor-dimension, must A be regular for every such Milnor square?

[Section 3](https://arxiv.org/abs/2403.02413)

## Result

Use homological degrees for right modules (the commutative case is the source setting). Call a connective complex pseudo-coherent if it admits a connective resolution by finitely generated projectives, as do all complexes obtained below by derived base change. If such a complex P over a regular ring has homology zero above some N≥0, the module
$C_N=P_N/\operatorname{im}(P_{N+1}\to P_N)$
is pseudo-coherent: its resolution is exactly the original projective tail
$\cdots\to P_{N+1}\to P_N\to C_N\to0$.
Exactness at the higher terms follows from the chosen bound on homology; exactness at $P_N$ is the definition of $C_N$. Thus $C_N$ has finite projective dimension. It has a finite resolution by finitely generated projectives: use the existing finitely generated tail up to that dimension, after which the last syzygy is projective by dimension shifting and finitely generated as a quotient of the next finitely generated term. The complex $P$ is quasi-isomorphic to the finite good truncation with top $C_N$ in degree N. A bounded complex with perfect terms is perfect, by its finite filtration by shifted terms. This proves the required bounded-homology pseudocoherent criterion over a possibly noncoherent regular ring.

## Proof and verification

## Original question

[Dahlhausen, C. R. Math. 363 (2025), p. 994, Question 14 and Lemma 15](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.786.pdf#page=7), also [arXiv:2403.02413, §3 Question 3.9](https://arxiv.org/html/2403.02413#S3), asks if the Milnor pullback A of B and A′ over B′ is regular when A→B has finite Tor-dimension and A′, B and B′ are regular. The answer is yes. In fact the hypotheses on A′ and B suffice together with the same finite Tor-dimension assumption. No coherence assumption is needed.

## Proof

Use homological degrees for right modules (the commutative case is the source setting). Call a connective complex pseudo-coherent if it admits a connective resolution by finitely generated projectives, as do all complexes obtained below by derived base change. If such a complex P over a regular ring has homology zero above some N≥0, the module
\(C_N=P_N/\operatorname{im}(P_{N+1}\to P_N)\)
is pseudo-coherent: its resolution is exactly the original projective tail
\(\cdots\to P_{N+1}\to P_N\to C_N\to0\).
Exactness at the higher terms follows from the chosen bound on homology; exactness at \(P_N\) is the definition of \(C_N\). Thus \(C_N\) has finite projective dimension. It has a finite resolution by finitely generated projectives: use the existing finitely generated tail up to that dimension, after which the last syzygy is projective by dimension shifting and finitely generated as a quotient of the next finitely generated term. The complex \(P\) is quasi-isomorphic to the finite good truncation with top \(C_N\) in degree N. A bounded complex with perfect terms is perfect, by its finite filtration by shifted terms. This proves the required bounded-homology pseudocoherent criterion over a possibly noncoherent regular ring.

Now let \(M\) be any pseudo-coherent A-module. The complex \(M_B=M\otimes_A^{\mathbf L}B\) is pseudo-coherent by extending its finitely generated projective resolution and bounded in homology by finite Tor-dimension. Therefore \(M_B\) is perfect. Derived associativity **over the upper right ring** gives
\[
M\otimes_A^{\mathbf L}B'\simeq M_B\otimes_B^{\mathbf L}B'.
\]
As extension of scalars takes finite projectives to finite projectives and preserves perfect complexes, this term is perfect over B′, hence bounded in homology without a regularity assumption on B′.

The Milnor square gives the short exact sequence of A-modules
\[
0\longrightarrow A \longrightarrow B\oplus A'\xrightarrow{q-f'}B'\longrightarrow0.
\]
Its surjectivity is by \(q\). Derived tensor with \(M\) gives a triangle with first term \(M\), third term \(M\otimes_A^{\mathbf L}B'\), and middle term \(M_B\oplus M_{A'}\). The first and third terms have bounded homology, hence so does \(M_{A'}\). It is pseudo-coherent by the same base-change construction. The criterion proved above and regularity of A′ make \(M_{A'}\) perfect. Finally apply the two-corner perfectness criterion [Dahlhausen, Lemma 15](https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.786.pdf#page=8); the ordinary surjective Milnor square is a homotopy pullback of the associated Eilenberg–Mac Lane rings by the displayed short exact sequence. The lemma implies that \(M\) is perfect over A. As \(M\) is concentrated in degree zero, this gives finite projective dimension. Thus A is regular.
