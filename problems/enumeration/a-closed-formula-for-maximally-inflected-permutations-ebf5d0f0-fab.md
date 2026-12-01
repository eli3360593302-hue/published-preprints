# A closed formula for maximally inflected permutations

**Independently checked answer**

## Original problem

Give a closed formula for |M_n| for general n, where a maximally inflected permutation has n−3 inflections, equivalently alternating strict signs of actual arithmetic second differences.

All n≥4, permutations of the actual integer values [n]. Arithmetic progressions give zero signs and must be excluded. Standardization of a local window can change a second difference sign; no replacement by consecutive pattern shape.

[§6 after the table n=4..11 and immediately before Remark 6.6 (PDF physical p32); Theorem 6.4(c)/(d) defines alternating strict second differences.](https://arxiv.org/html/2610.38237v1#S6)

## Result

For every $n\ge4$, formula (1) gives the exact number of the authors' maximally inflected permutations. It is a nonrecursive signed sum of explicit matrix powers, evaluable in $O(n^3 2^n)$ integer arithmetic operations and $O(n^2)$ integer storage. Formula (2) also counts every prescribed inflection set at every fixed ambient size $n\ge4$, including invalid sets with count zero.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
