# The exact minimax probability-matrix rate for graphons with spectral decay

**Mathematics checked, prior coverage under review**

## Original problem

In the undirected graphon model, let xi_1,...,xi_n be iid Uniform([0,1]), let A_ij independently have distribution Bernoulli(M_ij) for 1 <= i < j <= n, where M_ij=W(xi_i,xi_j) for i != j and M_ii=0, and measure error by n^{-2}||Mhat-M||_F^2. For alpha>1/2, let W(alpha) be the class of [0,1]-valued symmetric graphons whose integral-operator eigenvalues (omega_k), ordered by nonincreasing absolute value, satisfy |omega_k| <= C k^{-alpha} for every k and some constant C, and whose diagonal spectral partial sums sum_{i=1}^k omega_i phi_i(x)^2 converge to W(x,x) in L2. The USVT upper bound over W(alpha) is n^{-(2alpha-1)/(2alpha)}, while for alpha>1 the minimax lower bound is (n log n)^{-(2alpha-1)/(2alpha)}. Does there exist a nonempty range I contained in (1/2,1) such that, for every alpha in I, inf_Mhat sup_{W in W(alpha)} n^{-2} E||Mhat-M||_F^2 is at least a constant multiple of (n log n)^{-(2alpha-1)/(2alpha)}, hence matches the established upper rate up to a logarithmic factor?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Main Results, Remark after Theorem 5; quote: "The upper and lower bounds have matching rates (up to a log factor) of convergence for α > 1. The difficulty in proving matching lower bounds for α ≤ 1 is in constructing a packing set of the …](https://arxiv.org/abs/2410.01073)

## Result

**Answer.** For every fixed α>1/2 and fixed C>0, the minimax rate is n^{-(2α-1)/(2α)}, with no logarithmic loss. This includes the entirety of (1/2,1) and also removes the log loss of Theorem 5 for α>1 in the i.i.d.-uniform model. The lower bound continues to hold if the estimator sees the actual latent positions. The upper bound is the source's Theorem 4. The proof uses both signs of the integral-operator spectrum, permitted by the source; it does not give the same conclusion under an added positive-semidefinite restriction or under the source's separate Stiefel packing constraints.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
