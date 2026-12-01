# Integral Mackey K-theory does not have the proposed Weyl-group splitting

**Independently checked answer**

## Original problem

For every prime p and every integer n>1, let Mack_{C_{p^n}}^{f.g.} be the category of finitely generated C_{p^n}-Mackey functors. Greenlees proved the analogous K-theory splitting when n=1, and the present paper proves G(Mack_{C_{p^n}}^{f.g.}) ≃ ⨁_{t=0}^n G(Z[C_{p^{n-t}}]). Does the algebraic K-theory spectrum admit the corresponding Greenlees--May splitting K(Mack_{C_{p^n}}^{f.g.}) ≃ ⨁_{t=0}^n K(Z[C_{p^{n-t}}])?

[Section 1, Remark 1.1](https://arxiv.org/abs/2508.14207v1)

## Result

Up to the usual variance of representables, the idempotent completion of $\mathcal B_G$ is the category of finitely generated projective integral $G$-Mackey functors. For example use the covariant additive functor picture and send $X$ to $\mathcal B_G(X,-)$, so the Yoneda embedding is from the opposite category. These representables are finitely generated projective by exactness of evaluation and the free generator given by the identity. A projective finitely generated functor is a retract of a finite sum of these representables, by splitting a surjection from a representable sum on its finite list of generators. A finite sum of them is itself represented by a disjoint union. This proves the identification and accounts for its exact structure: every exact sequence of projectives is split. Take opposites if needed, then extend $i,r$ to the idempotent completions. They preserve finite sums and split exact sequences, and $r i$ is the identity up to natural isomorphism. Hence the entire projective $K$-theory for $Q$ retracts from that for $G$. In particular $K_0(\operatorname{Mack}_{C_5})$ injects, by a split map, into $K_0(\operatorname{Mack}_{C_{25}})$ for the quotient by its subgroup of order five.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
