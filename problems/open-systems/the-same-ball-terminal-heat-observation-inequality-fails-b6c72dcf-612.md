# The same-ball terminal heat observation inequality fails

**Mathematics checked, prior coverage under review**

## Original problem

Does local terminal L2 mass on B_r satisfy a homogeneous bound by the space-time L2 mass on (0,T) times that same B_r, for every solution to the whole-space heat equation?

Positive common radius r and fixed T>0, any spatial dimension n>=1, all whole-space L2 initial data, homogeneous inequality. No initial-data penalty. The two balls are both centered at the origin as printed.

[arXiv:1711.04279v2 §1.3 paragraph 1 at Eq. (1.15), and §3.2 Theorem 3.2 with (3.60)-(3.64)](https://arxiv.org/pdf/1711.04279v2#page=8)

## Result

Wang, Wang, Zhang and Zhang ask, in [arXiv:1711.04279v2, §1.3(i), p. 8, equation (1.15)](https://arxiv.org/pdf/1711.04279v2#page=8), whether there is a constant $C$ in the estimate

$$
\int_{B_r}|u(T,x)|^2\,dx\le C\int_0^T\int_{B_r}|u(t,x)|^2\,dx\,dt
$$

for all solutions with $L^2(\mathbb R^n)$ initial data. The displayed inequality has the open endpoint $r'=r$. The answer is negative for every $n,r,T$ above. In the Gaussian family below the ratio of integrated observation to final mass is asymptotic to $2(T+1)^2/k^2$.

Every spatial dimension $n\ge1$, common radius $r>0$ and time $T>0$ in the unforced heat equation on $\mathbb R^n$. The initial data can be strictly positive Gaussians of fixed $L^2$ norm.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
