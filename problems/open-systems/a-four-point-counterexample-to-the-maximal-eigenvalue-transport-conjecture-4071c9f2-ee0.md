# A four-point counterexample to the maximal-eigenvalue transport conjecture

**Independently checked answer**

## Original problem

For every integer d≥1 and every μ,ν∈P_2(R^d) in convex order, meaning that ∫_{R^d}φ dμ≤∫_{R^d}φ dν for every convex φ:R^d→R, let f:S_d→[0,+∞] be f(A)=λ_max(A) for A∈S_d^+ and f(A)=+∞ otherwise, where S_d^+ is the cone of positive-semidefinite real symmetric d×d matrices. Define F(μ,ν)=inf{∫_{R^d} f(dλ/d|λ|)d|λ| : λ is an S_d^+-valued finite measure on R^d and tr((1/2)∇²λ)=ν−μ in the sense that ∫_{R^d}(1/2)∇²φ:dλ=∫_{R^d}φ dν−∫_{R^d}φ dμ for every φ∈C_b^2(R^d)}. Prove that F(μ,ν)=λ_max(∫_{R^d}x⊗x d(ν−μ)).

[Section 4.3, Example (iv)](https://arxiv.org/abs/2311.13872v3)

## Result

Take $\mu=\delta_0$ in the plane and let $\nu$ put mass $1/4$ on each of $e_1,-e_1,e_2,-e_2$. These measures are in convex order, and their covariance increment is $I_2/2$. For the positive-semidefinite matrix-valued transport problem posed by Bulanyi, the cost is strictly greater than $\lambda_{\max}(I_2/2)=1/2$. Thus the covariance eigenvalue does not determine the cost even for this symmetric four-point target.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
