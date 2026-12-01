# The crossover for exponential Poisson subsampling

**Mathematics checked, prior coverage under review**

## Original problem

For every exponential rate λ>0 and subsampling proportion α∈(0,1), consider Poisson regression with E(Y|X=x)=exp(β_0+β_1x), where X has density f_X(x)=λexp(−λx) on [0,∞) and β_1<0. Among all subsampling designs with density f_ξ satisfying 0≤f_ξ≤f_X and ∫f_ξ(x)dx=α, call a design locally D-optimal when it maximizes det M(ξ,(β_0,β_1)^T), where M(ξ,(β_0,β_1)^T)=∫exp(β_0+β_1x)(1,x)^T(1,x)f_ξ(x)dx. Does there exist a crossover slope β_1*(α,λ)<0 separating the locally D-optimal two-interval designs supported on [0,a_1]∪[a_2,a_3], with 0<a_1<a_2<a_3 and F_X(a_1)+F_X(a_3)−F_X(a_2)=α, from the single-interval design f_ξ(x)=f_X(x)1_0,q_α, where q_α=−log(1−α)/λ; and, if so, is it true that β_1*(α,λ)→−∞ as α↓0 and β_1*(α,λ)→0 as α↑1?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Example 3.1 (exponential distribution); quote: "This crossover point becomes stronger negative when α gets smaller and apparently tends to −∞ as α → 0. On the other hand, when α gets larger, the crossover point apparently tends to zero."](https://arxiv.org/abs/2403.18432)

## Result

Original public problem: [Reuter–Schwabe, arXiv:2403.18432v1, Example 3.1, paragraph introducing Table 2](https://arxiv.org/html/2403.18432v1#S3), For every rate $\lambda>0$ and mass $0<\alpha<1$ the capped locally $D$-optimal design is the single left interval $[0,q_\alpha]$ for $\beta_1\le\beta_1^*(\alpha,\lambda)<0$ and is a genuine two-interval design for $\beta_1^*(\alpha,\lambda)<\beta_1<0$. Here $q_\alpha=-\log(1-\alpha)/\lambda$. For every fixed $\lambda>0$, $\beta_1^*\to-\infty$ as $\alpha\downarrow0$ and $\beta_1^*\to0$ as $\alpha\uparrow1$. The inequality in the middle sentence of the v1 paragraph is reversed relative to its preceding prose, Table 2, and the claim in the following paragraph. We give the direction proved.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
