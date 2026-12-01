# Fixed-kernel first variation at the Hilbert exponent for the imaginary-axis conjecture

**Partial progress**

## Original problem

For every 0<p<∞ the least K_p such that |f(iy)|^p≤K_p sinc(iπpy)‖f‖_p^p for all y≥0 and f∈PW^p equals C_p when p<2 and p/2 when p≥2.

sinc z=sin(z)/z with value 1 at 0. C_p is the exact best constant for evaluation at the origin. Bandwidth is π.

[Brevig–Chirre–Ortega-Cerdà–Seip, Conjecture 9.3 and equation (9.1) (journal p.662)](https://doi.org/10.1007/s11854-024-0338-z)

## Result

Fixed-kernel first variation at the Hilbert exponent for the imaginary-axis conjecture.

Let $f_y(z)=\mathrm{sinc}(\pi(z+iy))$ for $y\ge0$, where $\mathrm{sinc}(t)=\sin(t)/t$, and put

$$
R(p,y)=\frac{|f_y(iy)|^p}{\mathrm{sinc}(i\pi py)\int_{\mathbb R}|f_y(x)|^p\,dx},\qquad
 D(y)=\left.\partial_p\log R(p,y)\right|_{p=2}.
$$

Then $R(2,y)=1$, $D(y)$ is continuous and strictly increasing on $[0,\infty)$, and its supremum is $1/2$. Thus for each fixed $y>0$, $R(p,y)<p/2$ for $p>2$ sufficiently close to 2, and $R(p,y)<R(p,0)\le C_p$ for $p<2$ sufficiently close to 2.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
