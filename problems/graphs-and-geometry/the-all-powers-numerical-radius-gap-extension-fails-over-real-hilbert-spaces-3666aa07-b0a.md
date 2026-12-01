# The all-powers numerical-radius gap extension fails over real Hilbert spaces

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/the-all-powers-numerical-radius-gap-extension-fails-over-real-hilbert-spaces-3666aa07-b0a.md)

**Independently checked answer**

## Original problem

Let X be a real Hilbert space and let T:X→X be a continuous linear operator with D(T)=X. Define w(T)=sup{|⟨Tx,x⟩|: x∈X, ||x||=1}, ||T||=sup{||Tx||: x∈X, ||x||=1}, and c(T)=inf{|⟨Tx,x⟩|: x∈X, ||x||=1}. The paper proves the n=2 bound w(T)^2−w(T^2)≤||T||^2−c(T)^2. Is it true that, for every integer n≥1 and every such T, w(T)^n−w(T^n)≤||T||^n−c(T)^n?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Example 3.5 (Numerical radius and RKHS); quote: "We conjecture that (28) might hold for any n ≥ 1."](https://arxiv.org/abs/2403.13964)

## Result

The proposed bound fails for a rational $2\times2$ orthogonal real matrix at $n=3$. For each integer $n\ge3$ a real plane rotation furnishes another violation.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
