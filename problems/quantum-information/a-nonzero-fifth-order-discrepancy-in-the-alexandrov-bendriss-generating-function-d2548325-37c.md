# A nonzero fifth-order discrepancy in the Alexandrov–Bendriss generating function

**Independently checked answer**

## Original problem

In Setup 1, let \Gamma be an even-dimensional charge lattice with integer skew pairing \langle\cdot,\cdot\rangle, BPS indices \Omega(\gamma)=\Omega(-\gamma), central charges Z_\gamma, quadratic refinement \sigma_\gamma, and mutually local charges on each active BPS ray \ell_\gamma=\{t\in\mathbb P^1:Z_\gamma/t\in i\mathbb R^-\}. Let \bar\Omega(\gamma)=\sum_{d\mid\gamma}d^{-2}\Omega(\gamma/d), \mathcal I_i=\sum_{\gamma_i\in\Gamma\setminus\{0\}}\sigma_{\gamma_i}\bar\Omega(\gamma_i)(2\pi i)^{-1}\int_{\ell_{\gamma_i}}dt_i/t_i^2, \mathcal K_{ij}=t_it_j/(t_j-t_i), \gamma_{ij}=\langle\gamma_i,\gamma_j\rangle, and \mathcal X_i=\mathcal X_{\gamma_i}(t_i), where \mathcal X_\gamma are the classical Darboux coordinates. If \mathcal H(t_0) is the unrefined generating function defined by \mathcal X_\gamma=e^{-\{\mathcal H,\cdot\}}\mathcal X^{\rm sf}_\gamma, prove, as a formal series in the rational BPS indices, that \mathcal H(t_0)=\mathcal I_1\mathcal K_{01}\mathcal X_1-\sum_{n=2}^{\infty}[n(n-1)]^{-1}(\prod_{k=1}^n\mathcal I_k\mathcal K_{k-1,k}\mathcal X_k)(\sum_{\sigma\in S_n^{(+)}}\prod_{k=2}^n\gamma_{\sigma(k-1)\sigma(k)}), where, for every integer n\ge2, S_n^{(+)} consists exactly of permutations \sigma of \{1,\ldots,n\} satisfying \sigma(\lfloor n/2\rfloor)<\sigma(\lceil n/2+1\rceil).

As in Section 4, Conjecture 1, of arXiv:2507.16908v2 (2 Nov 2025); restated as Conjecture 1 in the thesis arXiv:2511.01038, Section VI.3.

[Section 4, Adjoint representation and generating functions](https://arxiv.org/abs/2507.16908)

## Result

**Conclusion.** Conjecture 1, Eq. (4.7) in §4 of Alexandrov–Bendriss, is false in its original Setup 1, even for spin-zero indices of only five primitive charge pairs. At the total charge of the five positive generators and perturbative degree five, the true generating function minus (4.7) equals a nonzero product. Its coefficient relative to the five elementary ray integrals is exactly −1/30.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
