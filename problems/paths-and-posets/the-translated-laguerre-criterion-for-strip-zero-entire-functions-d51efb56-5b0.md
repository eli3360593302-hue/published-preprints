# The translated Laguerre criterion for strip-zero entire functions

**Independently checked answer**

## Original problem

For f∈S(A), does strict positivity of the Laguerre expression for every real imaginary-translate symmetrization force all zeros real?

Real entire f, strip zeros, genus-at-most-one product times exp(−az²+bz), a≥0. For every μ,x∈R, g=f(x+iμ)+f(x−iμ) and (g′)²−gg″>0.

[Csordas–Escassut Conj.3.5 and Definitions 1.1–1.2](https://github.com/MColbrook/AIM/blob/b2ec0fac559f532fc0ed04fce81deea0ce07c68b/problems/694-does-a-strict-laguerre-inequality-for-every-imaginary-translate-force-real-zeros.md)

## Result

The translated Laguerre criterion for strip-zero entire functions.

**Result.** Let $f$ be a nonzero real entire function

$$
f(z)=C e^{-az^2+bz}z^m\prod_k E_1(z/\rho_k),
 \qquad E_1(w)=(1-w)e^w,\quad
 a\ge0,\quad b\in\mathbb R,\quad m\ge0,
$$

with $\rho_k\ne0$, $|\Im\rho_k|\le A<\infty$ and $\sum_k |\rho_k|^{-2}<\infty$, with multiplicity. Write $f_\mu(x)=f(x+i\mu)+f(x-i\mu)$. If

$$
(f_\mu'(x))^2 - f_\mu(x)f_\mu''(x)>0
 \quad (x\in\mathbb R,\;\mu\in\mathbb R\setminus\{0\}),
$$

then $f$ has only real zeros, so $f$ is in the Laguerre–Pólya class. The proof uses only that each real zero of $f_\mu$, $\mu>0$, is simple.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
