# A finite Ferrers-diagram interpretation of the normalized partition integral

[Read the full proof](../../proof-notes/2026-12-01/arithmetic/a-finite-ferrers-diagram-interpretation-of-the-normalized-partition-integral-755224db-5b5.md)

**Independently checked answer**

## Original problem

Find a combinatorial interpretation of the integral over [0,1] of the normalized partition polynomial for every nonempty integer partition lambda.

Finite nonempty partitions into positive integer parts with multiplicities; normalized by the number of part occurrences.

[https://cs.uwaterloo.ca/journals/JIS/VOL25/Dawsey/dawsey3.pdf#page=3](https://cs.uwaterloo.ca/journals/JIS/VOL25/Dawsey/dawsey3.pdf#page=3)

## Result

A finite Ferrers-diagram interpretation of the normalized partition integral.

For a partition $\lambda=(\lambda_1,\ldots,\lambda_\ell)$ of $n$, normalized polynomial (3) of the [original article](https://cs.uwaterloo.ca/journals/JIS/VOL25/Dawsey/dawsey3.pdf#page=3) is $\widehat f_\lambda(x)=\ell^{-1}\sum_{i=1}^{\ell}x^{\lambda_i}$. The authors ask for a combinatorial interpretation of its integral from $0$ to $1$. The empty partition has no normalized polynomial because its length is zero.

Take the $n$ distinguishable boxes of the Ferrers diagram and one extra marker. Uniformly order these $n+1$ objects. Scan the order up to the marker, and call a row untouched if none of its boxes has appeared. Then

$$
\int_0^1\widehat f_\lambda(x)\,dx
=\mathbb E\!\left[\frac{\#\{\text{untouched rows at the marker}\}}{\ell}\right].
$$

In integer counting terms, take all $\ell(n+1)!$ pairs consisting of a row index and a permutation of the boxes plus the marker. The integral is the proportion for which the indexed row is untouched.

Every nonempty ordinary integer partition, with each occurrence of a repeated part counted as one row. This answers Question 3 of Dawsey–Russell–Urban, JIS 25 (2022), Article 22.5.1, printed p.3, and also gives every joint probability in the same finite model.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
