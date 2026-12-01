# A root-scale counterexample to frequent universality of weighted derivatives

[Research question card](../../../problems/open-systems/a-root-scale-counterexample-to-frequent-universality-of-weighted-derivatives-d1fa5a99-c6a.md)

## Original problem

If n|c_n|^{1/n}→∞ for complex scalars c_n, must the sequence (c_nDⁿ) be frequently hypercyclic on H(C)?

D=d/dz, entire functions with the compact-open Fréchet topology. One entire f must visit every nonempty open set under (c_nDⁿ) at a set of n of positive lower asymptotic density.

[Luis Bernal-González, M. C. Calderón-Moreno and J. A. Prado-Bassas, Results in Mathematics final §4 question 2 and arXiv:2602.19343v1 §4(2), Theorems3.1/3.2](https://arxiv.org/abs/2602.19343)

## Result

No. Even $|c_n|^{1/n}\to1$ can hold while the return times to one fixed nonempty open set have upper natural density zero for every entire function. The same construction addresses the adjacent §4(1) when $\Phi(z)=z$ and the powers in the version of record are used. We record the two compatible clauses as one result.

## Proof and verification

**Original task.** Bernal-González, Calderón-Moreno and Prado-Bassas, [arXiv:2602.19343v1 §4(2)](https://arxiv.org/html/2602.19343v1#S4) and [Results in Mathematics, §4](https://link.springer.com/article/10.1007/s00025-026-02680-x). Does \(n|c_n|^{1/n}\to\infty\) imply frequent hypercyclicity of \((c_nD^n)\) on \(H(\mathbb C)\)? Frequent means return to every nonempty open set with positive lower natural density. The earlier Bernal-González theorem cited in §4 supplies ordinary hypercyclicity under mere unboundedness. The current authors' positive sufficient theorem requires additional control of successive coefficient ratios. Title/author, quantitative difference-set, and GitHub/Lean checks located no exact same-scope counterexample.

**Scope.** No. Even \(|c_n|^{1/n}\to1\) can hold while the return times to one fixed nonempty open set have upper natural density zero for every entire function. The same construction addresses the adjacent §4(1) when \(\Phi(z)=z\) and the powers in the version of record are used. We record the two compatible clauses as one result.

For \(m\ge1\), let \(B_m=\{m^2,m^2+1,\ldots,(m+1)^2-1\}\), let \(h_m=\lfloor\sqrt m\rfloor\), and set
\[
c_{m^2+r}=2^{-r h_m}\quad(0\le r\le 2m).
\]
For \(n\in B_m\), \(0\le -\log c_n/n\le 2m h_m\log 2/m^2\to0\), so both asserted root conditions follow. For consecutive indices within each block the ratio equals \(2^{-h_m}\to0\), so the earlier sufficient hypothesis controlling successive ratios away from zero does not apply.

Let \(U=\{g:\sup_{|z|\le1}|g(z)-1|<1/4\}\). This is open and contains the constant \(1\). Let \(A=\{n:c_n f^{(n)}\in U\}\) for any entire \(f\). If \(n,n+k\) are in \(A\) for some \(k\ge1\), then
\[
  \left|c_{n+k} f^{(n+k)}(0)\right|>3/4,\qquad
  \left|\frac{c_n f^{(n+k)}(0)}{k!}\right|<1/4.
\]
The first follows by evaluation at zero. The second is the Cauchy estimate for the coefficient of \(z^k\) in \(c_n f^{(n)}-1\) on the unit circle. In particular \(c_n/(c_{n+k}k!)<1/3\). If the two indices lie in the same block, however, \(c_n/c_{n+k}=2^{h_m k}\).

Fix a positive integer \(L\). For all sufficiently large \(m\), every gap \(1\le k\le L\) within the block is forbidden between two visits, simultaneously over the finitely many such \(k\). Thus in every sufficiently late block or initial portion of that block the number of returns is at most its length divided by \(L+1\), plus one. Up to \(N\) the number of blocks is \(O(\sqrt N)\), and the finitely many early blocks give only a constant depending on \(L\). Hence \(\limsup_{N\to\infty}|A\cap[1,N]|/N\le1/(L+1)\). As \(L\) was arbitrary the upper density is zero. This rules out a frequently hypercyclic vector and even an upper frequently hypercyclic vector. The prior ordinary criterion still gives a hypercyclic vector for this sequence, because our coefficients satisfy the displayed divergent root hypothesis.

For §4(1) use the exponential-type symbol \(\Phi(z)=z\), which has a zero at \(0\) and no zeros on any annulus \(R_1\le |z|\le R_2\) with \(R_1>0\). With root bounds \(\gamma=\delta=1\) one can choose \(0<R_1<1<R_2\), meeting the circle inequalities. Hence the very same witness shows the root-size replacement in that question is insufficient.
