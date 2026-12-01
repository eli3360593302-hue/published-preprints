# Polynomial position coding of a shorthand permutation tworus

**Independently checked answer**

## Original problem

Give succinct position encoding and decoding for an explicit 2 by n!/2 shorthand universal tworus for odd n=2m+1.

All odd n>=3; each ordered window is an (n−1)-permutation; use a specified matching-cycle origin and fixed orientation convention.

[Gerlach–Hartung–Herkenrath–Sawada–Williams, arXiv:2609.27583v1 §9, printed p.17 position encoding/decoding; §6–7 original orientations and Theorem 17.](https://arxiv.org/pdf/2609.27583v1#page=17)

## Result

**Theorem.** For every odd $n=2m+1\ge3$, in that specific $2\times n!/2$ tworus, a literal shorthand permutation determines its starting row and column, and the starting row and column determine the permutation, using at most $O(n^3)$ arithmetic operations and polynomial bit complexity and storage. In particular the algorithms use no prior scan or factorial-size index. For $n=1$ the source uses an empty torus.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
