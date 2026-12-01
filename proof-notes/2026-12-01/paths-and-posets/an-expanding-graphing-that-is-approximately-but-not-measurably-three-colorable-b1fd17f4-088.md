# An expanding graphing that is approximately but not measurably three-colorable

[Research question card](../../../problems/paths-and-posets/an-expanding-graphing-that-is-approximately-but-not-measurably-three-colorable-b1fd17f4-088.md)

## Original problem

Let $G$ be a bounded-degree expander, or strongly ergodic, graphing that can be properly colored by $C$ colors with arbitrarily small error. Can it be properly $C$-colored?

As in the source; catalogue text quoted (may lack preceding definitions).

[Question 37 (UnsolvedMath AMR-011-0037;](https://www.renyi.hu/~abert/questions.pdf)

## Result

A negative answer to Miklós Abért's public Question 37 for C=3. The constructed graphing is simple, bounded degree (at most 7), probability-measure-preserving, and has positive edge expansion for all measurable cuts. For every ε>0 it has a measurable three-coloring with error below ε, also in the convention of a proper coloring on an induced set of measure at least 1−ε. It has no measurable proper three-coloring even modulo null sets.

## Proof and verification

**Scope.** A negative answer to Miklós Abért's public Question 37 for C=3. The constructed graphing is simple, bounded degree (at most 7), probability-measure-preserving, and has positive edge expansion for all measurable cuts. For every ε>0 it has a measurable three-coloring with error below ε, also in the convention of a proper coloring on an induced set of measure at least 1−ε. It has no measurable proper three-coloring even modulo null sets.

## 1. The same probability space carries rotation and expanding edges

Let (X,μ) be the Lebesgue circle and T an irrational rotation. Both T and T² are ergodic, and every forward orbit hits every nonempty open interval (the integer multiples of any irrational angle are dense). Choose pmp Borel automorphisms S₁,S₂ on the same space by transporting the generators of the Bernoulli shift of the free group F₂ on {−1,1}^{F₂} with fair independent coordinates. For a concrete conull isomorphism, enumerate F₂ and use the sequence of binary digits of a point of [0,1), outside dyadic ambiguities and the null set of sequences with finitely many digits of either value. Coordinate permutations preserve the surviving domain. Extend conjugates on its null complement arbitrarily by the identity. If desired, remove all translates of the exceptional null sets under the countably many words in T,S₁,S₂ and their inverses, so that T and both S_i act on one conull Borel space and the S_i are aperiodic there. This modification does not affect any measured assertion.

For every measurable B⊆X with μ(B)=u there is the explicit cut bound
\[
 \sum_{i=1}^{2}\mu(B\mathbin{\triangle}S_i^{-1}B)
       \ \ge\ (4-2\sqrt3)\,u(1-u)
       \ \ge\ c\,\min(u,1-u),\qquad c=(4-2\sqrt3)/2>0.
\]
Here is a direct proof to specify the expansion used. The Walsh basis of L² of the Bernoulli shift consists of products of the spins in finite subsets of F₂, including the constant for the empty set. It spans by cylinder functions. On each orbit of nonempty finite subsets the action is regular, since a group element preserving a finite nonempty set by left translation has finite order, and the free group is torsion-free. The operator A on each orbit is the adjacency of the 4-regular tree. Root that tree and, for each oriented parent-child edge, bound twice the absolute cross term by |f(parent)|²/√3+√3|f(child)|². The coefficient of the root is 4/√3≤2√3 and that of each nonroot vertex is 3/√3+√3=2√3. It follows by density that ⟨Af,f⟩≤2√3‖f‖² on the mean-zero space. Taking f=1_B−u and expanding the sum of the two squared generator differences gives the cut bound.

## 2. A six-layer graphing

The vertex probability space is X×{V,A,B,C,P₁,P₂}, with uniform layer weights. Use the following undirected Borel edge types, for all x∈X.

1. V_x—V_{Tx} and V_x—A_x.
2. B_x—C_x, with each of B_x,C_x also joined to both A_x and A_{Tx}.
3. For each i∈{1,2}, P_{i,x} joined to V_x and V_{S_i x}.

These are finitely many measure-preserving bijections between layers or within layer V. After removing the invariant null exceptional set, no duplicates arise: the rotation has no orbit of length at most 2, and each S_i is fixed-point-free, so the two edges at P_{i,x} are distinct. Distinct i use distinct layers. The graphing is simple and pmp. The degree at V is seven (two rotation neighbors, one anchor and four path incidences), at A is five, at B,C is three, and at P_i is two.

For a measurable set U in the six-layer graphing, write U_J for its layer J section and let e(U) be the sum over the listed edge types of the μ-measure of x at which their two endpoint indicators differ. Then e(U)/6 equals the measure of the oriented incidence from U to its complement under the convention \(\int_U \deg_{U^c}(z)\,d\nu(z)\), because each crossing undirected edge has one endpoint in U and all maps preserve measure. Put v=μ(U_V). Along the two-edge paths through P_i, the set where 1_{U_V}(x) differs from 1_{U_V}(S_i x) is covered by the two edge cut sets. Summing in i uses disjoint edge types, so e(U)≥c min(v,1−v). For each layer J≠V, the two sections U_J and U_V can be compared along a fixed path within the x fiber: V—A for A, V—A—J for J=B,C, and V—P_i for P_i. Thus μ(U_J △ U_V)≤e(U) for every J. It follows that
\[
 \min(\nu(U),1-\nu(U))\le \min(v,1-v)+|\nu(U)-v|
        \le (1/c+5/6)e(U).
\]
Therefore the graphing expands with a strictly positive edge constant, and in particular is strongly ergodic. Bounded degree also converts the edge lower bound into a vertex-boundary lower bound. The calculation uses the actual graphing edges, on the same measured vertex space as the coloring.

## 3. Approximate three-colorings and the exact obstruction

Fix a short open interval I. Write h(x) for the least j≥0 with T^j x∈I, a finite Borel function. Color V_x by the parity of h(x) using colors 1 and 2. For x∉I, h(Tx)=h(x)−1, so possible monochromatic V_x—V_{Tx} edges are restricted to x∈I. Color all anchors 3 and set colors of B,C to 1,2 respectively. Each P_i can use the least color that differs from both its endpoints, as a measurable choice. Every edge except possibly the stated rotation edges is proper. The μ-measure of their source parameters is at most μ(I). Deleting the layer-V points over I also gives a proper coloring on an induced set of measure at least 1−μ(I)/6. Since μ(I) can be arbitrarily small, both conventional error requirements hold.

In an exact proper three-coloring, B_x and C_x must have distinct colors at almost every x. Their common neighbors A_x and A_{Tx} are therefore forced to have the same third color. The anchor color is T-invariant, hence constant almost everywhere by ergodicity of T. The variable layer V now has only the other two colors available. Its edge V_x—V_{Tx} forces them to alternate almost everywhere. Each color class of the variable layer is then T²-invariant modulo null sets. Ergodicity of T² implies a constant variable color almost everywhere, contradicting alternation. The argument applies equally to a measurable coloring defined only on a conull subset since all the finitely many edge maps preserve null sets.

## 4. Scope and precursors consulted

The individual irrational-rotation obstruction to *two*-coloring is classical, and is given for example by Higgins–Spaas–Tenenbaum [arXiv:2602.05185, Corollary 4.11 and Example 4.12](https://arxiv.org/html/2602.05185#S4). Their rotation graphing lacks spectral gap; their positive two-color theorem for regular ergodic graphings with spectral gap is a different case. The present obstruction lies on one layer of a genuinely expanding measure-preserving graphing with three colors. Its anchor constraints synchronize the unused color along the rotation, and its length-two paths carry expansion without constraining the endpoint colors. The regular Bernoulli graphing gap and standard measure-preserving graphing conventions also appear in [Bencs–Hrušková–Tóth, EJC 2024](https://doi.org/10.1016/j.ejc.2023.103784) and [Csóka–Lippner–Pikhurko, FMS 2016](https://doi.org/10.1017/fms.2016.22). Kun's measurable matching counterexamples [arXiv:2106.02013](https://arxiv.org/html/2106.02013) address matchings and do not provide the required expanded three-color instance. Checked author source, recent literature and preprint, exact/structural searches on the Abért question and GitHub/Lean through 2026-12-01. No full same-scope instance was located. Source findings and mathematical validity are distinct.
