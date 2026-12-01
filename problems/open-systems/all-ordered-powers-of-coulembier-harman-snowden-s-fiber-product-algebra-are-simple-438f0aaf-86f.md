# All ordered powers of Coulembier–Harman–Snowden's fiber-product algebra are simple

[Read the full proof](../../proof-notes/2026-12-01/open-systems/all-ordered-powers-of-coulembier-harman-snowden-s-fiber-product-algebra-are-simple-438f0aaf-86f.md)

**Independently checked answer**

## Original problem

Let k be any field, let C_i be the i-th Delannoy category, put A=C_1(R), B=C_2(R), A_1=A\boxtimes 1, and A_2=1\boxtimes A, and form the pre-Tannakian 2-fiber product F of C_1 and C_1\boxtimes C_1 over C_1\boxtimes C_1 using tensor functors Phi_3(A)=A_1\oplus 1\oplus A_2 and Phi_4(A_1)=E, Phi_4(A_2)=A_2, where E=A_1\oplus 1\oplus A_2\oplus A_1^(2)\oplus A_1\oplus A_2\oplus(A_1\otimes A_2), all displayed sums being lexicographic. Let C=Phi(B) in F be the resulting type-2 Delannic algebra, where Phi is induced by Phi_1(B)=A\oplus A^(2) and Phi_2(B)=A_1\oplus A_2^(2). For every integer n>=0, let C^(n) be the ordered étale algebra of strictly increasing n-tuples from C, with its lexicographic order (and C^(0)=1). Given that C and C^(2) are simple and C has categorical dimension 0, is C^(n) simple for every n>=0?

[Section 8.2](https://arxiv.org/abs/2510.10317)

## Result

A global idempotent of $C^{(n)}$ is a compatible pair of global idempotents $p$ of $X^{(n)}$ and $q$ of $Y^{(n)}$; in the common presentation they are the same idempotent of $S^{(n)}$. This follows directly from the definition of morphisms in the 2-fiber product and the componentwise multiplication. Restrict $q$ to $Q$; it is a scalar idempotent $b\in\{0,1\}$, so the common idempotent is $b$ throughout $E^{(n)}$. The restriction of $p$ to each $L_\tau$ is a scalar idempotent $b_\tau$. Comparing on the nonzero common factor $A_1^{(m(\tau))}$ forces $b_\tau=b$ for each $\tau$. Consequently $p=b$ on all of $X^{(n)}$, and by faithfulness of $\Phi_4$ the equality in $S^{(n)}$ forces $q=b$ on all of $Y^{(n)}$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
