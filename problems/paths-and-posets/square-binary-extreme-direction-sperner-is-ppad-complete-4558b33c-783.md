# Square binary extreme-direction Sperner is PPAD-complete

[Read the full proof](../../proof-notes/2026-12-01/paths-and-posets/square-binary-extreme-direction-sperner-is-ppad-complete-4558b33c-783.md)

**Independently checked answer**

## Original problem

Let A be an $n \times n$ 0-1 matrix, and suppose that the facets of the polyhedron $P=\{x: A x \leq {\mathbf 1},\ x \leq {\mathbf 1}\}$ are coloured by $n$ colours such that a facet with extreme direction $-e_i$ does not get colour $i$, and every colour appears twice. Can we find in polynomial time a vertex that is incident to facets of every colour (a panchromatic vertex)?

As in the source; definitions in the surrounding section of the source.

[Open-problem page: Extreme direction Sperner for square 0-1 matrix (UnsolvedMath AMR-029-0035;](https://oldlemon.cs.elte.hu/egres/open/List_of_open_problems)

## Result

Square binary extreme-direction Sperner is PPAD-complete.

the EGRES square 0–1 problem with exactly two genuine facets per colour is PPAD-complete. Hardness already holds with at most three ones per row of the square binary matrix. The at-most-two case is in FP by Király–Pap, Proposition 3.3. Thus a polynomial-time algorithm for the original general problem would imply that all PPAD search problems have polynomial-time algorithms.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
