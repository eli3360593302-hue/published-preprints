# exact exclusion of all competitors with radial modulus

**Partial progress**

## Original problem

For every n=m>=3 and a in (0,1), let t_a,r_a in (0,1) be the unique solution of t_a r_a+(1-t_a)r_a^{1-n}=a and t_a+(1-n)(1-t_a)r_a^{-n}=0, and define u_a:B_1\setminus{0}->R^n\setminus B_a by u_a(x)=w_a(|x|)x/|x|, where w_a(r)=a for 0<=r<=r_a and w_a(r)=t_a r+(1-t_a)r^{1-n} for r_a<r<=1. Is u_a a global Dirichlet-energy minimizer, namely does integral_{B_1}|Du_a|^2 dx <= integral_{B_1}|Dv|^2 dx for every v in W^{1,2}_{id}(B_1;R^n\setminus B_a), where W^{1,2}_{id}(B_1;R^n\setminus B_a) consists of W^{1,2} maps taking values in R^n\setminus B_a almost everywhere and having trace id on partial B_1? This is the obstacle-constrained analogue of the known minimality of u_1(x)=x/|x| among maps in W^{1,2}_{id}(B^n;S^{n-1}).

Obstacle analogue of the minimality of x/|x| among maps into S^{n-1} (Brezis-Coron-Lieb, Lin).

[Section 2.4, Remark 2.11](https://arxiv.org/abs/2407.21128)

## Result

Let $0<s_0<1$. For any $q\in W^{1,2}(B_1\setminus\overline{B}_{s_0};\mathbb S^{n-1})$ with outer trace $\omega=x/|x|$, let $f(r)$ be the shell energy surplus of $q$ relative to $\omega$ per unit radial length. It is integrable on $[s_0,1]$, and $F(s)=\int_s^1 f(r)\,dr$ is continuous. We show $F(s_0)\ge0$, with no condition on the inner trace. For the only inherited full-ball input, use classical minimality of $\omega$ with identity trace for sphere-valued maps, as proved by Lin and Coron–Gulliver. See [Coron–Gulliver original preprint](https://indico.ictp.it/event/a02141/contribution/8/material/0/0.pdf) and [the statement and source attribution in Theorem 3.2](https://academic.oup.com/imrn/article/2024/5/3920/7218521).

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
