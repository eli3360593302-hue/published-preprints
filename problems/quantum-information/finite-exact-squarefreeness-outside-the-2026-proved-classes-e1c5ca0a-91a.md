# Finite exact squarefreeness outside the 2026 proved classes

**Result with limited scope**

## Original problem

For integers N >= 1, m >= 1, k >= 2 and 1 <= l <= k-1, define polynomials p_j^{[m]}(z) by the formal generating identity sum_{j=0}^infinity p_j^{[m]}(z) epsilon^j = exp(z epsilon + epsilon^m), and set p_j^{[m]}(z)=0 for j<0. Put gamma_i=l+(i-1)k for 1 <= i <= N and define W_N^{[m,k,l]}(z)=c_N^{[m,k,l]} det[p_{gamma_i-j+1}^{[m]}(z)]_{i,j=1}^N, where c_N^{[m,k,l]}=(product_{i=1}^N gamma_i!)/(product_{1 <= i<j <= N}(gamma_j-gamma_i)), with empty products equal to 1. Here the same generating formula is used at m=1 to retain the stated conjecture's range, although its introductory definition specifies m>1. Simplicity of nonzero roots is already established for the Yablonskii-Vorob'ev case (m,k,l)=(3,2,1) and the Okamoto cases (2,3,1) and (2,3,2). Can one prove that, for every integer tuple in the stated range, every root z_0 in C with z_0 != 0 of W_N^{[m,k,l]} has multiplicity one?

m≥2 (the catalogue’s extension to m=1 is false: p_j^{[1]}=(z+1)^j/j!, so W_N^{[1,k,l]} is a constant times a power of (z+1), e.g. N=1 gives (z+1)^l with l≥2 possible — a repeated nonzero root at z=−1).

[Section 2.2, Generalized Wronskian–Hermite polynomials (conjecture)](https://arxiv.org/abs/2211.05603)

## Result

Finite exact squarefreeness outside the 2026 proved classes.

For each positive-index arithmetic progression in the finite range 2<=N<=8, 2<=k<=26, 1<=l<k and 2<=m<=70, the nonzero roots are simple. The code tests 80,175 tuples not discharged by existing theorems. The other tuples in this box are covered by the elementary monomial cases, older exact k=2 or k=3 families, or the three classes in Wu–Zhang Theorem 1.1. The proof is finite.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
