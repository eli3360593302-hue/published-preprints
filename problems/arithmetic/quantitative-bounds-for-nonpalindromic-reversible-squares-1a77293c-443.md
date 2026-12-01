# Quantitative bounds for nonpalindromic reversible squares

**Partial progress**

## Original problem

Determine the asymptotic counting behavior of distinct nonpalindromic decimal squares ≤X whose reversal is also a square. The source separately asks infinitude.

Positive decimal squares, exclude palindromes; examples 144 and 169. The verified explicit family already has preserved digit count. State explicitly whether leading-zero reversal is allowed for any counting result.

[OWR 51/2025 printed p.2757, Brandes (2); OpenFrontiers source mfo-number-theory entry and OEIS A035090](https://publications.mfo.de/bitstream/handle/mfo/4400/OWR_2025_51.pdf?sequence=1#page=57)

## Result

Let $R(X)$ count the positive nonpalindromic decimal squares at most $X$ that remain squares when reversed, excluding terminal zeroes in the original as in the cited OEIS source. For each $\varepsilon>0$, for all sufficiently large $X$,

$$
R(X)\ge \exp\bigl((\log 3/\sqrt2-\varepsilon)\sqrt{\log_{10}X}\bigr),
 \qquad R(X)=o(\sqrt X).
$$

For each fixed squarefree $M>1$ relatively prime to 990, the upper bound includes a finite sieve estimate

$$
R(X)\le \Big(\prod_{p\mid M}\frac{p+1}{2p}\Big)\sqrt X
             +O_M(X^{1/2-\delta_M}),\qquad \delta_M>0.
$$

The upper bounds hold even if palindromes and trimmed leading zeroes after reversal are allowed. The lower bound always uses same-length reversals and nonpalindromic squares.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
