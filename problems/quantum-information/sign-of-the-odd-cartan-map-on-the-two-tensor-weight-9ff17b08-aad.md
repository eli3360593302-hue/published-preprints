# sign of the odd Cartan map on the two-tensor weight

**Independently checked answer**

## Original problem

For every n>=2 and r>=1, let U_v(q_n) be Olshanski's quantum queer supergroup over Q(v), let H_r^c be the generic Hecke-Clifford superalgebra over Q(v) with q=v^2, and let V(n|n) be the Q(v)-superspace of even and odd dimension n. Let Phi_r: U_v(q_n) -> End^s_{H_r^c}(V(n|n)^{tensor r}) be Olshanski's Schur-Weyl epimorphism. Let xi_{n,r}: U_v(q_n) -> Q_v^s(n,r) be the homomorphism sending E_j,E_{bar j},F_j,F_{bar j},K_i^{+/-1},K_{bar i} to X_{j,r},X_{bar j,r},Y_{j,r},Y_{bar j,r},G_{i,r}^{+/-},G_{bar i,r}, respectively, for 1<=i<=n and 1<=j<=n-1. Using the H_r^c-module isomorphism V(n|n)^{tensor r} congruent to direct sum_{lambda in Lambda(n,r)} x_lambda H_r^c to induce omega_r: Q_v^s(n,r) -> End^s_{H_r^c}(V(n|n)^{tensor r}), does the equality Phi_r=omega_r circ xi_{n,r} hold?

[Section 8, Remark 8.5](https://arxiv.org/abs/2411.14764v1)

## Result

That even endomorphism space is one-dimensional. In the $(\lambda,\lambda)$ block of the target's Prop. 2.4, the only underlying matrix is $2E_{22}$. Its two allowed splits have odd cell 0 or 1, hence exactly one even basis vector, the identity on the block. Even right module homomorphisms are the same in the ordinary and signed conventions. Thus $F|_{M_\lambda}$ is a nonzero scalar multiple of $F_0$. The scalar cancels in transport of (2), and the contradiction with (3) persists. This proves the failure for the stipulated equality induced by a supermodule isomorphism. The common kernels and any abstract algebra isomorphism by common quotient are consistent with this calculation. An identification changing the right action, allowing parity changes, or replacing a specified generator by its negative is outside this fixed supermodule comparison.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
