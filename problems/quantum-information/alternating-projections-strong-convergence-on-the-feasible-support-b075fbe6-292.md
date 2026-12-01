# Alternating projections: strong convergence on the feasible support

**Result with limited scope**

## Original problem

Let H be a Hilbert space, let A be a linear subspace of H of finite codimension k>1, and let B be a Hilbert lattice cone, so that (A,B) is a general Moment Problem. For an arbitrary a_0 in H, define b_n=P_B(a_{n-1}) and a_n=P_A(b_n) for every n>=1. Bauschke and Borwein proved that when k=1 these alternating-projection sequences converge in norm to a point of A intersection B. Must both sequences {a_n} and {b_n} converge in norm for every such Moment Problem with k>1?

[Section 4](https://arxiv.org/abs/2511.07953)

## Result

What remains is controlling ||1_(Jᶜ)b_n|| for a general U_0 without a positive orthonormal basis. The exact running maximum locates the issue: positive growth of u_m−u_n on the forced-zero support for m≤n can create a moving L² tail, even though u_n has convergent coefficients in the complementary normal space. Neither the weak limit nor the bound on J controls that tail. The November 2026 examples [arXiv:2611.14829v1](https://arxiv.org/abs/2611.14829v1) use a general generated cone and do not give a lattice-cone counterexample. Evidence identity: conditional/partial for the original all-k question, zero full-original count.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
