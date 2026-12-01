# Powerful tableaux for a path between two complete graphs

**Independently checked answer**

## Original problem

For every a,b>=2 and any number t>=0 of interior size-two clique blocks, let gamma=(a,2^t,b), and glue successive cliques by their last/first vertex in natural label order. Then every elementary coefficient of the q chromatic quasisymmetric function is the q inversion enumerator of the standard powerful tableaux of that partition.

Use actual graph K_gamma from Definition 2.38, actual powST from the bijective powerful arrays and the tableau projection, and the original natural label inversion statistic. Include t=0 (one shared endpoint vertex). The pure path case a=b=2 is already covered internally by the source.

[Section 7, Conjecture 7.10 equation (7.25), Figure 10, Definitions 2.25, 2.38, 3.1 and 3.4, Lemma 3.5](https://arxiv.org/pdf/2509.02841v3#page=39)

## Result

All $a,b\ge2$, all $t\ge0$, all elementary shapes and every power of $q$ in Isaiah Siegl's [Conjecture 7.10, arXiv:2509.02841v3](https://arxiv.org/pdf/2509.02841v3#page=39). The tableau-generating polynomial equals the stated chromatic quasisymmetric function $X_{K_{(a,2^t,b)}}(\mathbf x;q)$, including both cliques sharing their endpoint at $t=0$ and the previously known pure paths $a=b=2$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
