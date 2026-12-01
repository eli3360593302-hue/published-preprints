# exact encoding rate for partial trace stacks

**Independently checked answer**

## Original problem

Tighten the encoding-rate bounds for the original non-fully-stacked qudit hypergraph and cyclic lifted product constructions. Supply a strictly sharper structural bound with sharp equality cases, or give an exact symbolic rank formula retaining the original partial trace stacks and avoiding the fully expanded lift. Keep the Theorem 28 / scalar b family in scope as well as the general construction.

All primes p, extensions GF(p^m), 1≤s<m, prescribed primal/dual bases, source product matrices and actual additive GF(p) Pauli stabilizer. Rate normalized by m times symbol length, so logical dimension is not assumed to be an integral qudit dimension. Arbitrary factors, including deficient ranks, repeated-root lengths and scalar b dividing x^ℓ−1.

[arXiv:2611.15952v1 §VIII p.40 sentence on tightening bounds on encoding rates; compare Eq.(28), Theorems 13,15,17 and Def.21 Eq.(60), plus fully stacked Thm.30](https://arxiv.org/html/2611.15952v1#S8)

## Result

Multiplication by $g$ gives an exact bijection $F[x]_{<h}\to\operatorname{ann}_R(b)$, including repeated factors. In fact $f\mid bt$ if and only if $g\mid t$ as ordinary polynomials after cancelling $b$, and there is no modulo-$f$ reduction in $g y$ for $\deg y<h$. The condition in (F) involving $A$ reduces to $A^T y=0\pmod b$ or $A y=0\pmod b$. If $b=1$ the annihilator is zero, and both terms vanish. In every other case it remains to encode the coefficient constraint $g y\in U[x]$ without handling a large polynomial $g$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
