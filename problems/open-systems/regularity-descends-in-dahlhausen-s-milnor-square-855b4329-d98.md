# Regularity descends in Dahlhausen's Milnor square

[Read the full proof](../../proof-notes/2026-12-01/open-systems/regularity-descends-in-dahlhausen-s-milnor-square-855b4329-d98.md)

**Independently checked answer**

## Original problem

Consider arbitrary Milnor squares of rings with maps f: A → B, p: A → A′, q: B → B′, and f′: A′ → B′ satisfying qf = f′p, where p and q are surjective and A ≅ B ×_{B′} A′. No noetherian or coherence hypothesis is imposed. Call a ring R regular if every pseudo-coherent R-module has finite projective dimension, where pseudo-coherent means admitting an exact resolution ⋯ → P₂ → P₁ → P₀ → M → 0 with each Pᵢ finitely generated projective for every integer i ≥ 0. Regularity of A′, B, and B′ alone does not imply regularity of A, as illustrated by the normalization square of the node k[X,Y]/(Y²−X³−X²) over a field k of characteristic different from 2. If A′, B, and B′ are regular and f: A → B has finite Tor-dimension, must A be regular for every such Milnor square?

[Section 3](https://arxiv.org/abs/2403.02413)

## Result

Use homological degrees for right modules (the commutative case is the source setting). Call a connective complex pseudo-coherent if it admits a connective resolution by finitely generated projectives, as do all complexes obtained below by derived base change. If such a complex P over a regular ring has homology zero above some N≥0, the module
$C_N=P_N/\operatorname{im}(P_{N+1}\to P_N)$
is pseudo-coherent: its resolution is exactly the original projective tail
$\cdots\to P_{N+1}\to P_N\to C_N\to0$.
Exactness at the higher terms follows from the chosen bound on homology; exactness at $P_N$ is the definition of $C_N$. Thus $C_N$ has finite projective dimension. It has a finite resolution by finitely generated projectives: use the existing finitely generated tail up to that dimension, after which the last syzygy is projective by dimension shifting and finitely generated as a quotient of the next finitely generated term. The complex $P$ is quasi-isomorphic to the finite good truncation with top $C_N$ in degree N. A bounded complex with perfect terms is perfect, by its finite filtration by shifted terms. This proves the required bounded-homology pseudocoherent criterion over a possibly noncoherent regular ring.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
