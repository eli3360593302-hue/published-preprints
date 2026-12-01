# Hardin A227256: locally weak lexicographic projected images

**Independently checked answer**

## Original problem

Settle five native polynomials, Barker fraction/recurrence, and exact first valid n. General structure if reachable without extra delay.

Distinct n×k output masks from globally weakly lex-sorted binary witness, marking local 2×2 only when its own rows and columns are lex nondecreasing (ties allowed).

[Native polynomial columns 1..5 plus Barker A227252, original wide formulas A227253-A227255 (degree 47 file).](https://oeis.org/A227256)

## Result

**Theorem.** All five original polynomial columns hold with degrees $2,5,11,23,47$. Their earliest positive starts are $1,2,4,9,19$; the printed fifth onset $n>30$ is valid and can be improved to $n\ge19$. Barker's width-two fraction and recurrence from $n=8$ hold. At general fixed width, put $B=2^{k-1}$ and $d=3B-1$. The count is eventually a polynomial of degree $d$, with leading coefficient

$$
\frac{2^{\lfloor B/2\rfloor}}{d!}.
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
