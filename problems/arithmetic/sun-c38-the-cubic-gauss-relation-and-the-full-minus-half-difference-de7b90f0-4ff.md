# Sun C38: the cubic Gauss relation and the full-minus-half difference

**Partial progress**

## Original problem

Use W_k=(42k+5) binom(2k,k)^3/4096^k and K_k=11H^(3)_(2k)-(43/32)H^(3)_k. (110) Sum W_k K_k/11=555 zeta(3)/(77 pi)-32 G/11. For every prime p>7, (111) Sum_{k=0}^{(p-1)/2} W_k K_k ≡ -16 E_(p-3) mod p, and (112) Sum_{k=0}^{p-1} W_k K_k ≡ -27 E_(p-3) mod p.

Both finite statements quantify every prime p>7; the unweighted VHM K.2 p>3 is a prior that does not include weights. Preserve the harmonic coefficient 43/32 and the factor 11.

[ArXiv:2210.07238v9 p.25 C38 (110)-(112).](https://arxiv.org/pdf/2210.07238v9#page=25)

## Result

One reason the same three-centre Gauss direction cannot immediately pay (B) is explicit. For general shifted Gauss variables $x,y,z$ and additional difference $d$, put $\ell=x+y+z$. The six upper shifts are $\ell/2-u\pm d$ for $u=x,y,z$. Write $D_r=\sum_{u=x,y,z}u^r$, $S_r=\sum_{\mathrm{six}\,v}v^r$. Then $S_1=D_1=\ell,\ S_2=2D_2-\ell^2/2+6d^2$, and

$$
S_3=-2D_3+2\ell D_2+\tfrac12\ell S_2-\tfrac12\ell^3 .
$$

Thus a linear functional on cubic coefficients that kills all three product terms $\ell D_2,\ell S_2,\ell^3$ leaves only $S_3=-2D_3$. This explains the specific single pure cubic direction in the logarithmic core of this carrier. It leaves open other carriers and cancellations after summation. Numerically (B) holds in the companion's tested cases. This observation does not supply the second independent half relation.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
