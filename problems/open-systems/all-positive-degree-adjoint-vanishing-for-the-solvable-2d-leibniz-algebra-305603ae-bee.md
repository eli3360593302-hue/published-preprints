# All-positive-degree adjoint vanishing for the solvable 2D Leibniz algebra

[Read the full proof](../../proof-notes/2026-12-01/open-systems/all-positive-degree-adjoint-vanishing-for-the-solvable-2d-leibniz-algebra-305603ae-bee.md)

**Independently checked answer**

## Original problem

Is HL^n(A,A_ad) = 0 for every n>=1?

[Section 4](https://arxiv.org/abs/2304.03116)

## Result

Assign weight $k$ to the $h$ coefficient on a word with $k$ letters $e$, and weight $k-1$ to the $e$ coefficient on that word. This is an integer decomposition of the actual differential even in finite characteristic. The right action just calculated respects it. In weight $k\ge0$ the complex fits into

$$
0\longrightarrow C_e(k+1)\longrightarrow C^\bullet_{\mathrm{weight}\ k}(A,A_{\rm ad})
\longrightarrow C_h(k)\longrightarrow0.
$$

Both ends are acyclic if $k\ge1$. For $k=0$, $C_h(0)$ has one basis coefficient on $h^n$ in every degree $n\ge0$, with zero differential. The connecting map $H^n(C_h(0))\to H^{n+1}(C_e(1))$ sends this basis to $(-1)^{n+1}$ times the coefficient on $h^n e$, by the right action. This is an isomorphism in every degree, so weight zero has no cohomology. Weight $-1$ is $C_e(0)$, giving the claimed degree-zero class and nothing further. There are no other weights. This proves the original all-positive-degree assertion. Exact finite-rank spot checks of the defining differential in characteristics $2,3,5,101$ for degrees 1–8 agreed; the proof is the unit-gap and connecting-map calculation.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
