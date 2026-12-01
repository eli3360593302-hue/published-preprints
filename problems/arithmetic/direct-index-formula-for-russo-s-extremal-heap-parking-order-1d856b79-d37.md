# Direct index formula for Russo's extremal Heap parking order

**Independently checked answer**

## Original problem

Give a closed formula for the top-level parking order in the source's extremal even-size schedule. For every admissible even n and every park index j, return the exact e_j from Z_n=(n e_1 ... e_(n−1)), with the stated n=2 branch.

Even n≥2. Use Definition 22's cyclic lower levels, the specified residue-dependent penultimate parking order, actual lower net U extended to fix n, and Z_n=U^(−n)T_n with composition right-to-left. T_n is the inverse of the source's optimal final array, not a freely chosen alternative.

[https://arxiv.org/html/2611.22780v1#S10, item 2 first clause; Definition 22 and Theorem 23](https://arxiv.org/html/2611.22780v1#S10)

## Result

The included exact replay constructs $A$, the penultimate parking cycle, $U=A^{n-1}B$, reversal or its stated modification, and the literal quotient by independent permutation-array multiplication and powers. It compares every coordinate of each literal orbit to the direct index formula for all even sizes through 1000 and 36 deterministic larger cases. The script additionally computes every physical partner from the current full state independently of the direct formula through $n=30$. The argument in §§1–2 is uniform for all sizes and all valid slot indices.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
