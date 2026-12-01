# Polynomial-time halting for Eulerian chip-firing

**Independently checked answer**

## Original problem

Is there a polynomial algorithm for computing a v_0-reduced divisor equivalent to a given divisor of an undirected multigraph?

Finite connected undirected multigraph in the ordinary graph-divisor convention, v_0 an arbitrary specified vertex, D any signed integer divisor. Vertices, multiplicities and signed coefficients encoded in binary. Graph loop contributions, if the convention allows loops, cancel from the Laplacian and burning cut multiplicities.

[EGRES Open, Complexity of computing a v-reduced divisor in multigraphs, wiki revision last modified 2016-11-07, capture 2024-12-12 10:47:02; UnsolvedMath AMR-029-0014](https://oldlemon.cs.elte.hu/egres/open/List_of_open_problems)

## Result

Polynomial-time halting for Eulerian chip-firing.

Hujter–Kiss–Tóthmérész, [arXiv:1507.03209v4, Problem 22](https://arxiv.org/html/1507.03209v4#S5), full original scope. A deterministic bit-polynomial algorithm decides halting from the binary adjacency matrix of any weakly connected, loopless Eulerian multidigraph and any nonnegative binary chip distribution. Sections 2.1–2.2 specify the input conventions and the legal move: a vertex may fire if it has at least its out-degree in chips. A maximal legal game halts when no vertex can fire.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
