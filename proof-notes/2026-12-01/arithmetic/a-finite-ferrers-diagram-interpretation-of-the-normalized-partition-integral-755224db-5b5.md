# A finite Ferrers-diagram interpretation of the normalized partition integral

[Research question card](../../../problems/arithmetic/a-finite-ferrers-diagram-interpretation-of-the-normalized-partition-integral-755224db-5b5.md)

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

## Proof and verification

**Scope.** Every nonempty ordinary integer partition, with each occurrence of a repeated part counted as one row. This answers Question 3 of Dawsey–Russell–Urban, JIS 25 (2022), Article 22.5.1, printed p.3, and also gives every joint probability in the same finite model.

## Original question and answer

For a partition \(\lambda=(\lambda_1,\ldots,\lambda_\ell)\) of \(n\), normalized polynomial (3) of the [original article](https://cs.uwaterloo.ca/journals/JIS/VOL25/Dawsey/dawsey3.pdf#page=3) is \(\widehat f_\lambda(x)=\ell^{-1}\sum_{i=1}^{\ell}x^{\lambda_i}\). The authors ask for a combinatorial interpretation of its integral from \(0\) to \(1\). The empty partition has no normalized polynomial because its length is zero.

Take the \(n\) distinguishable boxes of the Ferrers diagram and one extra marker. Uniformly order these \(n+1\) objects. Scan the order up to the marker, and call a row untouched if none of its boxes has appeared. Then
\[
\int_0^1\widehat f_\lambda(x)\,dx
=\mathbb E\!\left[\frac{\#\{\text{untouched rows at the marker}\}}{\ell}\right].
\]
In integer counting terms, take all \(\ell(n+1)!\) pairs consisting of a row index and a permutation of the boxes plus the marker. The integral is the proportion for which the indexed row is untouched.

## Counting proof

Let \(B_i\) be the set of boxes in row \(i\), and let \(\star\) be the marker. Relative order on \(B_i\cup\{\star\}\) is uniform. Indeed, any prescribed relative order on \(d\) specified objects extends to exactly \(\binom{n+1}{d}(n+1-d)!=(n+1)!/d!\) complete permutations. Row \(i\) is untouched precisely when \(\star\) is first in this restricted order. There are \(\lambda_i!\) such relative orders out of \((\lambda_i+1)!\), giving
\[
\mathbb P(i\text{ untouched})=\frac{1}{\lambda_i+1}.
\]
Summing these probabilities over all row indices and dividing by \(\ell\) gives the asserted value, since \(\int_0^1x^{\lambda_i}\,dx=1/(\lambda_i+1)\). Repeated part sizes give distinct rows and thus contribute their original multiplicities. For example, \(\lambda=(3,1,1)\) has \(900\) favorable pairs out of \(2160\), with the single row of length three contributing \(180\) and each short row \(360\).

The ordering also resolves dependence between rows. For any set \(J\) of row indices, all rows in \(J\) are untouched exactly when the marker comes first on \(\{\star\}\cup\bigcup_{i\in J}B_i\), so their joint probability is \((1+\sum_{i\in J}\lambda_i)^{-1}\). The same formula gives \(1\) for the empty set. In particular, with \(U\) the number of untouched rows, \(\mathbb E\binom{U}{h}=\sum_{|J|=h}(1+\sum_{i\in J}\lambda_i)^{-1}\) for \(0\le h\le\ell\), by counting the \(h\)-subsets of untouched rows.

## Scope and sources

This uses the marked-part step of #27005 v4126 on the original Ferrers diagram with equal sampling of individual rows. Averaging the interpretation over any fixed-length partition class gives precisely the original \(\operatorname{Avg}(n,\ell)\) of the adjacent Conjecture 4. Comparing different uniform partition classes still requires a separate argument.

The [original JIS record](https://cs.uwaterloo.ca/journals/JIS/VOL25/Dawsey/dawsey3.html) and [arXiv v2](https://arxiv.org/abs/2108.00943v2) locate the question. The [TrueTuring certificate](https://the-omega-institute.github.io/trureturing-mdbook/Library/Certificates/dawsey2022partitionpolynomial.html) from issue #9046 and PR #9066 treats the derivative-separation Question 9. Abdulwahid's [2024 successor, §3 and Definition 4](https://doi.org/10.3390/math12223621), develops partition differential equations with scaled polynomials, and its primitive functions are ordered pairs of polynomials. It does not identify the normalized definite integral with a finite combinatorial statistic. Bounded checks of the author record, cited sources, arXiv, title and ID searches, GitHub issues/PRs and Lean did not locate a prior answer to Q3. No novelty claim is made about the elementary count of relative permutations.
