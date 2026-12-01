# An unsigned tableau rule for Jacobi–Trudi tails

**Independently checked answer**

## Original problem

For partitions lambda/mu of length at most n, all partitions nu, and all integers 0<=k<=n(n-1)/2, give a direct unsigned combinatorial interpretation of the Schur coefficient of (-1)^k sum_{length(w)>=k} (-1)^length(w) h_{lambda+delta-w(mu+delta)}.

Use ordinary inversion length in S_n; product of complete homogeneous functions with h_0=1 and h_m=0 for negative m. Keep the original length bound and all skew partitions.

[Stanley EC2 Chapter 7 Ex. 38(b), also Worley Tableaux notebook Problem 26 (author site latest and v3).](https://arxiv.org/html/2509.25446v3#problem-26)

## Result

All original parameters. The original scalar product

$$
\left\langle (-1)^k\sum_{\ell(w)\ge k}(-1)^{\ell(w)}
                h_{\lambda+\delta-w(\mu+\delta)},\,s_\nu\right\rangle
$$

is the size of an explicit subset of the **ordinary semistandard tableaux of shape $\nu$**. For $k\ge1$, selection uses the first column where dominant order fails, the complete content, and an inversion count. No pairing needs to be computed to recognize a counted tableau.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
