# zeros of the fractional Schrödinger terminal determinant

**Independently checked answer**

## Original problem

Prove or disprove: for every α∈(1,2) and t>0, ψ_α(t)≠0.

E_{α,β} Mittag-Leffler function; known: ψ_α(t)≠0 for t large, so at most finitely many zeros; zeros of ψ_α are exactly the final times T for which the backward problem fails to be uniquely solvable.

[Section 5, Conclusion and open problems](https://arxiv.org/abs/2510.03600v1)

## Result

Chorfi, Et-tahri, Maniar and Yamamoto, [arXiv:2510.03600v1 §5, Conjecture 2, original determinant (4.14)](https://arxiv.org/html/2510.03600v1#S5), conjecture that

$$
\psi_a(t)=E_{a,1}(i^{-a}t)^2-i^{-a}t E_{a,2}(i^{-a}t)E_{a,a}(i^{-a}t)
$$

has no zero for $1<a<2,\ t>0$. Powers use $i^{-a}=\exp(-i\pi a/2)$, the convention of the original ray. We prove there are zeros $(a_m,t_m)$ for all sufficiently large integers $m$, with $a_m\to 2^-$. Write $r_m=t_m^{1/a_m}$ and $R_m=(2m+1)\pi$. They satisfy

$$
r_m=R_m+\frac{\pi}{2}+o(1),\qquad
(2-a_m)R_m=\frac{4}{\pi}\log R_m+O(\log\log R_m).
$$

Only existence is needed to refute the original conjecture. In the original backward problem, one may take a positive discrete spectrum with eigenvalue 1, e.g. the Dirichlet Laplacian on $(0,\pi)$, and terminal time $T=r_m$. The terminal data matrix on that mode has this determinant and consequently has a nontrivial kernel.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
