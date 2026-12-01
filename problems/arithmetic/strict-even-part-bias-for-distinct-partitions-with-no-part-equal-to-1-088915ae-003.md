# Strict even-part bias for distinct partitions with no part equal to 1

**Independently checked answer**

## Original problem

For every integer n>=29, let d^{[1]}_{1,2;2}(n) be the number of partitions of n into distinct positive parts, all greater than 1, having strictly more odd parts than even parts, and let d^{[1]}_{2,1;2}(n) be the number of such partitions having strictly more even parts than odd parts. Corollary cor:pb proves that d^{[1]}_{1,2;2}(n)-d^{[1]}_{2,1;2}(n)<0 for all sufficiently large n; can one prove that the explicit bound holds for every n>=29, namely d^{[1]}_{1,2;2}(n)<d^{[1]}_{2,1;2}(n)?

The source proves the inequality for all sufficiently large n (circle method), without an explicit threshold.

[Section 7.1, Numerical data for N=2](https://arxiv.org/abs/2305.02928)

## Result

For every integer $n\ge29$, the number of distinct-part partitions of $n$ with each part at least 2 and strictly more even parts than odd parts is strictly greater than the number with strictly more odd parts. The coefficient at $n=28$ is $-1$ in the same orientation, so 29 is the sharp universal threshold.

Evidence · Sharp result checked independently within the stated scope.

[Browse topics](../README.md)
