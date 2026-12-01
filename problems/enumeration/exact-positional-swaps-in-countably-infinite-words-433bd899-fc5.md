# Exact positional swaps in countably infinite words

**Independently checked answer**

## Original problem

For every finite alphabet and compatible finite pattern pair p,q, extend simultaneous exact positional swapping to all one-sided infinite words and all bi-infinite words.

Ambient coordinate set N or Z, arbitrary infinite input (including no occurrence, finitely many, unbounded one way or both, and arbitrary ultimately-periodic behavior). Finite nonempty equal-length patterns; empty/equal cases vacuous by original convention.

[§8 Countable infinite words bullet after Circular words, with patterns finite and compatible as in §2.1; same-position swap in §2.3.](https://arxiv.org/html/2610.31967v2#S8)

## Result

**Theorem.** For all compatible finite patterns $p,q$ over an arbitrary finite alphabet $\Sigma$, there is a Borel involution $F$ of $\Sigma^{\mathbb N}$ and one of $\Sigma^{\mathbb Z}$ with

$$
\operatorname{Occ}_p(F(w))=\operatorname{Occ}_q(w),\qquad
\operatorname{Occ}_q(F(w))=\operatorname{Occ}_p(w).
$$

In the two-sided case $F$ commutes with every translation of the integers. All occurrence starts are simultaneous and exact. The construction uses finite-gap paths and a finite-state classification of terminal rays. Borel here is with respect to the product of the discrete alphabet topologies; we make no continuity claim.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
