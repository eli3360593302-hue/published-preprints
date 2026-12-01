# One relax-and-split step recovers an exact real phase-retrieval solution locally

[Read the full proof](../../proof-notes/2026-12-01/open-systems/one-relax-and-split-step-recovers-an-exact-real-phase-retrieval-solution-locally-9704c599-635.md)

**Independently checked answer**

## Original problem

Let A in R^{m x n}, let b=|Ax^*| for a noiseless signal x^*, fix nu>0, set h(w)=sum_{i=1}^m ||w_i|-b_i| and g=0, and consider the relaxed exact phase-retrieval objective p_nu(w)=h(w)+(1/(2nu))||(I-P_A)w||^2, where P_A=A(A^T A)^dagger A^T. Starting from w^0, let Algorithm 1 generate w^{k+1} in prox_{nu h}(P_A w^k), equivalently a minimizer of h(w)+(1/(2nu))||w-P_Aw^k||^2. If w^* is a minimizer of p_nu and is sharp, meaning that there exist delta,alpha>0 such that p_nu(w)-p_nu(w^*)>=alpha||w-w^*|| whenever ||w-w^*||<=delta, does every sequence of these iterates for which ||w^K-w^*||<=delta at some K satisfy, for every k>=K, ||w^{k+1}-w^*||<=min{||w^k-w^*||,(1/(alpha nu))||w^k-w^*||^2}, despite h being nonconvex?

[Section 6.1](https://arxiv.org/abs/1802.02654)

## Result

Take $A=[1]$, $b=1$, $\nu=3$ and $w^\star=1$. Then $p_\nu(w)=\big||w|-1\big|$. With $\alpha=1/2$ it obeys
$$
 p_\nu(w)-p_\nu(1)\ge \tfrac12|w-1|\qquad (|w-1|\le4/3).
$$
On the nonnegative part this holds with equality when the coefficient is replaced by one. On the negative part $-1/3\le w<0$, it is the elementary inequality $1+w\ge(1-w)/2$. Starting at $w^0=-1/4$ gives $\|w^0-w^\star\|=5/4<4/3$. Equations (1)–(2) yield the unique $w^1=-1$, whose error is $2$. This violates even the nonincrease term of the claimed bound, while the quadratic term is $25/24$. The example even has $\delta=4/3<\alpha\nu=3/2$. Thus the local expectation is true, with the explicit admissible local radius above, while the stronger claim for every previously given sharpness radius is false.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
