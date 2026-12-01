# Exact local chi-squared decay for mean-field Langevin dynamics

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-local-chi-squared-decay-for-mean-field-langevin-dynamics-25605405-477.md)

**Independently checked answer**

## Original problem

Let tau>0, let F:P_2(R^d)->R be displacement-smooth, and let nu be a stationary measure for the mean-field Langevin dynamics partial_t mu_t = div(mu_t grad F'[mu_t]) + tau Delta mu_t, so that F'[nu]+tau log nu is constant on R^d. Assume nu satisfies the Poincare inequality int |grad f|^2 dnu >= c_PI int |f|^2 dnu for every f in L^2(nu) with int f dnu=0, and assume that for some tau_0 in 0,tau), int int F''[nuf(x)f(y)dnu(x)dnu(y) >= -tau_0 int |f|^2 dnu for every such f. Also assume the finite derivative bounds M_11=sup_{x,y}|grad_x grad_y F''nu|_op, M_111=sup_{mu,x,y,z}|grad_x grad_y grad_z F'''mu|_op, and M_12=sup_{mu,x,y}|grad_x grad_y^2 F''mu|_op. Writing f_t=dmu_t/dnu-1, define on L^2(nu) the integral operator (Kf)(x)=int F''nuf(y)dnu(y) and the unbounded weighted elliptic operator Lf=-(1/nu)div(nu grad f). Prove rigorously that the exact local exponential convergence rate in chi-squared divergence chi^2(mu_t||nu)=||f_t||_{L^2(nu)}^2, whose currently proved lower bound is 2(tau-tau_0)c_PI, is 2 sigma, where sigma=min{Re(lambda): lambda belongs to spectrum(tau L+LK)} (with a precise realization/domain of tau L+LK on the mean-zero perturbation space).

[Section 3.1.3](https://arxiv.org/abs/2602.11999)

## Result

Exact local chi-squared decay for mean-field Langevin dynamics.

Under all those hypotheses on $\mathbb R^d$, the optimal uniform local exponential rate of $\chi^2(\mu_t\|\nu)$ is $2\sigma$, where $\sigma$ is the bottom of the spectrum of $\tau L+LK$ on mean-zero $L^2(\nu)$ with the domain specified below. The endpoint rate is attained on a whole $\chi^2$ neighborhood, with a constant independent of time and of the initial condition in that neighborhood. The argument applies to a bottom of essential spectrum as well as a lowest eigenvalue.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
