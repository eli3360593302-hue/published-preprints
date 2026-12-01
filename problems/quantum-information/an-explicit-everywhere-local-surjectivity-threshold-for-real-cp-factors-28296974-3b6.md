# An explicit everywhere local-surjectivity threshold for real CP factors

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/an-explicit-everywhere-local-surjectivity-threshold-for-real-cp-factors-28296974-3b6.md)

**Independently checked answer**

## Original problem

Work over R. For positive integers d, n_1, n_2, n_3, define the order-3 CP factorization map H_CP : R^{d x n_1} x R^{d x n_2} x R^{d x n_3} -> R^{n_1 x n_2 x n_3} by H_CP(X,Y,Z) = [[X,Y,Z]], where ([[X,Y,Z]])_{ijk} = <x_i, y_j, z_k> := sum_{p=1}^{d} X_{pi} Y_{pj} Z_{pk}, with x_i, y_j, z_k the columns of X, Y, Z. Say that a map F : R^N -> R^M has the local surjection property at a point w if for every t > 0 there exists r > 0 such that F(w) + rB is contained in F(w + tB), where B denotes the closed unit ball of the relevant space (note the quantifier order: r may depend on t, and no linear rate is demanded, so this is weaker than linear openness); say F is locally surjective everywhere if this holds at every point of its domain. It is known in the matrix case that H_MF(X,Y) = X^T Y, from R^{d x m} x R^{d x n} to R^{m x n}, has the local surjection property at (X,Y) whenever d >= dim span({x_i}_{i=1}^m union {y_j}_{j=1}^n) + min{m,n}, and hence is locally surjective everywhere as soon as d >= m + n + min{m,n}. For the tensor map only two partial facts are known: H_CP has the local surjection property at the origin whenever d >= min_{i in {1,2,3}} prod_{j != i} n_j, and the degenerate map (x,Y,Z) |-> Y^T diag(x) Z on R^d x R^{d x n_2} x R^{d x n_3} is locally surjective everywhere once d >= n_2 + n_3 + min{n_2,n_3}. Question: fixing n_1, n_2, n_3, does there exist a threshold d_0 = d_0(n_1,n_2,n_3), and if so what is it explicitly, such that for every d >= d_0 the map H_CP has the local surjection property at EVERY point of R^{d x n_1} x R^{d x n_2} x R^{d x n_3}? The known obstruction is that, unlike the bilinear form x^T y, the trilinear form <a,b,c> is coordinate dependent, which blocks the change-of-basis reduction used in the matrix proof.

[Section 3.4](https://arxiv.org/abs/2410.05022)

## Result

Guan–So arXiv:2410.05022v1 §3.4 following Proposition 3.18. All three positive mode dimensions, every real factor triple, every original perturbation radius, all larger latent row counts. A sufficient explicit row threshold is proved. Its least possible value is a separate question.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
