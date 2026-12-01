# bipartite branch of WOWII 199

**Partial progress**

## Original problem

WOWII [Conjecture 199](http://cms.dt.uh.edu/faculty/delavinae/research/wowII/)

For a simple connected graph `G`, if `tree(G) - 2 ≤ κ(G)`, then `G` has a Hamiltonian path.
The nontrivial vertex type encodes the source assumption $n > 1$.
Here `tree(G)` is the number of vertices in a largest induced tree and
`κ(G) = vertexConnectivity G` is the vertex connectivity of `G`.

As formalized in the Lean statement of google-deepmind/formal-conjectures (via Left to Solve snapshot e7d21487).

[FormalConjectures/WrittenOnTheWallII/GraphConjecture199.lean:51 (Left to Solve WrittenOnTheWallII.GraphConjecture199.conjecture199; label open; ref http://cms.uhd.edu/faculty/delavinae/research/wowII/all.html#conj199)](http://cms.uhd.edu/faculty/delavinae/research/wowII/all.html#conj199)

## Result

Original publisher: DeLaViña–Pepper–Waller, MATCH 58 (2007) 481–510, §Open Problems Conjecture 3 p.509 (p.29 of https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf). Original WOWII updated PDF p.118 retains the unrestricted simple connected $n>1$ statement and defines $t(G)$ as the largest induced *connected* tree and $\kappa(G)$ as vertex connectivity. The original conjecture is $t(G)-2\le\kappa(G)\Rightarrow G$ has a Hamiltonian path. Original source applies to all connected finite graphs, with no connectivity or bipartition qualifier. Current upstream Lean GraphConjecture199 still open. Wilms 2026-11-28 Palomar 000060 treats only $\kappa\le1$. GitHub #8744 2026-11-30 reports no counterexamples up to 11 vertices. Openmikasa WOWII 200 counterexample is a distinct conjecture; its order-14 bipartite witness has $t=7,\kappa=4$ and fails the premise here. Main proof tool available in the literature is the Chvátal–Erdős corollary $\alpha\le\kappa+1$, applying to only a restricted case in this problem.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
