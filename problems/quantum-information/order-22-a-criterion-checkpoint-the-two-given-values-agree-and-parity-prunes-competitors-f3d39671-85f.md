# Order-22 A-criterion checkpoint: the two given values agree and parity prunes competitors

**Result with limited scope**

## Original problem

In the 22-run saturated two-level main-effects model with an intercept and k=21 factors (so X is a 22 by 22 model matrix with factor entries in {-1,1}), consider the design obtained by the Lin et al. construction and the distinct 22-run design with a different information matrix that are both known to be D-optimal when 2(22)-2=42 is not a sum of two squares. Does each of these two designs also minimize tr((X'X)^(-1)) over all such 22-run, 21-factor two-level main-effects designs, i.e. is each A-optimal?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 2.2, Run sizes that are two more than a multiple of four; quote: "However, it is unknown whether these designs are also A-optimal."](https://arxiv.org/abs/2409.13336)

## Result

A Schur complement bound pays for $C$ as well. If $S=A-CB^{-1}C^{\mathsf T}$, then $S^{-1}\succeq A^{-1}+A^{-1}CB^{-1}C^{\mathsf T}A^{-1}$, since for $0\preceq T\prec I$, $(I-T)^{-1}\succeq I+T$. There is the symmetric inequality for the other diagonal block of the inverse. The two trace corrections are at least $\|C\|_F^2/(b_m(e)^2 b_\ell(f))$ and the same expression exchanging the two block variables. A necessary condition to beat $53/50$ is therefore

$$
g_m(e)+g_\ell(f)+16 h\left[
 \frac1{b_m(e)^2 b_\ell(f)}+\frac1{b_m(e)b_\ell(f)^2}
 \right]<53/50. \tag{1}
$$

The zero-excess baseline forces $m\ge2$, since for $m=0,1$ it already exceeds $53/50$ even after ignoring $C$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
