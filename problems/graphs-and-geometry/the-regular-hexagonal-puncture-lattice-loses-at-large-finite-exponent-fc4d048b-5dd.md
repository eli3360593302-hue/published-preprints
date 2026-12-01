# The regular hexagonal puncture lattice loses at large finite exponent

**Independently checked answer**

## Original problem

For every q>2, let X be the discrete periodic set of centers of the regular hexagons in a planar regular hexagonal tessellation, and set Omega=R^2\X. For an open set U subset R^2 with lambda_q(U)>0, let lambda_q(U) be its first Dirichlet q-Laplacian eigenvalue (for unbounded U, lambda_q(U)=inf{lambda_q(A): A subset U, A bounded}), let rho(U) be its inradius, and define F_{infinity,q}(U)=1/(rho(U) lambda_q(U)^(1/q)) and M(infinity,q)=sup{F_{infinity,q}(U): U subset R^2 open, lambda_q(U)>0}. Does Omega attain this supremum, i.e. is F_{infinity,q}(Omega)=M(infinity,q)?

[Section 6.1, Questions for M_{p,q}](https://arxiv.org/abs/2510.08032v1)

## Result

Let $q\ge3$ and let $a$ be a point of the complement, so a test function extended by zero satisfies $u(a)=0$. Take $x\ne a$ at distance $r=|x-a|$. Translate and rotate so $a=0$ and $x=(r,0)$, put $h_0=r/(2\sqrt q)$, and join $0$ to $x$ by the broken line through $(r/2,h)$ for $-h_0<h<h_0$. In time $t\in[0,1]$ it is

$$
\gamma_h(t)=(rt,\,2\min(t,1-t)\,h).
$$

Its speed is at most $v_q=r\sqrt{1+q^{-1}}$ a.e. The image lies in the closed disk $B(0,r)$ by convexity of this disk and the lengths of the three vertices. The absolute Jacobian of the map $(t,h)\mapsto\gamma_h(t)$ is $J=2r\min(t,1-t)$, with injectivity on the open rectangle. Average the fundamental-theorem-of-calculus inequality in $h$ and apply Hölder on that rectangle using $J$:

$$
|u(x)|^q\le
 \frac{v_q^q}{(2h_0)^q}
 \left(\iint |\nabla u(\gamma_h(t))|^q J\,dt\,dh\right)
 \left(\iint J^{-1/(q-1)}\,dt\,dh\right)^{q-1}.
$$

The first factor in parentheses is at most $\int_{B(a,r)}|\nabla u|^q$, and the second integral equals
$2h_0r^{-1/(q-1)}(q-1)/(q-2)$. Thus

$$
|u(x)|^q \le 27\sqrt{q}\,r^{q-2}\int_{B(a,r)}|\nabla u(y)|^qdy. \tag{1}
$$

Indeed the coefficient apart from $\sqrt q\,r^{q-2}$ is
$(1+q^{-1})^{q/2}((q-1)/(q-2))^{q-1}\le e^{1/2+2}<27$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
