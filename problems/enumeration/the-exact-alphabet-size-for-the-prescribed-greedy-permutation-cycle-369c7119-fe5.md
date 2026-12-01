# The exact alphabet size for the prescribed greedy permutation cycle

**Independently checked answer**

## Original problem

Determine the exact minimum alphabet for the specific preferred-smallest greedy universal word Π-prime_n and its prescribed circular pattern order Π_n.

All n≥2. The order of the length-n factors is prescribed by source §2.1. Reuse of labels permitted when no required window order changes.

[§4.1 first part, author published supplement physical pp10–11, minimum exact alphabet and Figure 1](https://www.irif.fr/~steiner/universal_cycles.pdf#page=11)

## Result

**Answer.** The two minimum alphabet sizes are equal for every $n\ge2$. Equation (2) below is an exact recurrence with auxiliary space $O(n^2)$ beyond the greedy state visit table. It computes the answer in $O(n^2 n!)$ arithmetic operations, without building the universal word or its full partial order. It gives

$$
h_2,h_3,h_4,h_5,h_6,h_7,h_8
  =2,\ 6,\ 14,\ 49,\ 314,\ 1721,\ 16020 .
$$

In particular $13$ is too small for the actual greedy order at $n=4$. The different circular order printed in the source does have height 13. Section 3 locates their first differing window and gives a forced 14-letter chain in the actual greedy order.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
