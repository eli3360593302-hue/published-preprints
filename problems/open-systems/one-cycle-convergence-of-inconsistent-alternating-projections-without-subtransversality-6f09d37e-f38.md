# One-cycle convergence of inconsistent alternating projections without subtransversality

**Independently checked answer**

## Original problem

Let A and B be closed nonempty subsets of a Euclidean space E with A∩B=∅, and generate alternating-projections iterates by x_{k+1}∈P_A P_B x_k for all k∈N. Fix x̄_1∈Fix(P_A P_B), choose x̄_2∈P_B x̄_1 with x̄_1∈P_A x̄_2, set ū=(x̄_1,x̄_2), ȳ=(x̄_1-x̄_2,x̄_2-x̄_1), and Γ={ (x,x+x̄_2-x̄_1) : x∈E }. Is it necessary for R-linear convergence of the iterates to fixed points—namely, for convergence to some x̃∈Fix(P_A P_B) satisfying ||x_k-x̃||≤γc^k for every k∈N, for some γ>0 and c∈[0,1)—that {A,B} be subtransversal at ū for ȳ relative to Γ, meaning that there exist δ>0 and κ≥0 such that dist(u,(((P_B-Id)^(-1)(ȳ_2)×(P_A-Id)^(-1)(ȳ_1))∩Γ))≤κ dist(ȳ,(P_A-Id)(x_2)×(P_B-Id)(x_1)) for every u=(x_1,x_2)∈B_δ(ū)∩Γ?

[Section 1 Introduction](https://arxiv.org/abs/1704.08926v2)

## Result

The distinction is between convergence to the set of fixed points and control of one fixed difference vector. Here neighboring terminal pairs have gaps $1+t^2/16$, and their second co-ordinate has to lie on the common prescribed gap slice when the error bound is tested. The $R$-linear conclusion imposes no such coincidence among terminal pairs. The source's consistent theorems and the sufficient inconsistent convergence assumptions of Luke–Thao–Tam use different ranges. In particular, their extra comparison between the product projection residual and the composite iteration residual fails on $u_t$: the composite fixes $a_t$ while $\operatorname{dist}(\bar\zeta,\Psi(u_t))>0$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
