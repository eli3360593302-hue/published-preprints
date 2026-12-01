# Explicit inverse layers of doubling and deleting decimal zeros

**Independently checked answer**

## Original problem

For the map T(n) obtained by doubling positive n and deleting all decimal zeros, Paseman asks what happens when we invert the process or divide by 2. Determine the inverse for arbitrary positive targets, and give an exact relation between inverse iteration and the classes of starting values culminating at a specified cycle.

Ordinary base-10 expansions with no leading zeros; T performs true doubling with carries followed by deletion of every zero digit. A reverse step can be multivalued. Treat the related question of maximum period 432 and unrestricted eventual periodicity as separate.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=4](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=4)

## Result

Let $Z_0(y)=\{y\}$ for zero-free $y$. For $j\ge1$ build $Z_j(y)$ by taking the union of the zero-free parents in §2 over $a\in Z_{j-1}(y)$. This finite set is exactly the set of zero-free $x$ with $T^j(x)=y$. In particular $\ell(x)\le2^j\ell(y)$ for all $x\in Z_j(y)$. Every positive $x$, even one with zeros, has $T(x)$ zero-free. Thus for any $j\ge1$,

$$
f_{y,j}(d)=\#\{x:\ell(x)=d,\ T^j(x)=y\}
=\sum_{a\in Z_{j-1}(y)}
\binom{d+\delta(a)-1-\epsilon(a)}{\ell(a)-1}. \tag{2}
$$

There is no double counting because $T(x)$ is a unique immediate image. To enumerate the actual predecessors rather than count them, use the insertions of §1 for each member of $Z_{j-1}(y)$. A target containing any zero has no positive-depth predecessors.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
