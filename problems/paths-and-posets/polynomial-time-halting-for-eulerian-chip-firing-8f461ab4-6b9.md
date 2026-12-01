# Polynomial-time halting for Eulerian chip-firing

**Independently checked answer**

## Original problem

Is the chip-firing halting problem in P for Eulerian digraphs with multiple edges?

As in the source; definitions in the surrounding section of the source.

[Open-problem page: Complexity of the halting problem for Eulerian multigraphs (UnsolvedMath AMR-029-0017;](https://oldlemon.cs.elte.hu/egres/open/List_of_open_problems)

## Result

Polynomial-time halting for Eulerian chip-firing.

Hujter–Kiss–Tóthmérész, [arXiv:1507.03209v4, Problem 22](https://arxiv.org/html/1507.03209v4#S5), full original scope. A deterministic bit-polynomial algorithm decides halting from the binary adjacency matrix of any weakly connected, loopless Eulerian multidigraph and any nonnegative binary chip distribution. Sections 2.1–2.2 specify the input conventions and the legal move: a vertex may fire if it has at least its out-degree in chips. A maximal legal game halts when no vertex can fire.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
