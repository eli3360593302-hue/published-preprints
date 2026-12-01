# Stationary Gaussian AR(1) over the full mildly integrated range: LAN and the two notions of MLE efficiency

**Independently checked answer**

## Original problem

For each alpha in [1/5,1), c>0, and sigma^2>0, let a_n=n^{-alpha} and observe the stationary Gaussian AR(1) triangular array (X_t^(n))_{t=0}^n defined by X_t^(n)=(1-c a_n)X_{t-1}^(n)+sigma epsilon_t for t=1,...,n, where (epsilon_t) are independent N(0,1) variables and X_0^(n) is independent of them with distribution N(0,sigma^2/[1-(1-c a_n)^2]); the unknown parameter is theta=(c,sigma^2) in (0,infinity)^2. For alpha in (0,1/5), the likelihood experiment is LAN with rate matrix diag((n a_n)^(-1/2),n^(-1/2)) and asymptotic Fisher information diag(1/(2c),1/(2 sigma^4)), and its MLE is asymptotically efficient. Does the likelihood experiment based on (X_t^(n))_{t=0}^n also have the LAN property, and is its MLE asymptotically efficient, for every alpha in [1/5,1)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 1, Introduction; quote: "Whether the LAN property (and asymptotic efficiency of the MLE) holds for α ∈ \[1/5, 1) remains an open problem."](https://arxiv.org/abs/2502.09229)

## Result

Stationary Gaussian AR(1) over the full mildly integrated range: LAN and the two notions of MLE efficiency.

The result makes no priority claim for joint LAN itself. Audit a3722 identified its direct predecessor in Gobet 2002 Thm. 4.1, <https://www.numdam.org/item/AIHPB_2002__38_5_711_0.pdf#page=19>. At fixed base $(c_0,v_0)$, let $\rho_0=1-c_0 a$, $\Delta=-\log\rho_0/c_0$, $b=(1-\rho_0^2)/(2c_0)$, and multiply the observations by $\sqrt b$. The AR trajectory is exactly the stationary OU sample with mean-reversion $\gamma=-\log u/\Delta$ and noise variance rate $q=2\gamma b v/(1-u^2)$. The base is $(c_0,v_0)$, $\Delta\sim a$, and the local mixed-rate parameter map tends to the identity. Conditioning on the fixed-law rescaled initial value and adding its negligible likelihood term gives the same stationary LAN. The above proof also gives it directly.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
