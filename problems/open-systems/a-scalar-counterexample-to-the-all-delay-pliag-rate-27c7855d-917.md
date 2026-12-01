# A scalar counterexample to the all-delay PLIAG rate

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-scalar-counterexample-to-the-all-delay-pliag-rate-27c7855d-917.md)

**Independently checked answer**

## Original problem

Let Q be a nonempty closed convex subset of R^d with nonempty interior, let w:R^d->(-infinity,infinity] be a Legendre function with Q=closure(dom w), and define D_w(y,x)=w(y)-w(x)-<nabla w(x),y-x> for y in dom w and x in rint(dom w). For Phi(x)=sum_{n=1}^N f_n(x)+h(x), with nonempty compact minimizer set X and optimum Phi^*, consider the PLIAG iterates x_{k+1}=argmin_{x in Q}{h(x)+sum_{i in I_k}f_i(x)+<sum_{j in J_k}nabla f_j(x_{k-tau_k^j}),x>+(1/alpha)D_w(x,x_k)}, where J_k is a nonempty subset of {1,...,N}, I_k is its complement, x_k=x_0 in rint(dom w) for k<0, and every delay tau_k^n lies in {0,...,tau}, with tau a nonnegative integer that is their smallest common upper bound. Assume B1: each f_n is proper lsc convex, dom w is contained in dom f_n, f_n is differentiable on rint(dom w), and L_n w-f_n is convex there for some L_n>0; B2: dom h intersects rint(dom w) and h is subdifferentiable on that intersection; B3: Phi(y)-Phi^* >= mu inf_{z in X}D_w(z,y) for every y in rint(dom w), for some mu>0; and B4: if tau>0, there is a monotonically increasing ell with ell(1)=1 such that D_w(v_k,v_j)<=ell(k-j)sum_{i=j}^{k-1}D_w(v_{i+1},v_i) for every sequence in rint(dom w) and all j>=1, k>j+1. Set L=max_{k>=0}sum_{j in J_k}L_j, Q=L/mu, alpha_0=(((1+(mu/L)/ell(tau+1))^(1/(tau+1))-1)/mu), and Gamma_alpha(x)=Phi(x)-Phi^*+(1/alpha)inf_{z in X}D_w(z,x). Can one prove, for alpha=alpha_0 and every tau>=0, the stronger PIAG-type function-value estimate Phi(x_k)-Phi^* <= (1-1/(49 Q(tau+1)))^k Gamma_{alpha_0}(x_0) for every k>=0, rather than only the established bound Gamma_{alpha_0}(x_k) <= (1-1/((ell(tau+1)Q+1)))^k Gamma_{alpha_0}(x_0)?

[Section 4](https://arxiv.org/abs/1711.01136)

## Result

The fixed step $\alpha=\alpha_0$ and assumptions B1–B4 in the public question following (18) in arXiv v1, equivalently (4.11) in v3. The bound fails even for a Euclidean scalar quadratic, $Q=L/\mu=1$, and the maximum permitted delay used at every update. It fails for all sufficiently large iterations for every $\tau\ge195$ in this example, even with any finite replacement for the prefactor.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
