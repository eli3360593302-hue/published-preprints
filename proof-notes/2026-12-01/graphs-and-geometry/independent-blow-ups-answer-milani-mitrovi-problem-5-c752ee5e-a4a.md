# Independent blow-ups answer Milanič–Mitrović Problem 5

[Research question card](../../../problems/graphs-and-geometry/independent-blow-ups-answer-milani-mitrovi-problem-5-c752ee5e-a4a.md)

## Original problem

For each integer \ell\geq 4, although one finite simple undirected connected edge-transitive graph not isomorphic to a star K_{1,n} (n\geq 0) is known to contain an induced \ell-edge path that is contained in no induced cycle, can one construct infinitely many pairwise non-isomorphic finite simple undirected connected edge-transitive graphs not isomorphic to any K_{1,n} (n\geq 0), each having an induced path with exactly \ell edges that is contained in no induced cycle of that graph?

[Section 7, Open problems](https://arxiv.org/abs/2510.05404)

## Result

For every fixed integer ℓ ≥ 4, infinitely many pairwise nonisomorphic finite, simple, connected, edge-transitive non-star graphs each contain an induced path of exactly ℓ edges that is contained in no induced cycle.

## Proof and verification

**Scope.** For every fixed integer ℓ ≥ 4, infinitely many pairwise nonisomorphic finite, simple, connected, edge-transitive non-star graphs each contain an induced path of exactly ℓ edges that is contained in no induced cycle.

## Original question and first test

[Milanič–Mitrović, Closing paths to cycles in symmetric graphs, arXiv:2510.05404v1, §7, Problem 5](https://arxiv.org/html/2510.05404v1#S7). The order of the quantifiers matters: fix ℓ first, then grow infinitely many hosts while keeping the very same length. The first test is whether an induced cycle through the chosen copy of the path can visit a fiber of the blow-up twice.

## Proof

Fix ℓ ≥ 4. Choose a connected finite edge-transitive graph G with an induced ℓ-edge path P = (p₀,…,pℓ) that closes to no induced cycle. For ℓ = 4 use [Example 6.1](https://arxiv.org/html/2510.05404v1#S6), the 13-vertex graph in Figure 4, already obtained by Beisegel–Chudnovsky–Gurvich–Milanič–Servatius, [Discrete Applied Mathematics, Example 1.1](https://www.sciencedirect.com/science/article/pii/S0166218X21004832). For fixed odd ℓ ≥ 5 use the line graph of Qₙ with n = (ℓ+1)/2, and for fixed even ℓ ≥ 6 use n = ℓ/2, with the paths given in Example 6.2. These choices also follow from the existence assertion of Theorem 1.7.

For each t ≥ 1 let Gₜ have vertices (v,i), v ∈ V(G) and 1 ≤ i ≤ t, with (v,i) adjacent to (w,j) exactly when vw is an edge of G. The fibers are independent and each pair of adjacent bottom vertices gives a complete bipartite graph of edges between their fibers. Thus Gₜ is finite and simple. Vertices in distinct fibers are joined via any base path between their projections. Two distinct vertices in the same fiber have a common neighbor because G is connected and contains P. Hence Gₜ is connected. Every automorphism of G acts on the first coordinate and arbitrary permutations within individual fibers are automorphisms. To map one unordered edge to another, first use edge transitivity of G on the projections, then choose independent permutations in the two target fibers. This proves edge transitivity of Gₜ.

The path Pₜ = ((p₀,1),…,(pℓ,1)) is induced with exactly ℓ edges. It has at least five vertices, so Gₜ is not a star. Suppose there is an induced cycle C in Gₜ containing Pₜ. It has at least ℓ+2 ≥ 6 vertices because the endpoints of Pₜ are nonadjacent. Any two distinct vertices in a fiber are nonadjacent and have identical open neighborhoods in Gₜ. If both belonged to C, the two neighbors of either on C would be the same two neighbors of the other on C. These four vertices would form a connected component of the graph induced by V(C), since all four already have degree two inside it. This would force C to have four vertices. Therefore the projection (v,i) ↦ v is injective on V(C). By the definition of Gₜ, every adjacency and nonadjacency on distinct fibers agrees with its projection. The projection gives an induced cycle in G containing P, a contradiction.

For fixed ℓ, the orders t|V(G)| are all different. Thus the displayed family solves Problem 5 with the required order of quantifiers.

## Dependence and precedents

The original paper supplies the full range of base graphs but gives one host per fixed ℓ in the induced edge-transitive case. Its Example 4.2 gives infinitely many witnesses for the non-induced problem; Example 5.4 applies a line-graph construction there to get vertex-transitive witnesses. Problem 5 itself mentions an alternative construction through 2-arc-transitive graphs. The lift above preserves the specified path, edge transitivity and failure of closure directly. The same local calculation shows why projections of induced 4-cycles cannot be assumed injective.

The [first author's publication list](https://osebje.famnit.upr.si/~martin.milanic/publications.html) lists the source under preprints. The 2026-11-30 catalogue citation scan identifies arXiv:2602.16333, about long cycles in vertex-transitive digraphs, which does not give this induced fixed-length family. Searches for the source ID, problem number and combinations of induced cycle closure, edge transitivity, blow-up, lexicographic product and twins included journal pages, arXiv, MathDB, clawrXiv, Hexagon, GitHub and Lean indexes on 2026-12-01. The exact-title/ID restrictions for these repositories returned no proof. The most relevant blow-up results located concern unmarked induced cycles or different graph invariants, for example the lexicographic construction in [A large hole in pseudo-random graphs, §5](https://www.cambridge.org/core/journals/combinatorics-probability-and-computing/article/large-hole-in-pseudorandom-graphs/277F4C6FB62152B418986E7D1DBEF7D1). This search is evidence of the checked range. Independent novelty and mathematical review are pending.
