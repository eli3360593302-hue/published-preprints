# The dynamic gradient schedule attains its bound for all curvatures

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-dynamic-gradient-schedule-attains-its-bound-for-all-curvatures-b70bcdeb-1a0.md)

**Independently checked answer**

## Original problem

Let L>0, mu<L, kappa=mu/L, and N be an integer with N>=1. For a bounded-below function f:R^d->R in F_{mu,L}, meaning that (L/2)||.||^2-f and f-(mu/2)||.||^2 are convex, let f_*:=inf_x f(x)>-infinity and generate x_{i+1}=x_i-gamma_i nabla f(x_i) from x_0 for i=0,...,N-1. Define [kappa]_+:=max{kappa,0}, s_{-1}(kappa):=0, and, recursively, let s_{i+1}(kappa) be the unique s_+ in (1,2/(1+[kappa]_+)) satisfying s_+((2-s_+)(2-kappa s_+)-1)/(2-s_+(1+kappa))+s_i(kappa)/(2-s_i(kappa)(1+kappa))=0. For kappa<0, let gstar(kappa) be the unique root in [1,2) of -kappa(1+kappa)t^3+[3kappa+(1+kappa)^2]t^2-4(1+kappa)t+4=0, and set gamma_i L=min{s_i(kappa),gstar(kappa)}; for kappa>=0 set gamma_i L=s_i(kappa). Is the bound (1/(2L))min_{0<=i<=N}||nabla f(x_i)||^2 <= (f(x_0)-f_*)/[1+sum_{i=0}^{N-1} gamma_i L(2-gamma_i L)(2-kappa gamma_i L)/(2-gamma_i L(1+kappa))] tight for every such L, mu, and N, i.e. does there exist a dimension d, an f in F_{mu,L}, and an initial point x_0 attaining equality?

[Section 2.6.2](https://arxiv.org/abs/2406.17506)

## Result

Use f(x)=x²/2, x_0=1, and x_{i+1}=(1−t_i)x_i, so the nonzero smallest gradient norm is |x_N|. For κ≥0 all t_i=s_i satisfy 1<t_i<2 and a(t_i)+b(t_{i-1})=0, with t_{-1}=0, by Definition 2.16. Direct algebra gives a(t)+b(t)(1−t)²=1−(1−t)². Hence 2(f_i−f_{i+1})=a(t_i)x_i²+b(t_i)x_{i+1}². Summing leaves b(t_{N-1})x_N². Also Σ_i P(t_i)=b(t_{N-1}), so including f_N−f_* gives equality. This quadratic is in F_{κ,1}.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
