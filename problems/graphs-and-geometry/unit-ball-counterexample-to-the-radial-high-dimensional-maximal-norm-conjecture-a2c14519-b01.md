# Unit-ball counterexample to the radial high-dimensional maximal-norm conjecture

**Independently checked answer**

## Original problem

For each fixed 1<p<∞, do the radial-input Lᵖ norms of the maximal heat, centered ball and spherical means each tend to one as d→∞, along with lim_d sup_{K radial log-concave}||M_K||_{p,rad}?

K is a radial log-concave probability density on Rᵈ with M_K f=sup_{t>0}|K_t*f|; norm tests all radial Lᵖ inputs, including d-dependent sequences. Spherical surface measure is a separate operator.

[Ciccone–Wróbel v1 Question (1.27), §§1.2,7](https://arxiv.org/abs/2607.06041v1)

## Result

For every $1<p<\infty$, put $f_d=1_{\{|x|<1\}}$ and let $\Phi$ denote the standard normal distribution function. Each of the heat, centered-ball, and spherical maximal operators $M_d$ has

$$
\lim_{d\to\infty}\frac{\|M_df_d\|_p^p}{\|f_d\|_p^p}
 =1+\int_0^\infty e^u\,\Phi(-\sqrt{2u})^p\,du>1.
\tag{A}
$$

The same holds if the left side uses $\sup_K\|M_Kf_d\|_p^p$ over the original radial log-concave densities. Every operator-norm clause in (1.27) is therefore false, with a uniform positive gap from one for each fixed $p$. The exact value in (A) is the ratio for this sequence of test inputs.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
