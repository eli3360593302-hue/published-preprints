# The calibrated weighted-shift tail condition is not necessary

[Research question card](../../../problems/open-systems/the-calibrated-weighted-shift-tail-condition-is-not-necessary-7f22aea1-332.md)

## Original problem

For a general weighted backward shift B_w on ℓ^p(N) that is ρ-frequently hypercyclic, must Σ_{j≥1} α_{i+u_{j+k}−u_k}^p converge uniformly in k for each i?

1≤p<∞; valid positive bounded weights (moduli for the norm) and α_n=(w₁⋯w_n)⁻¹, u_k=⌊ρ⁻¹(k)⌋; ρ strictly increasing unbounded 1-Lipschitz concave with ρ(t)/t nonincreasing. Density denominator ρ(N) and natural ordering.

[Carroll–Gilmore §4 after Eq.(4.2), original Eq.(4.1)](https://arxiv.org/abs/2606.10943v1)

## Result

No, even for logarithmic calibration. For every $1\le p<\infty$, a single explicit weight sequence gives $\rho$-frequent hypercyclicity while a fixed row of (4.1) has every term equal to $1$.

## Proof and verification

**Original task.** Carroll–Gilmore, [arXiv:2606.10943v1 §4, paragraph after the ordinary-density comparison preceding Theorem 4.2](https://arxiv.org/html/2606.10943v1#S4), ask whether their sufficient condition (4.1) is necessary for a bounded positive weighted backward shift on \(\ell^p(\mathbb N)\) to be \(\rho\)-frequently hypercyclic. Their Theorem 4.2 treats the special restriction \(w_n\ge1\). For ordinary frequent hypercyclicity, Bayart–Ruzsa prove the corresponding necessary summability. Targeted original/author, weighted difference-set, and GitHub/Lean checks located no counterexample for the full calibration question; Gupta–Mundayadan's related sufficient condition uses the centered polynomial samples. Here the logarithmic calibration permits a different geometric sample with the same density scale.

**Scope.** No, even for logarithmic calibration. For every \(1\le p<\infty\), a single explicit weight sequence gives \(\rho\)-frequent hypercyclicity while a fixed row of (4.1) has every term equal to \(1\).

Set \(\rho(t)=\log_4(1+t)\) for \(t\ge0\). It is continuous, strictly increasing, concave, unbounded, and \(1\)-Lipschitz; \(\rho(0)=0\) and concavity give that \(\rho(t)/t\) is nonincreasing. Its integer samples in the source are \(u_k=\lfloor\rho^{-1}(k)\rfloor=4^k-1\).

Let \(\alpha_0=1\). For \(n\ge1\), choose the integer \(r\ge0\) with \(4^r\le n<4^{r+1}\), and set
\[
\alpha_n=2^{-(n-4^r)},\qquad w_n=\alpha_{n-1}/\alpha_n.
\]
Thus \(0<w_n\le2\), including \(w_1=1\); between resets the weight is \(2\) and at a reset the ratio is at most \(1\). The products telescope to \(\alpha_n^{-1}\) as required. Choose \(i=4,\ k=1\) in (4.1). For every \(j\ge1\), \(i+u_{j+k}-u_k=4^{j+1}\), so \(\alpha_{i+u_{j+k}-u_k}^p=1\). The row diverges.

To prove the shift is \(\rho\)-frequently hypercyclic, use instead the times \(v_k=2\cdot4^k\), \(k\ge0\). On finitely supported sequences let \(F e_i=w_{i+1}^{-1}e_{i+1}\). Then \(B_wF=I\) on this dense domain and
\[
 F^d e_i=\frac{\alpha_{i+d}}{\alpha_i}\,e_{i+d}.
\]
For \(\ell>k\ge0\),
\[
 \tfrac32\,4^\ell\le v_\ell-v_k<2\cdot4^\ell .
\]
For every fixed \(i\ge0\) and all sufficiently large \(\ell\) (independently of \(k\)), both \(i+v_\ell-v_k\) and \(i+v_\ell\) belong to \([4^\ell,4^{\ell+1})\). Their \(\alpha\)-values are therefore at most \(2^{-4^\ell/2}\).

Apply the usual Frequent Universality Criterion, reproduced as Theorem A in the source, to the sequence \(T_k=B_w^{v_k}\), with right inverses \(S_k=F^{v_k}\) on finitely supported sequences. The identity \(T_kS_k=I\) holds there. The series \(\sum_k S_k y\) converges absolutely by the preceding bound and finite support. For \(j\ge1\), \(T_kS_{k+j}=F^{v_{k+j}-v_k}\); on any fixed finitely supported \(y\) the summable bound for large \(j\) is uniform in \(k\), since \(\ell=k+j\ge j\), and gives uniformly unconditional tails. For \(1\le j\le k\), \(T_kS_{k-j}=B_w^{v_k-v_{k-j}}\). Here \(v_k-v_{k-j}\ge2(4^j-1)\), so the term is zero uniformly in \(k\) for all sufficiently large \(j\) once \(y\) is fixed. This verifies all four conditions.

There is thus \(x\in\ell^p\) such that for every nonempty open \(U\) the set of sample indices \(\{k\ge1:B_w^{v_k}x\in U\}\) has positive lower natural density. Since \(1+2\cdot4^k\le4^{k+1}\), \(\rho(v_k)\le k+1\). Consequently, all sample indices \(k\le\lfloor\rho(N)-1\rfloor\) give time \(v_k\le N\). Positive lower natural density of the sample-index returns implies positive lower \(\rho\)-density of the actual-time returns after division by \(\rho(N)\). This is exactly the source definition and completes the counterexample.
