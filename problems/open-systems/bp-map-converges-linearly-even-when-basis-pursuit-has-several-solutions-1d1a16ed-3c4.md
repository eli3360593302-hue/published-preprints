# BP-MAP converges linearly even when basis pursuit has several solutions

[Read the full proof](../../proof-notes/2026-12-01/open-systems/bp-map-converges-linearly-even-when-basis-pursuit-has-several-solutions-1d1a16ed-3c4.md)

**Independently checked answer**

## Original problem

Let $A\in\mathbb R^{m\times n}$ have full row rank and let $b=Ax^\ast$ for some $x^\ast\in\mathbb R^n$. Define $\mathcal M=\{x\in\mathbb R^n:Ax=b\}$, let $\bar r=\min\{\|x\|_1:x\in\mathcal M\}$, and let $\mathcal S=\{x\in\mathcal M:\|x\|_1=\bar r\}$. Generate BP-MAP by $r_0=0$, $z^0=0$, and, for every $k\ge0$, $x^k=P_{\mathcal M}(z^k)$, $d^k=z^k-x^k$, $r_{k+1}=r_k+\|d^k\|_2$, and $z^{k+1}=\lim_{j\to\infty}(P_{\mathcal B^{k+1}}P_{\mathcal M})^j(z^k)$, where $\mathcal B^{k+1}=\{z\in\mathbb R^n:\|z\|_1\le r_{k+1}\}$ and $P_C$ denotes Euclidean projection onto $C$. Without assuming that $\mathcal S$ is a singleton, prove that $(x^k)_{k\ge0}$ is quasi-Fejér with respect to $\mathcal S$, i.e. that there exists a sequence $(\varepsilon_k)_{k\ge0}\subset[0,\infty)$ with $\sum_{k=0}^\infty\varepsilon_k<\infty$ such that, for every $s\in\mathcal S$ and every $k\ge0$, $\|x^{k+1}-s\|_2^2\le\|x^k-s\|_2^2+\varepsilon_k$, and consequently that $(x^k)$ (and hence $(z^k)$) converges to a solution of basis pursuit.

[Section 3](https://arxiv.org/abs/2508.15026)

## Result

, Behling et al., [arXiv:2508.15026v1](https://arxiv.org/html/2508.15026v1#S3), §3, Algorithm 1 with exact inner alternating-projection limits and its original radius updates. For every full-row-rank matrix $A$ and consistent $b$, the two outer sequences converge to a common basis-pursuit solution. We prove the original quasi-Fejér conjecture uniformly over its whole solution set, and in addition linear convergence to the selected point.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
