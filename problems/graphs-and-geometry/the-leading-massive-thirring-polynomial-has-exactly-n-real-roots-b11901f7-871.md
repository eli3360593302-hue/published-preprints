# The leading massive Thirring polynomial has exactly $N$ real roots

**Independently checked answer**

## Original problem

Fix an integer N >= 1. Let L be the 2N x 2N nilpotent lower shift matrix, with entries L_{j+1,j} = 1 for j = 1,...,2N-1 and all other entries zero, so that (Lz)_1 = 0, (Lz)_j = z_{j-1} for 2 <= j <= 2N, and L^{2N} = 0. For (x,t) in R^2 define two column vectors b = b(x,t) and c = c(x,t) in C^{2N} by letting b_j and c_j be the coefficients of w^{j-1}, j = 1,...,2N, in the formal power series exp((i/2) x w - (i/4) t w^2) and exp(-(i/2) x w + (i/4) t w^2) respectively; explicitly, b_j = sum over n = 0,...,floor((j-1)/2) of (i x/2)^{j-1-2n} (-i t/4)^n / (n! (j-1-2n)!), a rescaled Hermite polynomial, and c_j is the complex conjugate of b_j for real x and t. Set p_N(x,t) = (-i)^N det[ b, Lb, ..., L^{N-1} b, c, Lc, ..., L^{N-1} c ], the determinant of the 2N x 2N matrix whose 2N columns are the listed vectors in that order. Then p_N is a polynomial in (x,t) with real coefficients, even in t, satisfying p_N(-x,t) = (-1)^N p_N(x,t) and the exact scaling law p_N(lambda x, lambda^2 t) = lambda^{N^2} p_N(x,t) for all lambda > 0, so that p_N(x,t) = a_0 x^{N^2} + a_1 x^{N^2-4} t^2 + ... + a_J x^{N^2-4J} t^{2J} with J = floor(N^2/4), real a_0,...,a_J and a_0 nonzero. Let q_N be the one-variable real polynomial of degree N^2 obtained by putting t = 1, that is q_N(y) = p_N(y,1) = a_0 y^{N^2} + a_1 y^{N^2-4} + ... + a_J y^{N^2-4J}, equivalently the polynomial characterized by p_N(x,t) = |t|^{N^2/2} q_N(x/sqrt(|t|)) for t not equal to 0; q_N depends only on N and contains no free parameters, and it is determined up to an irrelevant nonzero real constant multiple. Prove or disprove the following: for every integer N >= 1, q_N has exactly N real roots, counted with multiplicity among its N^2 roots, so that the remaining N(N-1) roots are non-real and form N(N-1)/2 conjugate pairs, i.e. N(N-1)/2 roots in the open upper half-plane and N(N-1)/2 in the open lower half-plane. For orientation, q_1(y) = -y, q_2 is proportional to y^4 - 3, q_3 is proportional to y (y^8 - 18 y^4 - 135), q_4 is proportional to y^16 - 60 y^12 - 450 y^8 - 31500 y^4 + 23625, and the assertion has so far been confirmed only numerically, for N = 1,...,6, where the N real roots turn out to be simple; the case N >= 7 is open. Context fixing the intent, not part of the statement to be proved: p_N is the leading-order part, under the scaling x -> lambda x, t -> lambda^2 t, of the degree-N^2 denominator polynomial P_N(x,t) of the N-th rational solution u = Q_N/conj(P_N) e^{-it}, v = R_N/P_N e^{-it} of the massive Thirring model i(u_t + u_x) + v = |v|^2 u, i(v_t - v_x) + u = |u|^2 v, which describes N algebraic solitons of equal mass; the real roots of q_N give the leading-order soliton positions x = O(sqrt(|t|)) as |t| -> infinity, and the real-root count above is the only unproven hypothesis in the proofs that P_N(.,t) has N(N-1)/2 zeros in the upper and N(N+1)/2 zeros in the lower half-plane for large |t| and that the conserved mass of the solution equals 4 pi N.

Integer N ≥ 1; definitions as in arXiv:2603.28544 §1.2.

[Section 1.2, Main results, Remark 6 (arXiv:2603.28544)](https://arxiv.org/abs/2603.28544)

## Result

The leading massive Thirring polynomial has exactly $N$ real roots.

For each integer $N\ge 1$, the real polynomial $\widehat p_N$ in Zhao–He–Feng–Pelinovsky, [arXiv:2603.28544v1](https://arxiv.org/html/2603.28544v1), §1.2, equations (1.22)–(1.23) and Remark 6, has exactly $N$ real roots. In fact all $N^2$ roots are simple. The remaining roots split equally between the two open half-planes. This verifies the root-count hypothesis of their Theorem 3.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
