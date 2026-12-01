# The two-sample conditional e-value beats the product mixture for Gaussian scale and geometric families

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-two-sample-conditional-e-value-beats-the-product-mixture-for-gaussian-scale-and-geom-9d7ba257-198.md)

**Independently checked answer**

## Original problem

For k=2, fix a simple alternative P_(theta_1) x P_(theta_2) from one of the following one-parameter families, with theta_1 and theta_2 ranging over its full parameter space: (i) beta distributions Beta(alpha,beta) with fixed alpha>0 and beta>0 free; (ii) the geometric family; or (iii) Gaussian distributions N(m,v) with fixed m in R and free v>0. Under the null, X_1,X_2 are iid from an arbitrary common member P_(theta_0) of that same family. Define S_mix = p_(theta_1,theta_2)(X_1,X_2)/[product over j=1,2 of ((p_(theta_1)(X_j)+p_(theta_2)(X_j))/2)], and, with Z=X_1+X_2, define S_cond = p_(theta_1,theta_2)(X_1|Z)/p_(theta_0,theta_0)(X_1|Z), whose denominator is independent of theta_0. For e-variables S and T, write S succeeds T when E_(P_(theta_1)xP_(theta_2))[log S] >= E_(P_(theta_1)xP_(theta_2))[log T] for every (theta_1,theta_2), with strict inequality for at least one pair. Prove or disprove that S_mix succeeds S_cond for the beta and fixed-mean/free-variance Gaussian families, while S_cond succeeds S_mix for the geometric family.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4, Growth Rate Comparison for Specific Exponential Families; quote: "The ranks that are written in black are proven in Appendix D, while the ranks in blue are merely conjectures based on our simulations as stated above. The results of the simulations on which these conjectures are based are given in Figure 1."](https://arxiv.org/abs/2303.00471)

## Result

Original Hao, Grünwald, Lardy, Long and Adams, *E-values for k-Sample Tests With Exponential Families*, arXiv:2303.00471v2 §4, Sankhya A 86 (2024) 596–636, formally typeset at <https://doi.org/10.1007/s13171-024-00339-9>, Table 1 and Fig. 1 with its discussion. The blue entries compare the product-mixture e-value $S_{\rm mix}=S_{\rm GRO(iid)}$ to $S_{\rm cond}$. The Gaussian scale ordering reverses at every unequal pair, the geometric ordering is true, and the fixed-alpha Beta ordering fails at every choice of alpha for a sufficiently separated pair.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
