# Product factors giving Khintchin sequences are meager

**Independently checked answer**

## Original problem

Is K_{2,3,…} nonmeager in {2,3,…}^N with the product topology, where K consists of factor sequences whose cumulative products form a Khintchin sequence?

For factors ω_j≥2, use λ_n=∏_{j=1}^n ω_j. For a Khintchin sequence the dilation averages N⁻¹Σ_{n≤N} f(λ_n x) converge to ∫f for almost every x for every f∈L¹(T); the null set can depend on f, and the property is of each fixed factor sequence.

[Aihua Fan, Shilei Fan, Hervé Queffélec and Martine Queffélec, arXiv:2601.06626v1 §2.4 Question5 p.9, with the opening definition of a Khintchin sequence](https://arxiv.org/abs/2601.06626)

## Result

For each integer $N\ge1$, let $U_N$ be the set of $\omega$ with a finite $M\ge N$ such that

$$
m\{x:\max_{N\le n\le M}|A_n(\omega,x)|>\eta\}>\delta.
$$

It is open because each such test depends on only the first $M$ factors. For density, let $w=(w_1,\ldots,w_r)$ be any finite factor prefix, with product $Q$ (use $Q=1$ for an empty prefix), and append the entire bad tail $b$ to it. For almost every $x$,

$$
A_{r+n}(wb,x)=
 \frac{1}{r+n}\sum_{j=1}^{r} f((w_1\cdots w_j)x)
 +\frac{n}{r+n} A_n(b,Qx).
$$

The finite prefix sum divided by $r+n$ tends to zero. Multiplication by $Q$ preserves Haar measure, so $m(\{x:Qx\in E\})=m(E)$. At each point of this set where the prefix is finite there are arbitrarily late exceedances of $\eta$. Consequently for every $N$ the increasing union over finite $M$ in the definition of $U_N$ has measure at least $m(E)>\delta$, so a finite $M$ already witnesses membership for the concatenation. That sequence lies in the arbitrary prescribed cylinder, proving density.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
