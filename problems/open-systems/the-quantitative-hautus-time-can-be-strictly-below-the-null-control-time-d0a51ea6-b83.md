# The quantitative Hautus time can be strictly below the null-control time

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-quantitative-hautus-time-can-be-strictly-below-the-null-control-time-d0a51ea6-b83.md)

**Independently checked answer**

## Original problem

Let H and U be complex Hilbert spaces, with U separable. Let A generate a C_0-semigroup on H, and let B:U→D(A^*)' be an admissible control operator, meaning that for every T>0 there is K_T>0 such that ∫_0^T ‖B^*e^{tA^*}v‖_U^2 dt≤K_T‖v‖_H^2 for all v∈D(A^*). Consider y'(t)=Ay(t)+Bu(t), y(0)=y_0∈H, with u∈L^2(0,T;U); null controllability in time T means that every y_0 can be driven to y(T)=0. Assume that -A^* has distinct eigenvalues (λ_k)_{k≥1}, ordered by nondecreasing modulus and, at equal modulus, increasing argument, such that Re λ_k≥δ|λ_k| for some δ>0 and all k≥1, and ∑_{k≥1}|λ_k|^{-1}<∞. Assume their geometric multiplicities r_k are uniformly bounded and that the associated normalized eigenvectors φ_{k,j}, 1≤j≤r_k, have dense span in H. Define T^* as the infimum of T>0 for which some C_T>0 satisfies ‖v‖_H^2≤C_T e^{2T Re λ}(‖(A^*+λ)v‖_H^2/(Re λ)^2+‖B^*v‖_U^2/Re λ) for every v∈D(A^*) and every λ∈C with Re λ>0. Set E(z)=∏_{k≥1}(1−z^2/λ_k^2) and c(Λ)=limsup_{k→∞}[−log|E'(λ_k)|]/Re λ_k. When 0<T^*<∞ and 0<c(Λ)<∞, the known minimal null control time lies in [T^*,T^*+c(Λ)]. Must it equal T^*, including when weak observation of eigenvectors and spectral condensation occur together?

[Section 1.1](https://arxiv.org/abs/2401.17051)

## Result

The quantitative Hautus time can be strictly below the null-control time.

A bounded scalar control on a self-adjoint negative diagonal generator with positive simple normally ordered spectrum, complete orthonormal eigenvectors, and finite positive exponential condensation. For any $a,c>0$, the example has $T^*=\max(a,c)$, $\operatorname{c}(\Lambda)=c$, and actual null controllability exactly for $T>a+c$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
