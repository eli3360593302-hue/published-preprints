# Exact circuit imbalance as a box-constrained Hoffman constant

**Independently checked answer**

## Original problem

Let A in R^{m x n} have full row rank, let B={x in R^n: ell <= x <= u} for arbitrary ell,u in R^n with ell<u componentwise, and let kappa(A):=max{|g_i|/|g_j|: g is a nonzero support-minimal vector in ker(A), i,j in supp(g)} be the circuit imbalance measure. Can one choose norms on R^n and R^m such that the Hoffman constant of a box-constrained solution mapping is exactly kappa(A), in direct analogy with the Euclidean identities H(P_{A,B,{0}})=H(P_{A^T,R^m,-B})=chi(A) and H(P_{I_n,B,ker(A)})=H(P_{I_n,ker(A)^perp,-B})=overline-chi(A), where P_{A,B,{0}}(b)={x in B:Ax=b}, P_{A^T,R^m,-B}(c)={y in R^m:c-A^T y in B}, P_{I_n,B,ker(A)}(b)={x in B:x-b in ker(A)}, and P_{I_n,ker(A)^perp,-B}(c)={y in ker(A)^perp:c-y in B}?

[Section 1, Introduction](https://arxiv.org/abs/2312.09858v4)

## Result

Its output set is $P_{A,B,\{0\}}(Ab)$ and every feasible right-hand side for the latter has a lift, since $A$ is onto. This makes the sharp constant exactly the same. Applying Theorem 3 with $I_n,L$ and the $\ell^1$-input, $\ell^\infty$-output norms gives the fourth map with the same norm assignment in the reversed roles.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
