# A non-Liouville cyclic cover with recurrent translates of a connected fundamental domain

[Research question card](../../../problems/paths-and-posets/a-non-liouville-cyclic-cover-with-recurrent-translates-of-a-connected-fundamental-domain-01aff9ba-115.md)

## Original problem

Suppose $\mathbb{Z}$ acts on a graph $G$ by isometries, the quotient $H=G/\mathbb{Z}$ is Liouville, and simple random walk on $G$ visits every translate of a fundamental domain infinitely often almost surely. Must $G$ be Liouville?

As in the source; catalogue text quoted (may lack preceding definitions).

[Open problem 13.3, PDF page 107 (UnsolvedMath AMR-099-0049;](https://www.wisdom.weizmann.ac.il/~itai/stflouraug24.pdf#page=107)

## Result

A negative answer to Benjamini–Kozma Question 3 and Benjamini Open Problem 13.3. The witness is a connected simple 8-regular graph with a free isometric Z-action by deck transformations, quotient exactly the ordinary nearest-neighbor Z⁴, and a connected induced vertex fundamental domain F. From every start, one and the same simple random walk visits every translate of F infinitely often almost surely. The cover nevertheless has a nonconstant bounded harmonic function. In the coordinates relative to F, every edge changes the translate index by at most one.

## Proof and verification

**Scope.** A negative answer to Benjamini–Kozma Question 3 and Benjamini Open Problem 13.3. The witness is a connected simple 8-regular graph with a free isometric Z-action by deck transformations, quotient exactly the ordinary nearest-neighbor Z⁴, and a connected induced vertex fundamental domain F. From every start, one and the same simple random walk visits every translate of F infinitely often almost surely. The cover nevertheless has a nonconstant bounded harmonic function. In the coordinates relative to F, every edge changes the translate index by at most one.

## 1. The graph and its actual fundamental domain

Write the simple lattice H=Z⁴ as Z×Z³, and write x=(a,b). Put A=Z×{0} in H. Define the vertex set of G to be H×Z, with h the last, or sheet, coordinate. For each nearest-neighbor edge x→y oriented in a positive coordinate direction, join (x,h) to (y,h+c(x,y)) for every h. Use \(c=1\) precisely for positive e₁-steps with both endpoints in A, and \(c=0\) otherwise. The edges are undirected, so the reversed orientation has the opposite shift. These definitions give a simple unweighted 8-regular graph, and projection to H is a bijection on the neighbors of every vertex. The height translations (x,h)↦(x,h+m) act freely, preserve the graph metric, and have quotient exactly H. The unmarked edges of H are connected: move transversely off A, take any required horizontal steps there, and move transversely to the target. An elementary square through one marked edge and otherwise off the line for its return lifts to a walk changing sheet by one and returning to its base point. The sheet-preserving paths together with this square and its reverse prove that G is connected.

Use
\[
 F=\{((a,b),a): a\in\mathbb Z,\ b\in\mathbb Z^3\}.
\]
It meets each height-translation orbit once. For fixed a its own vertices form an entire transverse copy of Z³, and the marked edges along A connect these copies at b=0. Thus F is connected as an induced subgraph. Its translate F+m consists of vertices with \(h-a=m\). For an e₁-step along A the difference h−a is unchanged, for an e₁-step off A it changes by one in absolute value, and for transverse steps it stays put.

## 2. Recurrence of all translates and last sheet

The projection of the lifted simple random walk is precisely ordinary simple random walk \((A_t,B_t)\) on Z⁴, for any starting vertex, by local bijectivity and degree eight. The transverse coordinate \(B_t\) is a lazy simple walk on Z³ and visits zero only finitely often almost surely. For example, its Fourier multiplier is
\[
 \phi(\theta)=\frac14+\frac14(\cos\theta_1+\cos\theta_2+\cos\theta_3).
\]
On the set \(\phi\ge0\), \(\phi\le 1-c\sum_j\theta_j^2\) for some c>0 on \([-\pi,\pi]^3\), by the elementary cosine bound. On the complement \(|\phi|\le1/2\). Fourier inversion bounds the probability to be at zero at time t from any starting transverse vertex by \(O(t^{-3/2})+2^{-t}\), so the number of visits is almost surely finite. All sheet changes occur along A. Therefore the actual sheet coordinate \(H_t\) is eventually constant, equal to a finite integer \(H_\infty\).

The coordinate \(A_t\) is a lazy symmetric nearest-neighbor walk on Z. Its jump chain (discarding holding times) is simple symmetric walk and is recurrent, with infinitely many visits to each integer, simultaneously almost surely. This and the preceding assertion hold on one event of probability one; no independence of the coordinate processes is needed. After the random last sheet-change time, for every m the walk hits F+m precisely at times when \(A_t=H_\infty-m\). This is an integer level on that sample path, hence occurs infinitely often.

## 3. Harmonic functions of the cover and quotient

Define \(u(x,h)=\mathbb P_{(x,h)}(H_\infty=0)\). The first-step Markov property gives the mean-value equation at every vertex, and 0≤u≤1. For fixed x let \(p_x(k)=\mathbb P_{(x,0)}(H_\infty=k)\). The deck symmetry gives \(u(x,h)=p_x(-h)\), and \(\sum_{h\in\mathbb Z}p_x(-h)=1\); this summable probability profile cannot be constant. Thus G is non-Liouville.

For completeness, H=Z⁴ is Liouville for simple walk. A bounded SRW harmonic function is harmonic also for the 1/2-lazy walk. Couple two such lazy walks from neighboring vertices differing by \(e_i\). Before meeting, give the incremental pairs \((e_i,0)\) and \((0,e_i)\) probability 1/16 each; all remaining increments are synchronized with the residual marginal law. This is legal because each marginal has mass 1/16 at \(e_i\) and mass 1/2 at 0. Their difference stays on the common coordinate line and is a lazy symmetric nearest-neighbor walk there until its first hit of zero. Its meeting time is therefore finite almost surely. Use a common increment thereafter. The difference of the expectations of any bounded harmonic function on the two walks tends to zero but equals its starting-value difference at every time. It is constant across all neighboring vertices, and H is connected.

## 4. Precursors and scope

The cover is an ordinary integer-voltage graph. Its substantive property here is the choice of a connected fundamental domain whose translates recur due to the one-dimensional projection, even though the last absolute sheet is a nontrivial boundary variable. The event giving the harmonic function is defined on the actual cover, and the recurrent visits are for the very same random walk. In particular this resolves a condition about translates of a fundamental domain, without assuming recurrence of the quotient walk at a fixed vertex. Checked the authors' original paper and Saint-Flour formulation, later graph and covering-space Liouville results, exact source key AMR-099-0049, and GitHub/Lean title and mechanism queries through 2026-12-01. No same-contract answer was located. The loop-voltage and Euclidean lattice ingredients are classical; the cover and its connected returning section jointly pay the original hypotheses.
