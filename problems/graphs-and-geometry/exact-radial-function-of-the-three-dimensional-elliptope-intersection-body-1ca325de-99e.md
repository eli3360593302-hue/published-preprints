# Exact radial function of the three-dimensional elliptope intersection body

**Supplementary result**

## Original problem

Let E subset R^3 be the three-dimensional elliptope, identified with the off-diagonal coordinates (a,b,c) of the positive-semidefinite symmetric matrix [[1,a,b],[a,1,c],[b,c,1]]. Determine an explicit exact formula for the radial function of its intersection body IE: for every u in S^2, compute rho_{IE}(u) = vol_2(E intersect u^perp), where u^perp is the plane through the origin orthogonal to u and vol_2 denotes two-dimensional volume.

All unit real normals; usual orthonormal plane area of the positive semidefinite correlation elliptope. Degenerate boundary planes and zero coefficients included.

[VoR §5.1.1 immediately preceding Example 5.6; arXiv v1 same](https://arxiv.org/abs/2505.24352v1)

## Result

For $y=1-t\in[0,2]$, the clipped quadratic is

$$
1+\rho(1-y)-\lambda(1-y)^2
 =Q+(2\lambda-\rho)y-\lambda y^2=Q(1-Uy)(1-Vy).
$$

Indeed $U+V=(\rho-2\lambda)/Q$, $UV=-\lambda/Q$ and $U\ge0,\ V\le0$; the latter is also immediate from the given values if $\lambda=0$, when $U=\rho/(1+\rho),V=0$. The support up to endpoints of zero measure is $0<y<h$, because the second factor is positive and the first is positive below $1/U$ when $U>0$. Substitution $y=hs$ gives

$$
1-t^2=2hs(1-x_1s),\qquad
 1+\rho t-\lambda t^2=Q(1-x_2s)(1-x_3s),\qquad
 1+\rho t=(1+\rho)(1-x_4s).
$$

We have $x_1,x_2\in[0,1]$, $x_3\le0$, and $x_4\le2\rho/(1+\rho)\le1$. By the choice of $h$, $x_1=1$ or $x_2=1$. If $x_4=1$, then $\rho=1,\ h=2$; the quadratic at $y=2$ must be nonnegative, and its value $1-\rho-\lambda=-\lambda$ forces $\lambda=0$. In this case $x_1=x_2=x_4=1,\ x_3=0,\ \beta=1$. For all other parameters $\beta=3/2$ or $2$, as one or both of $x_1,x_2$ equal one. The tied lower roots therefore need no limiting computation.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
