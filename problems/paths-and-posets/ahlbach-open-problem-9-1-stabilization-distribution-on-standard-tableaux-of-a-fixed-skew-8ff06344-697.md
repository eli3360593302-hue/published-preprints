# Ahlbach Open Problem 9.1: stabilization distribution on standard tableaux of a fixed skew shape

**Independently checked answer**

## Original problem 1

Determine the distribution of the stabilization index among all standard Young tableaux of each fixed admissible skew shape, with its literal increasing row/column fillings and repeated shifted copies.

Use the original domain where stabilization is defined for all copy counts, standard skew tableaux with weakly decreasing row vector from top to bottom (Ahlbach Remark 3.4); no shape union or varying shape measure. Coefficients count uniform standard fillings. The original-diagonal all-size fibre is already independently covered by #27266.

[Ahlbach arXiv:1907.00105v2, final section Open Problem 9.1 pp.54–55; Definitions 1.1 and 3.2, Remark 3.4, Theorem 3.6. ADOW arXiv:2009.02644v2 Theorem 1.0.4 is an upper bound.](https://arxiv.org/pdf/1907.00105v2#page=54)

## Original problem 2

Determine the distribution of the stabilization index stab on permutations in S_n, for all n and values of the index.

Uniform permutations, literal original row-stabilization in the diagonal skew tableau with one cell per row, repeated by increasing copies. Use the true least number of copies where all final-copy labels stay in their rows.

[Ahlbach arXiv:1907.00105v2, Open Problem 9.3 (PDF p.55); Definitions 1.1, 3.2 and 8.1; Figure 3 PDF p.49; thesis counterpart p.180](https://arxiv.org/pdf/1907.00105v2#page=55)

## Result

### Stabilization distribution for every fixed admissible skew Young shape

[Ahlbach arXiv:1907.00105v2, Open Problem 9.1](https://arxiv.org/pdf/1907.00105v2#page=54), and thesis Open Problem 5.9.1. The shape is fixed, with the weakly decreasing row vector in Ahlbach Definition 3.2 and Remark 3.4. For every such shape the result gives the exact stabilization polynomial of its standard fillings and its refinement by rectification shape. The permutation case with all source rows consisting of separated single cells is a previously paid subfamily (#27266 v4623). Here the original shape's rows and columns are enforced throughout.

Evidence · Proof checked independently within the stated scope.

### Ahlbach's permutation stabilization distribution

Every $n\ge1$ and every index $r$. Sections 1–3 give a complete exact recurrence on ballot row words and finite integer networks for all distribution coefficients. It runs in time polynomial in $n$ per involution of $S_n$ and constructs no repeated skew-tableau rectification. Section 4 further classifies the next-to-maximal fibre for every $n\ge5$ and gives its closed count $2^n+n^2-4n$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
