# More than one maximum in a binary marginal independence model

**Independently checked answer**

## Original problem

Let G=(V,E) be a finite bi-directed graph, let X=(X_v:v in V) be binary with joint cell probabilities p_i=P(X=i) for i in {0,1}^V, and let B(G) be the set of distributions of X such that, for every nonempty connected vertex set C, X_C is marginally independent of X_{V\setminus sp(C)}, where sp(C) is C together with all vertices adjacent to a vertex in C. For observed multinomial counts n(i) in N_0, i in {0,1}^V, with total n=sum_i n(i), define L(p)=[n!/prod_i n(i)!] prod_i p_i^{n(i)} on B(G). Does there exist a graph G and a non-degenerate count table n(i) (the paper does not further define “non-degenerate”) for which L has more than one local maximum on B(G)?

[Section 4, Maximum likelihood estimation](https://arxiv.org/abs/0707.3794)

## Result

The attached seven-vertex graph and count table of total size 16000 with every cell count strictly positive give at least two distinct global maxima in the original binary model. Both maxima are local, at positive cell laws. The statistical model is unrestricted within the original graph. The counts are invariant under simultaneous complementation. No isolation claim is made.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
