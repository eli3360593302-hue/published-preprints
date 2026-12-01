# Uniform transient bound for a symmetric vehicle string

[Research question card](../../../problems/open-systems/uniform-transient-bound-for-a-symmetric-vehicle-string-0f1afbc1-a5e.md)

## Original problem

For every integer n >= 3, consider the homogeneous initial-condition dynamics xi_dot=A_n xi with xi=(x,dot{x}) in R^(2n), A_n=[[0,I_n],[-L_n,-L_n-0.1I_n]], where L_n is the symmetric path Laplacian with diagonal entries 1,2,...,2,1 and adjacent off-diagonal entries -1. (This is the double-integrator vehicle string with beta_p=beta_d=0, after translating positions to set the desired spacing d=0.) Let y=C_n x in R^3, where C_n x=(x_1-x_2, x_floor(n/2)-x_(floor(n/2)+1), x_(n-1)-x_n)^T. Does there exist a constant M<infinity, independent of n, such that for every n >= 3, every initial state xi_0 in R^(2n), and every t >= 0, ||C_n e^(tA_n) xi_0||_infinity <= M||xi_0||_infinity; equivalently, is sup_(n>=3) sup_(t>=0) ||[C_n,0]e^(tA_n)||_infinity finite?

[Section IV.B, Bidirectional (symmetric) vehicle string](https://arxiv.org/abs/2210.08903v1)

## Result

For the symmetric string and the three outputs of Hansson–Tegling §IV.B, arbitrary initial positions and velocities give a size-independent induced $\ell_\infty$ transient bound, uniform over all $t\ge0$. The same proof covers all adjacent gaps and gives their size-uniform $O((1+t)^{-1/2})$ envelope. The middle-gap envelope is sharp in the joint supremum over string lengths.

## Proof and verification

**Scope.** For the symmetric string and the three outputs of Hansson–Tegling §IV.B, arbitrary initial positions and velocities give a size-independent induced \(\ell_\infty\) transient bound, uniform over all \(t\ge0\). The same proof covers all adjacent gaps and gives their size-uniform \(O((1+t)^{-1/2})\) envelope. The middle-gap envelope is sharp in the joint supremum over string lengths.

## Exact source and statement

[Hansson and Tegling, arXiv:2210.08903v1 §IV.B, Eqs. (23)–(25) and the paragraph following Fig. 4](https://arxiv.org/html/2210.08903v1#S4.SS2) infer from numerical frequency responses that arbitrary initial-condition transients in the symmetric vehicle string may admit a length-independent upper bound. Their damping includes the strictly positive absolute-velocity term \(0.1I\). With zero desired spacing after translation, the position vector satisfies
$$
x''+(\gamma I+\beta L_n)x'+aL_nx=0,
\qquad a=\beta=1,\quad\gamma=0.1,
$$
where \(L_n\) is the degree-one-at-endpoints symmetric path Laplacian. We prove that for all \(a,\gamma>0\) and \(\beta\ge0\) there is a finite \(C_{a,\beta,\gamma}\) with
$$
\max_{1\le j<n}|x_j(t)-x_{j+1}(t)|
\le C_{a,\beta,\gamma}(1+t)^{-1/2}
\max\{\|x(0)\|_\infty,\|x'(0)\|_\infty\}
\quad (n\ge2,\ t\ge0).
$$

## Reflection and the exact Fourier multipliers

Reflect the path into a \(2n\)-periodic sequence. For \(j=1,\dots,n\) use the original coordinates, and at \(j=n+\ell\) use the coordinate \(n+1-\ell\) for \(1\le\ell\le n\). Reflect initial velocities in the same way. For the resulting sequence, the cyclic Laplacian's extra neighbor of site \(1\) has value \(x_1\), and the extra neighbor of site \(n\) has value \(x_n\). Thus the cyclic equation on this invariant reflection subspace restricts exactly to the path equation, with no change to the initial sup norms.

Put \(\lambda(\theta)=2-2\cos\theta\) and
$$
M(\lambda)=\begin{bmatrix}0&1\\-a\lambda&-\gamma-\beta\lambda\end{bmatrix}.
$$
Write \(m_j(t,\lambda)\), \(j=0,1\), for the position entries of the first row of \(e^{tM(\lambda)}\), acting on initial position and velocity. For an adjacent difference the symbols, up to the choice of forward or backward difference, are
$$
g_j(t,\theta)=(1-e^{i\theta})\,m_j(t,\lambda(\theta)),\qquad j=0,1.
$$
We bound the sum of the absolute Fourier coefficients of each \(g_j\) on the circle. If this sum is bounded by \(D(t)\), the same \(\ell_\infty\) convolution bound holds on every finite cycle: the periodically summed Fourier coefficients give the cyclic kernel, and their absolute sum over residues is at most \(D(t)\). This follows by evaluating the absolutely convergent Fourier series at the \(2n\) sampled frequencies and applying the inverse discrete Fourier transform. In particular, the aliasing step costs no length factor.

## Multiplier estimates uniform in time

At \(\lambda=0\), the scalar characteristic equation
$$
r^2+(\gamma+\beta\lambda)r+a\lambda=0
$$
has the two simple roots \(0,-\gamma\). On a fixed sufficiently small interval \(0\le\lambda\le\lambda_0\) its roots \(r_s(\lambda),r_f(\lambda)\) are real, separated, and smooth, with
$$
r_s(0)=0,\quad r'_s(0)=-a/\gamma,\quad
r_s(\lambda)\le-c\lambda,\quad r_f(\lambda)\le-c,
$$
for some \(c>0\). The scalar solutions \(m_j\) are linear combinations of \(e^{t r_s}\) and \(e^{t r_f}\) with smooth bounded coefficients and bounded first derivatives in \(\lambda\), by inversion of the two initial-value conditions. On a fixed small angular neighborhood of zero we have \(\lambda(\theta)\asymp\theta^2\) and \(|\lambda'(\theta)|\le C|\theta|\). It follows there, with fixed constants that may change, that
$$
|m_j(t,\lambda(\theta))|\le C e^{-ct\theta^2},
\qquad
|\partial_\theta m_j(t,\lambda(\theta))|\le C(1+t)|\theta|e^{-ct\theta^2}.
$$
The fast-root term is included by decreasing \(c\). In particular,
$$
|g_j(t,\theta)|\le C|\theta|e^{-ct\theta^2},
\qquad
|\partial_\theta g_j(t,\theta)|\le C\bigl(1+(1+t)\theta^2\bigr)e^{-ct\theta^2}.
$$

Away from that angular neighborhood, \(\lambda\) ranges over a compact positive interval. Both roots have uniformly strictly negative real part because \(\gamma+\beta\lambda>0\) and \(a\lambda>0\). This gives uniform \(Ce^{-c't}\) bounds for \(e^{tM(\lambda)}\) and its first \(\lambda\) derivative, with some \(c'>0\). For a direct justification that includes repeated roots, a unitary triangularization of each uniformly bounded \(2\times2\) matrix gives a semigroup bound \(C(1+t)e^{-\nu t}\) where \(-\nu\) bounds the two real parts. The off-diagonal entry in the triangular exponential is an integral of a product of the two scalar exponentials. Absorb the prefactor into a weaker exponential. For the derivative use \(\partial_\lambda e^{tM}=\int_0^t e^{(t-s)M}M'e^{sM}\,ds\), then absorb the extra factor \(t\). All constants are independent of \(n\). Multiplication by \(1-e^{i\theta}\) and taking an angular derivative preserve the exponential bound away from zero.

Integrating these small and large angular estimates gives
$$
\|g_j(t,\cdot)\|_2\le C(1+t)^{-3/4},
\qquad
\|\partial_\theta g_j(t,\cdot)\|_2\le C(1+t)^{-1/4}.
$$
For \(t\ge1\) these powers follow by the change of variables \(u=\sqrt t\,\theta\) in the squared norms. For \(0\le t\le1\) the symbols and their derivatives are bounded on the compact circle. Let \(N=\lceil\sqrt{1+t}\rceil\). Applying Cauchy–Schwarz to the Fourier sum for \(|k|\le N\) and with the weight \(k^{-2}\) for its tail, and using Parseval, gives
$$
\sum_{k\in\mathbb Z}|\widehat g_j(t,k)|
\le C\left(N^{1/2}\|g_j(t,\cdot)\|_2+
                 N^{-1/2}\|\partial_\theta g_j(t,\cdot)\|_2\right)
\le C(1+t)^{-1/2}.
$$
Combining the cyclic kernel bound, reflection, and the two independent initial inputs proves the claim, including the original three specified gaps.

## Sharp time decay in the joint length supremum

Let \(n=\lceil\pi\sqrt t\rceil\) for large \(t\), \(\theta=\pi/n\), \(x'_j(0)=0\), and \(x_j(0)=\cos((j-\tfrac12)\theta)\), the first nonconstant path mode. The initial norm is at most one, \(\lambda(\theta)t\to1\), and \(m_0(t,\lambda(\theta))\to e^{-a/\gamma}>0\). The latter follows from the simple-root expansion and the slow coefficient \(1\) at \(\lambda=0\). For \(j=\lfloor n/2\rfloor\), the difference of the two initial cosines equals \(2\sin(j\theta)\sin(\theta/2)\), whose product with \(\sqrt t\) tends to one. Thus this middle gap is asymptotic to \(e^{-a/\gamma} t^{-1/2}\) along the selected lengths.

## Prior scope

The original §IV.B has a numerical upper bound at \(n=400\) and evidential frequency plots. The [published conference record](https://portal.research.lu.se/sv/publications/input-output-pseudospectral-bounds-for-transient-analysis-of-netw/) links the 2022 study. Work on [symmetry and harmonic disturbance amplification](https://arxiv.org/abs/1603.06970) uses a different response operator. Searches with the source identifier, authors, actual positive absolute-velocity damping and arbitrary initial conditions on 2026-12-01 found no directly matching uniform induced-\(\ell_\infty\) initial-data bound. The proof works because the gap kills the constant mode and the low-frequency slow root is quadratic in wave number. It uses the fixed strictly positive absolute damping \(\gamma\) to separate the slow and fast roots at zero.
