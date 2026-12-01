# The common-descendant law of adjacent roots

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-common-descendant-law-of-adjacent-roots-8de1e077-dd7.md)

**Independently checked answer**

## Original problem

For each fixed integer d≥2, determine whether n^{-(d−1)/d}|D_n∩D_{n+1}| converges in distribution and identify the limiting law, where D_i consists of vertices reachable from i by directed paths in the same recursive d-DAG.

Each j≥2 chooses d arrows independently and uniformly from [j−1], with replacement. The adjacent roots are in one growth coupling; normalize by n. The original question also asks convergence of the expectation and its constant.

[Fabian Burghart, arXiv:2606.30475v1 §1 question (i); antecedent Svante Janson, RSA 64(3), 768–803, Problem 9.7 (p.798), DOI 10.1002/rsa.21195 for d=2.](https://arxiv.org/abs/2606.30475v1)

## Result

Put b_j=(j+1)...(j+d-1) and W_j=b_jY_j. Then b_{j-1}(1+(d-1)/j)=b_j. The conditional mean loss of W between j and j-1 is nonnegative and at most C W_j^2/j^{d+1}: the loss is b_{j-1}d times E Z_j-P(Z_j>=1), bounded by b_{j-1} d E[Z_j(Z_j-1)]/2. Its conditional difference variance is at most C j^{d-2} W_j: -Z_j+d I_j changes by at most d on replacing one Bernoulli bit, and the resampling inequality gives variance <=C Y_j/j before multiplying by b_{j-1}^2. Here and below C may depend on d. Consequently E W_j=O(n^{d-1}) uniformly. Conditional squared means are at most W_j^2 because 0<=E(W_{j-1}|F_j)<=W_j; summing the variances gives E W_j^2=O(n^{2d-2}) uniformly. In particular P(I_j=1)<= C n^{d-1}/j^d.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
