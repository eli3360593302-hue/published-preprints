# Sun C64: a rational logarithmic period and a prime-three counterexample

**Independently checked answer**

## Original problem

Use w_k=binom(2k,k)^3 binom(4k,2k) binom(8k,4k)/(2^18 7^4)^k and H(k)=4H_{8k}-2H_{4k}+H_{2k}-3H_k. Infinite weighted sum over k>=0 of w_k((1920k²+304k+15)H(k)+1920k+152) is 56sqrt(7)/pi²*(9log 2+2log 7). For each odd prime p !=7, truncate at p−1; it equals (7/p)(152p+15p² Q/2−15p³Q²/4) mod p⁴ where Q=q_p(2^18 7^4).

Real k>=0; finite all odd p except 7, full p−1 cutoff; harmonic denominators assessed after weighting.

[arXiv:2210.07238v9 C64 (176),(177)](https://arxiv.org/html/2210.07238v9#S4)

## Result

Theorem 6.4 of Yang–Zhang states in $H^4(X_B,\mathbb C)$ that

$$
[P(\theta)\Omega_{t_0}]=56\sqrt{-7}(2\pi i)^2\,\Xi_{-1}.
$$

The class $\Xi_{-1}$ is rational: the cycle class starts in rational cohomology and both character projectors onto $\chi_0$ and the $-1$ eigenvalue of $\rho$ have rational coefficients. Their compact cycle $\gamma$ lies in $X_B$ and satisfies

$$
\int_\gamma P(\theta)\Omega_{t_0}=\pi(2\pi i)^3 P(\theta)F(z_0,0)\ne0
$$

by Lemma 2.3 and Theorem 1.1. Therefore the ratio of this period with $\int_{\Gamma_{t_0}}P(\theta)\Omega_{t_0}$ as numerator is rational. By (4)–(5) that ratio is

$$
\frac{2}{2\pi i}\,
 \frac{P(\theta)\partial_a F(z_0,0)}{P(\theta)F(z_0,0)}.
$$

At $z_0>0$ both expressions involving $F$ are real, from the defining series with the real logarithm. A rational number that is purely imaginary vanishes. Hence $P(\theta)\partial_a F(z_0,0)=0$.

The real identity (176) holds in its full original form. The finite statement (177) is false as written, with exact counterexample $p=3$. The statement with $p=3$ excluded is a separate unresolved claim here.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
