# The optimal shifted weight of the BLZ root power sums

**Independently checked answer**

## Original problem

For every k>=0, is the k-th Newton power sum of all roots (with multiplicities) of the monic degree-|lambda| polynomial P_lambda^(beta)(z) in Q[p_2,p_3,...,beta] of weighted degree <=2k+2, as a function of every partition lambda and beta? Let p_j(lambda)=sum_i[(lambda_i-i+1/2)^(j-1)-(-i+1/2)^(j-1)] and assign deg p_j=j, deg beta=1. Let delta_r=(r-1,...,0), r>=length(lambda), s>=length(lambda conjugate), m=lambda+delta_r, n=lambda conjugate+delta_s. For b=beta-r+s, take the Wronskian of the r functions exp(-x²/2)x^(1/2+b) Lhat_(m_i)^(b)(x²) and the s functions exp(-x²/2)x^(1/2-b) Lhat_(n_i)^(-b)(x²), where Lhat is the monic Laguerre polynomial. Divide by its exponential and power of x from Eq.(2.9), and by its leading scalar (normalization continued polynomially at exceptional beta), to get the monic y=x² polynomial Phi_(lambda,lambda-conjugate)^(beta)(y). Theorem 3.1 gives the identity Phi(y)=P_lambda^(beta)(y²).

Full complex beta and all partitions. At exceptional beta use the monic polynomial continuation and count all roots, including zeros, with multiplicity. This is a universal membership-in-sharp-filter question, not a fixed k oracle or the separate explicit Eq.(3.8).

[Question 3.7, §3.1; Eqs.(2.1)–(2.2), (2.7)–(2.10), Def. 2.6 Eq.(2.18), Def. 3.4 Eq.(3.2), Def. 3.5 Eq.(3.4).](https://arxiv.org/html/2605.24563v3#S3.SS1)

## Result

We prove uniformly in N that L_{n,N} is a polynomial in β and ordinary power sums

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
