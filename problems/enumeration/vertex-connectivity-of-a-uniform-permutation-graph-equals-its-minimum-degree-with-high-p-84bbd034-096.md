# Vertex connectivity of a uniform permutation graph equals its minimum degree with high probability

**Independently checked answer**

## Original problem

For a uniform random permutation π∈S_n and its inversion graph G_π, determine whether P(κ(G_π)=δ(G_π)) tends to one.

Uniform among all n! permutations; ordinary vertex connectivity with κ(K_n)=n−1 and disconnected κ=0; all n→∞.

[§6, Connectivity as a statistic, final paragraph immediately before Acknowledgements.](https://arxiv.org/html/2611.17237v1#S6.SS0.SSS0.Px3)

## Result

For a uniform permutation $\Pi_n$ of $[n]$, its inversion graph $G_n$ has

$$
\Pr\bigl(\kappa(G_n)<\delta(G_n)\bigr)
   =O\!\left(\frac{(\log n)^3}{n}\right).
$$

With the same error bound, every minimum vertex separator isolates a vertex of minimum degree. In particular, $\kappa(G_n)/\sqrt n$ converges in distribution to the Rayleigh law with tail $e^{-t^2}$ for $t\ge0$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
