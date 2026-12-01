# Unique optimal coloring of $G(n,1/2)$ does not hold a.a.s.

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/unique-optimal-coloring-of-g-n-1-2-does-not-hold-a-a-s-a96f3bcb-9cf.md)

**Independently checked answer**

## Original problem

A graph G is uniquely colorable if it has only one optimal coloring up to permutation of the colors, i.e. only one partition of V(G) into χ(G) independent sets. Question (verbatim structure): is it false that G(n,1/2) is uniquely colorable asymptotically almost surely? Literal reading: is it not the case that P(G(n,1/2) is uniquely colorable)→1. Natural strong reading: does P(G(n,1/2) has at least two optimal partitions)→1 (a.a.s. not uniquely colorable)? A resolution should say which reading it settles (the strong reading implies the literal one).

Erdős–Rényi G(n,1/2); colorings counted as unlabeled partitions into χ(G) independent sets.

[Section "Graphs, Hypergraphs, Set Systems, Designs", bullet on uniquely colorable graphs (☺, Cooper's own problem)](https://people.math.sc.edu/cooper/combprob.html)

## Result

Unique optimal coloring of $G(n,1/2)$ does not hold a.a.s.

Set $u_n=\Pr[G(n,1/2)\text{ has exactly one partition into }\chi(G(n,1/2))\text{ nonempty independent sets}]$. Then

$$
\limsup_{N\to\infty}\frac1N\sum_{n=1}^{N}u_n
        \ \le\ \frac{1}{2-e^{-1}}.
$$

In particular

$$
\limsup_{n\to\infty}(1-u_n)\ \ge\ \frac{1-e^{-1}}{2-e^{-1}}>0 .
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
