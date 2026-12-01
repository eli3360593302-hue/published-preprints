# The pointwise two-diffusion heat cascade has equal Hautus and true control times

[Research question card](../../../problems/open-systems/the-pointwise-two-diffusion-heat-cascade-has-equal-hautus-and-true-control-times-8c8402d4-a2f.md)

## Original problem

Does the quantitative Fattorini–Hautus infimum T* equal the already known true minimal null-control time for the exact two-diffusion Dirichlet heat cascade with fixed scalar point control on the second component?

The original cascade on (0,1), upper triangular unit coupling and positive d with sqrt(d) irrational; point x0 in (0,1) with every sine mode nonzero; finite spectral condensation, including nonzero simultaneous weak observation. Original source state norm as in its pointwise §3.3.3, with handling of equivalent Sobolev normalizations explicitly reported.

[arXiv:2401.17051v1 Remark 1.12 explicitly naming §3.3.3, Eq. (3.9)-(3.10), with (1.4)-(1.5) and Appendix C; preprint is version used for equation numbers](https://arxiv.org/html/2401.17051v1#S3.SS3.SSS3)

## Result

The pointwise two-diffusion heat cascade has equal Hautus and true control times.

The exact Dirichlet cascade in Ammar Khodja–Benabdallah–González Burgos–Morancey §3.3.3, on $(0,1)$ with fixed point control at $x_0$ in the second equation. Assume $\sqrt d$ and $x_0$ are irrational, with finite condensation index. Then $T^*=T_{\min}$, allowing $0$ and $+\infty$ for the times.

## Proof and verification

**Scope.** The exact Dirichlet cascade in Ammar Khodja–Benabdallah–González Burgos–Morancey §3.3.3, on \((0,1)\) with fixed point control at \(x_0\) in the second equation. Assume \(\sqrt d\) and \(x_0\) are irrational, with finite condensation index. Then \(T^*=T_{\min}\), allowing \(0\) and \(+\infty\) for the times.

[Remark 1.12 of arXiv:2401.17051v1](https://arxiv.org/html/2401.17051v1#S1.SS2) explicitly asks about this example separately from the abstract problem. Its [§3.3.3](https://arxiv.org/html/2401.17051v1#S3.SS3.SSS3) gives the true time by a joint limsup and leaves the comparison with \(T^*\) open. Here the common point \(x_0\) constrains the two observation coefficients on those close spectral pairs that contribute to that limsup.

## Spectral representation and the original time formula

Put \(\kappa_n=\pi^2n^2\), \(\phi_n(x)=\sqrt2\sin(n\pi x)\). The adjoint of the cascade generator is lower triangular in the \(n\)-th sine block, with diagonal entries \(-\kappa_n,-d\kappa_n\) and lower entry \(1\). Its eigenvalues with sign reversed are \(\lambda_{n,1}=\kappa_n\), \(\lambda_{n,2}=d\kappa_n\). The two corresponding eigenvectors \(f_{n,j}\) are proportional to
\[
 \begin{pmatrix}\phi_n\\ \phi_n/((d-1)\kappa_n)\end{pmatrix},
 \qquad
 \begin{pmatrix}0\\\phi_n\end{pmatrix}.
\]
In either \(L^2\) or the Dirichlet sine realization of \(H^{-1}\) on both components, take the proportionality factor \(\kappa_n^{-s/2}\) for \(s=0,-1\), respectively, so these vectors form a Riesz basis. Indeed the same-norm Fourier-coordinate basis is orthonormal, and the corresponding two-by-two triangular change of basis and its inverse have uniformly bounded entries.

For the scalar forcing \((0,\delta_{x_0}u)^{\mathsf T}\) and the pivot norm squared \(\sum_n\kappa_n^s|y_n|^2\), the adjoint observation coefficients \(b_{n,j}=B^*f_{n,j}\) are
\[
 b_{n,1}=\frac{\kappa_n^{s/2}}{(d-1)\kappa_n}\,\phi_n(x_0),
 \qquad b_{n,2}=\kappa_n^{s/2}\,\phi_n(x_0).
\]
This follows by pairing with the second sine coordinate of the forcing. Thus \(-\log|b_{n,j}|\) and \(-\log|\phi_n(x_0)|\) differ by \(O(\log \lambda_{n,j})\). The formula of [§3.3.3, citing Ref. [4], Theorem 6.31](https://arxiv.org/html/2401.17051v1#S3.SS3.SSS3) therefore reads
\[
 T_{\min}
 =\max_{j=1,2}\limsup_{n\to\infty}
 \frac{-\log|b_{n,j}|-\log|E'(\lambda_{n,j})|}{\lambda_{n,j}},
 \qquad E(z)=\prod_{\lambda\in\Lambda}(1-z^2/\lambda^2).
\]
The two pivots have the same infimum of null-control times if the printed cross-reference to the pivot of §3.3.2 is used. To verify this, the \(H^{-1}\) point input is bounded and the \(L^2\) point input is admissible. For the latter, the square of the adjoint observation of a free evolution is bounded by \(C\sum_n e^{-2\min(1,d)\kappa_n t}\|v\|^2\), using the uniformly bounded diagonalization on each sine block and bounded \(\phi_n(x_0)\). This is integrable at \(0\). Thus for the same input and \(L^2\) datum the two solutions agree as \(H^{-1}\) distributions. Controllability on \(H^{-1}\) implies controllability on \(L^2\) at the same time. Controllability on \(L^2\) implies controllability on \(H^{-1}\) at any strictly larger time, by free positive-time heat smoothing first. The resulting infima coincide. The argument below compares against the original Hautus inequality in either pivot directly.

For either spectral branch, choose \(m\) in the other branch by rounding \(\sqrt{\lambda_{n,j}/(\pi^2 d_{3-j})}\) to the nearest integer, where \(d_1=1,d_2=d\). For large \(n\) this is a positive integer. Write \(\lambda'=\lambda_{m,3-j}\) and \(\Delta_\lambda=|\lambda_{n,j}-\lambda'|\). The source's Lemma C.1 and its form with the branches exchanged give
\[
\frac{-\log|E'(\lambda_{n,j})|+\log\Delta_\lambda}{\lambda_{n,j}}\longrightarrow 0.
\]
For clarity, this also follows from
\(
 \prod_{n\ge1}(1-z^2/(\pi^2 d_j n^2)^2)
 =\sin(\sqrt{z/d_j})\sinh(\sqrt{z/d_j})/(z/d_j)
\)
on \(z>0\), with the derivative taken in the branch of the root. The other branch's sine is comparable in magnitude to \(\Delta_\lambda/\sqrt{\lambda_{n,j}}\). The hyperbolic terms contribute \(O(\sqrt{\lambda_{n,j}})\) to the logarithm, and the power factors contribute \(O(\log\lambda_{n,j})\).

## An exponentially close pair has a visible member

The finite condensation hypothesis gives a finite Bohr index, either by the source's Appendix C or by the original inequality \(\mathrm{Bohr}(\Lambda)\le\operatorname{c}(\Lambda)\). Hence there are \(C_0>0\) and \(M>0\) such that every distinct pair \(\lambda,\lambda'\in\Lambda\) obeys \(|\lambda-\lambda'|\ge C_0 e^{-M\lambda}\). The definition of the Bohr limsup supplies this for large \(\lambda\), and the finitely many remaining \(\lambda\) have positive distances from the other eigenvalues.

Fix \(\epsilon>0\). Consider any sufficiently large \(\lambda=\pi^2 d_j n^2\) with an opposite-branch member \(\lambda'=\pi^2 d_{3-j}m^2\) satisfying \(\Delta=|\lambda-\lambda'|\le e^{-\epsilon\lambda}\). With \(g=\gcd(n,m)\), \(\lambda/g^2,\lambda'/g^2\) are also distinct eigenvalues. The preceding lower bound gives
\[
\Delta/g^2\ge C_0 e^{-M\lambda/g^2}.
\]
Together with the upper bound on \(\Delta\), this gives \(g^2\le 2M/\epsilon\) for all sufficiently large \(\lambda\) in these pairs. In fact
\(\epsilon\lambda\le M\lambda/g^2-\log C_0-2\log g\), and the fixed additive constant is at most \(\epsilon\lambda/2\) for large \(\lambda\).

Choose Bézout coefficients \(u,v\in\mathbb Z\) such that \(un+vm=g\) and \(|u|+|v|\le C(n+m)\). Such coefficients follow by reducing one coefficient modulo \(m/g\) and solving for the other. Using distance to \(\mathbb Z\), denoted by \(\|\cdot\|_{\mathbb R/\mathbb Z}\),
\[
\|g x_0\|_{\mathbb R/\mathbb Z}\le
(|u|+|v|)\max\{\|n x_0\|_{\mathbb R/\mathbb Z},\,\|m x_0\|_{\mathbb R/\mathbb Z}\}.
\]
The left side has a positive lower bound over the finite list of permitted \(g\), since \(x_0\) is irrational. The two indices are \(O_d(\sqrt{\lambda})\) on these pairs. As \(|\sin\pi t|\ge2\|t\|_{\mathbb R/\mathbb Z}\), it follows that
\[
 \max(|b_{n,j}|,|b_{m,3-j}|)\ \ge\ C_\epsilon\lambda^{-2}
\]
in both indicated pivots. The power \(2\) uses the smallest possible polynomial prefactor in the \(H^{-1}\) observation.

## Comparison under the original inequality

Take any positive time parameter \(\sigma\) for which the Hautus inequality (1.4) holds. The single-eigenvector test at \(z=\lambda\) yields \(-\log|b_\lambda|\le \sigma\lambda+O(\log\lambda)\). For those opposite-branch pairs with \(\Delta_\lambda>e^{-\epsilon\lambda}\), this proves
\[
\frac{-\log|b_\lambda|-\log\Delta_\lambda}{\lambda}
\le \sigma+\epsilon+o(1).
\]

For the complementary pairs, write \(f_w,f_s\) for the member with weaker and stronger observation respectively, with eigenvalues \(\lambda_w,\lambda_s\), coefficients \(b_w,b_s\). The test object
\[
 v=f_w-\frac{b_w}{b_s}f_s,\qquad z=\lambda_w
\]
has \(B^*v=0\), and its norm has a positive uniform lower bound by the Riesz basis property. The residual is a scalar multiple of \(f_s\) with absolute coefficient \(\Delta_\lambda|b_w/b_s|\). The two eigenvectors have uniformly bounded norms. Therefore (1.4) gives
\[
 \Delta_\lambda |b_w|\ \ge\ C\lambda_w e^{-\sigma\lambda_w}|b_s|
 \ \ge\ C_\epsilon' \lambda^{-1} e^{-\sigma\lambda}.
\]
The last step follows from the visibility estimate and \(|\lambda-\lambda_w|\le e^{-\epsilon\lambda}\). Since \(|b_\lambda|\ge |b_w|\), the same upper bound on the logarithmic cost holds for the original member of the pair, with \(\sigma+o(1)\) on the right. This supplies the \(\Delta_\lambda|b_\lambda|\) product from the very same pair in the true-time formula.

Combine the two cases, use the derivative comparison and take \(\epsilon\downarrow0\). This gives \(T_{\min}\le\sigma\) whenever the Hautus estimate with parameter \(\sigma\) holds, hence \(T_{\min}\le T^*\). The opposite inequality follows from the necessary Hautus test, [Theorem 1.1 of the source](https://arxiv.org/html/2401.17051v1#S1.SS1). This proves equality, including when there is no finite \(\sigma\). The conclusion identifies the infimum; the behavior at that infimum is a separate question.
