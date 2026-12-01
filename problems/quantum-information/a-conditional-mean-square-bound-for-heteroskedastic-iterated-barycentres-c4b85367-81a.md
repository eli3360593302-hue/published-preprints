# A conditional mean-square bound for heteroskedastic iterated barycentres

**Source-version scope under review**

## Original problem

In a CAT(κ) space, κ>0, with independent (not identically distributed) X_i supported in a convex domain C of radius (1/2)(D_κ/2−ε), sharing barycenter b*, does the inductive barycenter with t_k=2/(α(ε,κ)k+2) satisfy E d²(b̃_n,b*) ≲ σ̄_n²/(α² n) as in the i.i.d. Theorem 5?

[Brunel–Serres, arXiv v3, §4.2, Open Question 3, heteroskedastic iterates after Theorem 6](https://arxiv.org/html/2502.14069v3#S4.SS2)

## Result

Let independent $X_1,\ldots,X_n$ share a population barycentre $b$ in a positive-curvature $\mathrm{CAT}(\kappa)$ domain contained in a ball of radius $(\pi/(2\sqrt\kappa)-\varepsilon)/2$. Use the geodesic update $S_1=X_1$, $S_k=[S_{k-1},X_k]_{t_k}$ with $t_k=2/(\alpha k+2)$ and the curvature parameter $\alpha$ of the source. Under the product-measurability conditions needed to substitute the actual independent marginals into the one-step estimate, the argument gives

$$
\mathbb E[d(S_n,b)^2]\le16e^3\,202^2\,\bar\sigma_n^2/(\alpha^2n),
$$

where $\bar\sigma_n^2=n^{-1}\sum_j\mathbb E[d(X_j,b)^2]$. The required measurability and substitution for general nonseparable spaces remain unresolved.

Evidence · Author result awaiting independent confirmation.

Borel measurability and product-measure substitution for nonseparable CAT(k) values remain.

[Browse topics](../README.md)
