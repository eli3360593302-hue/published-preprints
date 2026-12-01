# The quantitative Hautus time can be strictly below the null-control time

[Research question card](../../../problems/open-systems/the-quantitative-hautus-time-can-be-strictly-below-the-null-control-time-d0a51ea6-b83.md)

## Original problem

Let H and U be complex Hilbert spaces, with U separable. Let A generate a C_0-semigroup on H, and let B:U→D(A^*)' be an admissible control operator, meaning that for every T>0 there is K_T>0 such that ∫_0^T ‖B^*e^{tA^*}v‖_U^2 dt≤K_T‖v‖_H^2 for all v∈D(A^*). Consider y'(t)=Ay(t)+Bu(t), y(0)=y_0∈H, with u∈L^2(0,T;U); null controllability in time T means that every y_0 can be driven to y(T)=0. Assume that -A^* has distinct eigenvalues (λ_k)_{k≥1}, ordered by nondecreasing modulus and, at equal modulus, increasing argument, such that Re λ_k≥δ|λ_k| for some δ>0 and all k≥1, and ∑_{k≥1}|λ_k|^{-1}<∞. Assume their geometric multiplicities r_k are uniformly bounded and that the associated normalized eigenvectors φ_{k,j}, 1≤j≤r_k, have dense span in H. Define T^* as the infimum of T>0 for which some C_T>0 satisfies ‖v‖_H^2≤C_T e^{2T Re λ}(‖(A^*+λ)v‖_H^2/(Re λ)^2+‖B^*v‖_U^2/Re λ) for every v∈D(A^*) and every λ∈C with Re λ>0. Set E(z)=∏_{k≥1}(1−z^2/λ_k^2) and c(Λ)=limsup_{k→∞}[−log|E'(λ_k)|]/Re λ_k. When 0<T^*<∞ and 0<c(Λ)<∞, the known minimal null control time lies in [T^*,T^*+c(Λ)]. Must it equal T^*, including when weak observation of eigenvectors and spectral condensation occur together?

[Section 1.1](https://arxiv.org/abs/2401.17051)

## Result

The quantitative Hautus time can be strictly below the null-control time.

A bounded scalar control on a self-adjoint negative diagonal generator with positive simple normally ordered spectrum, complete orthonormal eigenvectors, and finite positive exponential condensation. For any $a,c>0$, the example has $T^*=\max(a,c)$, $\operatorname{c}(\Lambda)=c$, and actual null controllability exactly for $T>a+c$.

## Proof and verification

**Scope.** A bounded scalar control on a self-adjoint negative diagonal generator with positive simple normally ordered spectrum, complete orthonormal eigenvectors, and finite positive exponential condensation. For any \(a,c>0\), the example has \(T^*=\max(a,c)\), \(\operatorname{c}(\Lambda)=c\), and actual null controllability exactly for \(T>a+c\).

This gives a negative answer to the general question in [Ammar Khodja–Benabdallah–González Burgos–Morancey, arXiv:2401.17051v1, §1.2 Remark 1.12](https://arxiv.org/html/2401.17051v1#S1.SS2) about equality of the time \(T^*\) in their (1.4)–(1.5) with the actual minimal null-control time when both spectral condensation and weak observation occur. Taking \(a\ge c\) attains the full upper endpoint \(T^*+\operatorname{c}(\Lambda)\) of their theorem.

## The diagonal pair system

Use \(H=\ell^2(\mathbb N;\mathbb C^2)\), \(U=\mathbb C\), coordinate unit vectors \(e_{n,0},e_{n,1}\), and put
\[
 q_n=n^2,\qquad \delta_n=e^{-c q_n},\qquad b_n=e^{-a q_n},
 \qquad \lambda_{n,0}=q_n,\quad \lambda_{n,1}=q_n+\delta_n.
\]
Define \(A=A^*\) by \(A e_{n,j}=-\lambda_{n,j}e_{n,j}\) on the usual maximal diagonal domain, and let \(Bu=u\sum_{n\ge1}b_n(e_{n,0}+e_{n,1})\). Thus \(B\) is bounded and admissible, because \(\sum_n b_n^2<\infty\) and \(e^{tA}\) is a contraction. The diagonal generator has simple positive eigenvalues for \(-A^*\) in the indicated order, \(\sum_{n,j}1/\lambda_{n,j}<\infty\), and normalized eigenvectors forming an orthonormal basis. Their observation size is \(b_n\) for each of the two coordinates. In particular the subexponential lower bound (1.10) of the narrower Theorem 1.3 fails.

## The exact quantitative Hautus time

The inequality to test, with \(s=\operatorname{Re}z>0\), is
\[
 \|v\|^2
 \le C_\tau e^{2\tau s}
 \left(s^{-2}\|(A+z)v\|^2+s^{-1}|B^*v|^2\right).
\]
At \(z=q_n\), the test \(v=e_{n,0}\) requires \(1\le C_\tau e^{2(\tau-a)q_n}/q_n\). At the same \(z\), \(v=e_{n,0}-e_{n,1}\) gives \(B^*v=0\) and requires \(2\le C_\tau e^{2(\tau-c)q_n}/q_n^2\). Thus any admissible \(\tau\) is greater than \(\max(a,c)\).

Conversely, let \(r_z=(A+z)v\), \(y=B^*v\). If \(z\) has distance at least \(1/4\) from every \(\lambda_{n,j}\), then \(\|v\|\le4\|r_z\|\). Otherwise pick the pair \(n\) containing a point at distance less than \(1/4\) from \(z\). The other pairs are at distance at least \(1\) from \(z\), since the interpair spectral distance is greater than \(2\). Writing \(v=v_I+v_O\) for its part on this pair and its complement, one obtains \(\|v_O\|\le\|r_z\|\).

At least one \(j\in\{0,1\}\) satisfies \(|z-\lambda_{n,j}|\ge\delta_n/2\), so \(|v_{n,j}|\le 2\delta_n^{-1}\|r_z\|\). The sum of both coordinates of \(v_I\) equals \(b_n^{-1}(y-B^*v_O)\). Bounding the two coordinates by the known coordinate and this sum yields
\[
 \|v\|\le C\big[b_n^{-1}|y|+
 (1+b_n^{-1}+\delta_n^{-1})\|r_z\|\big]
 \le C' e^{\max(a,c)q_n}(|y|+\|r_z\|).
\]
The subtraction \(y-B^*v_O\) accounts for cancellation from all other pairs under the single scalar observation. Here \(|q_n-s|\le 5/4\). For any \(\tau>\max(a,c)\), the factors \(\sqrt s\) and \(s\) needed to divide \(|y|\) and \(\|r_z\|\) by the original powers of \(s\) are absorbed by \(e^{(\tau-\max(a,c))s}\). In the far case the same follows from boundedness of \(s e^{-\tau s}\). Squaring proves the original inequality for all complex \(z\) with \(s>0\), so \(T^*=\max(a,c)\).

## The condensation index

Write \(E(z)=\prod_{m\ge1,\ u=0,1}(1-z^2/\lambda_{m,u}^2)\), as in the source. At \(z=\lambda_{n,j}\), the derivative equals \(-2/z\) times the product over all other factors. The factor for the other member of pair \(n\) has absolute size comparable to \(\delta_n/q_n\), with fixed constants for large \(n\). The remaining factors contribute \(O(n\log n)\) to the logarithm of its magnitude:

- For \(m\le2n,\ m\ne n\), use \(|z-\lambda_{m,u}|\ge2\) and \(|1-z^2/\lambda_{m,u}^2|=|z-\lambda_{m,u}|(z+\lambda_{m,u})/\lambda_{m,u}^2\). These factors lie between \(C_1 n^{-2}\) and \(C_2 n^4\), and there are \(O(n)\) of them.
- For \(m>2n\), \(z^2/\lambda_{m,u}^2\le4 n^4/m^4<1/4\), so the sum of the absolute logarithms is \(O(n^4\sum_{m>2n}m^{-4})=O(n)\).

Consequently \(-\log|E'(\lambda_{n,j})|=c q_n+O(n\log n)\). Since \(\lambda_{n,j}/q_n\to1\), this gives the finite positive index \(\operatorname{c}(\Lambda)=c\).

## The actual time and endpoint

The dual observability test for time \(T\) is \(\|e^{TA}v\|^2\le C_T\int_0^T|B^*e^{tA}v|^2\,dt\). For \(v=e_{n,0}-e_{n,1}\),
\[
\|e^{TA}v\|^2\ge e^{-2q_nT},\qquad
|B^*e^{tA}v|=b_n e^{-q_n t}(1-e^{-\delta_n t})
\le b_n\delta_n t e^{-q_n t}.
\]
Thus the observation integral is at most \(b_n^2\delta_n^2/(4q_n^3)\), by extending the time integral to \([0,\infty)\). If \(T\le a+c\), the ratio of observation to terminal mass is at most \((4q_n^3)^{-1}e^{-2(a+c-T)q_n}\to0\), excluding null controllability including at \(T=a+c\).

For \(a\ge c\), the upper bound of the source's Theorem 1.4 now gives null control for \(T>a+c\). For general \(a,c>0\) the same upper bound on the true threshold follows from their scalar simple-spectrum moment argument in §1.4 and the biorthogonality estimate of Proposition 1.1, used as Eq. (3.4) in §3.2. For each \(T>0\) and \(\epsilon>0\) there are time kernels dual to \(e^{-\lambda_{n,j}t}\) in \(L^2(0,T)\) with norms at most \(C_{T,\epsilon}e^{(c+\epsilon)\lambda_{n,j}}\). For the null moment equations the coefficients prescribed by \(v_0\in H\) are its coordinates multiplied by \(e^{-T\lambda_{n,j}}/b_n\) and with a minus sign, after reversing the control time. Multiplying these coefficients by the biorthogonal kernels and summing converges absolutely in \(L^2(0,T)\) by Cauchy–Schwarz and the quadratic growth of \(\lambda_{n,j}\) whenever \(T>a+c\), taking \(\epsilon<T-a-c\) and using \(b_n^{-1}\le e^{a\lambda_{n,j}}\). Pairing the series with each time exponential gives all exact null moments, so the terminal state is zero by completeness.

The difference between the two tests already occurs within one pair. An instantaneous residual measures the split \(\delta_n\) and an observation measures \(b_n\). The nearly cancelling time signal is governed by their product \(b_n\delta_n\).

## Relation to prior results

The original §3.3.1 has a two-point condensation example with observations of order one. Section 3.3.3 describes a pointwise cascade where both effects can occur and gives the actual minimal time in terms of observation and condensation, leaving the comparison with \(T^*\) open. The [scalar block moment method of Benabdallah–Boyer–Morancey (2020)](https://doi.org/10.5802/ahl.45) and [its vector version (2023)](https://doi.org/10.5802/crmath.487) provide related control-time machinery. The exact new comparison here is the elementary uniform estimate for the quantitative Hautus test on the same bounded-control example and its strict gap to the actual null-control time. The source's §4.3 discusses a different Duyckaerts–Miller counterexample that fails the summability condition on this problem's spectrum. Targeted searches did not identify the present same-contract finite, positive time separation.
