# Sharp global Hessian integrability on bounded convex domains

**Independently checked answer**

## Original problem

For n>=3, bounded convex Omega, f in C^{2,beta} with 0<lambda<=f<=Lambda, and u convex with det D^2u=f, u=0 on boundary: is D^2u in L^mu(Omega) for every mu<n/(2(n-1))?

Known: mu<1/(n-1) for general convex domains; n=2 case of the conjecture proved in the source; endpoint fails for boxes.

[Section 1, Introduction and statement of the main results](https://arxiv.org/abs/2312.03280)

## Result

For a threshold $L>0$ with $t=L^{-1/(2-\alpha)}<R/2$, estimate the parts of the level set where $d<t$ by (2) and where $d\ge t$ by Markov's inequality and (3):

$$
|\{x:\|D^2u(x)\|>L\}|
 \le C_2t+C_1L^{-1}t^{\alpha-1}
 \le (C_1+C_2)L^{-1/(2-\alpha)}.
$$

Use the finite volume of $\Omega$ for smaller $L$, obtaining a uniform weak-$L^{1/(2-\alpha)}$ bound. In the layer-cake formula $\int |D^2u|^\mu=\mu\int_0^\infty L^{\mu-1}|\{|D^2u|>L\}|\,dL$ the upper tail converges precisely under the strict inequality $\mu<1/(2-\alpha)=n/(2(n-1))$. This handles the entire original regularity class and all the asserted exponents. The strong endpoint cannot replace the weak one on the same class by the original box result.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
