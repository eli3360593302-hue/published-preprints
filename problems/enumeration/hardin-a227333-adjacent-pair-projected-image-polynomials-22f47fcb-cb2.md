# Hardin A227333: adjacent-pair projected image polynomials

**Independently checked answer**

## Original problem

Prove all original printed polynomials at their exact starts and Barker width-two formulas. Seek proof for all k of eventual degree and sharp leading coefficient.

n>=1; hidden binary rows and columns lexicographically nondecreasing, project adjacent 2x2 squares with exactly two adjacent 1s and two adjacent 0s (two horizontal or vertical pairs). Count distinct images.

[Native empirical widths k1..4, companion polynomials A227329–A227331 and Barker width2.](https://oeis.org/A227333)

## Result

The image contains one constant-label run of length at least two for each of the $M$ hidden row ranks, in their order. Between unequal hold rows the one crossing label is absorbed by at most one adjacent run if it equals that row's hold label; if it equals neither, it stands alone. For the equal middle pair the crossing label differs from both, so it separates their runs. Thus the $M$ long runs are recoverable as the maximal constant runs with length at least two. For each recovered run subtract the adjacent known absorbed crossing edges, then add one, recovering its hidden multiplicity. This proves injectivity among these witnesses. With $n+1$ total hidden rows, there are $\binom{n-2M}{M-1}$ such witnesses for $n\ge3M-1$. Conversely every possible output has some sorted witness, and the number of sorted-row witnesses even ignoring column constraints is at most

$$
\sum_{s=1}^M \binom Ms\binom n{s-1}
=\binom n{M-1}+O_k(n^{M-2}).
$$

The sides have identical leading coefficient $1/(M-1)!$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
