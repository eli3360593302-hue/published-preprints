# Even rational oscillator extensions are reduced two-family Laguerre Wronskians

**Independently checked answer**

## Original problem

For every complex beta and monic even polynomial P of positive degree with P(0) nonzero, suppose all local solutions to (-D_x^2 + x² + (beta²-1/4)/x² - 2 D_x² log P(x)) ψ = E ψ have trivial monodromy around every root of P for every complex E. Must P(x)=Phi_(lambda,mu)^(beta)(x²) for partitions lambda,mu? For padding r>=length(lambda), s>=length(mu), b=beta-r+s, m=lambda+(r-1,...,0), n=mu+(s-1,...,0), Phi is the source's monic normalization (with polynomial continuation in exceptional parameters where needed) of the Wronskian of e^(-x²/2)x^(1/2+b)Lhat_m^(b)(x²) and e^(-x²/2)x^(1/2-b)Lhat_n^(-b)(x²), after removing the exponential and x powers of (2.9). The P(ix)=P(x) restriction in particular gives the BLZ class.

Complex beta. Even rational extension, positive degree, finite roots away from 0, potentially repeated roots and trivial local monodromy for all E. No triviality assumed at zero. Reduced case P(0) nonzero is required. Do not restrict to real potentials, simple zeros, orthogonal polynomials on a real interval or noninteger beta.

[Conj.5.14 p.22, Defs.5.1/5.10, Eqs. (2.2), (2.7)–(2.10), (2.18), (5.1)–(5.2); Thm5.12(IV),(VI)](https://arxiv.org/pdf/2605.24563v3)

## Result

Set

$$
H_{b,c}=-\partial_x^2+x^2+(b^2-\tfrac14)x^{-2}+c,\qquad
H=H_{\beta,0}-2(\log P(x))''.
$$

Let $P$ satisfy the source hypotheses. We prove $P(x)=\Phi_{\lambda,\mu}^{(\beta)}(x^2)$ for a reduced triple. Derivatives of logarithms throughout are independent of branch.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
