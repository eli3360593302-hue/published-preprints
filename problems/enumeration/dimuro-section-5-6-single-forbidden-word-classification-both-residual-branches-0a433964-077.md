# DiMuro Section 5.6 single-forbidden-word classification, both residual branches

**Independently checked answer**

## Original problem 1

For the cyclic avoidance class S_n with sole forbidden factor k^m, determine exactly when some admissible starting word yields a greedy universal cycle for S_n, and identify the successful seeds.

k>=2, n>=m>=1; literal cyclic factors; source greedy takes any admissible initial n-letter seed.

[https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i1p35/pdf/#page=11 §5.6 p11 broad categorization; p3 Theorem 1 and definition of G(n,k) allow any seed.](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i1p35/pdf/#page=11)

## Original problem 2

Given a literal forbidden cyclic factor gamma using only k-1,k and containing k-1, give an exact classification of all ambient lengths n>=|gamma| for which actual preferred-smallest greedy from k^n visits all avoiding words, and decide the all-length property from gamma alone.

Alphabet [k], k>=2. Actual rotation and individual increasing substitutions can skip levels. Exclude all-k banned gamma only since its specified start would be illegal, state that edge case separately.

[https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i1p35/pdf/#page=11 §5.6 p11, broad categorization and post-Conjecture 10 high-alphabet examples.](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i1p35/pdf/#page=11)

## Result

### An all-length classification of forbidden cyclic factors for DiMuro's greedy cycle

Let $T_\gamma$ be the adjacency matrix counting edges with multiplicity. The exact count of blocked words other than the seed is

$$
B_\gamma(n)=\operatorname{tr}(T_\gamma^n)-1\qquad(n\ge m).
$$

The subtraction removes the one root-word $k^n$. This counts blocked words, which suffice to decide success by §1. Equivalently, greedy fails at $n$ if and only if the graph has a closed walk of length $n$ using at least one marked edge. One may use Boolean matrix powers with a flag for marked usage for the existence question. The counting series is rational:

$$
\sum_{n\ge m} B_\gamma(n)z^n
 = -z\,\frac{d}{dz}\log\det(I-zT_\gamma)
 -\frac{z}{1-z}
 -\sum_{n=1}^{m-1}\bigl(\operatorname{tr}(T_\gamma^n)-1\bigr)z^n .
$$

The last polynomial drops the lengths where the cyclic interpretation is outside the model.

Evidence · Proof checked independently within the stated scope.

### The all-maximum forbidden factor has an exact greedy-seed classification

For $m=2$, gaps are 1 or 2 and no two 1's are cyclically adjacent. At $n=2,3,4,5,7$ there is just one orbit, with lists $(2),(1,2),(2,2),(1,2,2),(1,2,2,2)$, respectively. At $n=6,8$ interval (2) contains at least two counts. For $n>8$ one has $r\ge5$ and $2n-(r+1)(m+1)\ge r-5\ge0$. This proves the complete classification and determines each maximal seed rotation class.

Evidence · Proof checked independently within the stated scope.

DiMuro Section 5.6 single-forbidden-word classification, both residual branches

[Browse topics](../README.md)
