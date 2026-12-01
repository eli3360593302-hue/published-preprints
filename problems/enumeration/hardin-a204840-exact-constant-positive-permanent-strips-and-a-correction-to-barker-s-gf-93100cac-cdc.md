# Hardin A204840: exact constant-positive-permanent strips and a correction to Barker's GF

**Independently checked answer**

## Original problem

Prove or disprove all four native recurrence signatures, earliest indices and exact source GF, and provide an all-dimensions coefficient counting method.

Labelled integer cells 0..2, dimensions n+1 by k+1 with n,k>=1. All adjacent 2×2 permanents equal the same positive integer, free to depend on board.

[Native empirical columns A204833 through A204836; Barker GF width2](https://oeis.org/A204840)

## Result

Hardin A204840: exact constant-positive-permanent strips and a correction to Barker's GF.

**Theorem.** Hardin's four signed recurrences hold at their first positive-lag indices. Minimal orders are $10,26,30,78$ and starts are $11,27,31,79$. The printed Barker width-two GF is false as written, first at $n=2$. Its numerator is exact, and the last denominator factor needs a linear term $-x$. The genuine denominator factors are

$$
(1-x)(1-2x^2)(1-x-3x^2)(1-x-4x^2)(1-x-5x^2+x^3).
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
