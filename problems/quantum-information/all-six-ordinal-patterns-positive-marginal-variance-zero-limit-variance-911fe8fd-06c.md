# All six ordinal patterns, positive marginal variance, zero limit variance

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/all-six-ordinal-patterns-positive-marginal-variance-zero-limit-variance-911fe8fd-06c.md)

**Independently checked answer**

## Original problem

Fix d in N. Let (X_t)_{t in Z} be a stationary real-valued time series with continuous finite-dimensional distributions, and put \bar X_t=(X_t,...,X_{t+d-1})'. For x in R^d let Π(x) in S_d be its ordinal pattern, i.e. Π(x)_j<Π(x)_k exactly when x_j<x_k (with ties ordered by index), and write p_π=P(Π(\bar X_1)=π). Assume (X_t) is a 1-approximating functional of a stationary absolutely regular time series, with approximating constants (a_k), absolute-regularity coefficients (β_k), and φ(ε)=2P(ms(\bar X_1)<=2ε), where ms(x)=min_{j<k}|x_j-x_k|, such that sum_{k=1}^∞ k^2(β_k+a_k+φ(a_k))<∞. Define h_1(x)=P(Π(x)=Π(\bar X_1))=p_{Π(x)} and σ²=Var(h_1(\bar X_1))+2 sum_{k=2}^∞ Cov(h_1(\bar X_1),h_1(\bar X_k)). Uniform (p_π) implies σ²=0, and Var(h_1(\bar X_1))=0 holds if and only if (p_π) is uniform. Do there exist, and if so under what conditions, such time series with a non-uniform ordinal-pattern distribution for which σ²=0 because the positive marginal variance is canceled by the autocovariances?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4, Limit Theorems for the Symbolic Correlation Integral; quote: "Furthermore, Proposition 4.6 makes no statement about the other direction, that is, whether there exist other ordinal pattern distributions such that the limit variance σ^2 equals zero. Based on the proof, conclusions can only be drawn with regard to Var(h_1(X_1)): It is in fact zero if and only if the ordinal pattern distribution is uniform. This holds, since ∑_{π∈S_d} p_π^3 obtains its minimum only in this case. However, if Var(h_1(X_1)) is strictly positive, then it still may be canceled out "](https://arxiv.org/abs/2410.18726)

## Result

On a complete short excursion the sum of $h_1$ is $3/10+1/10+2/10=3/5=3m$. On a complete long excursion the sum is $14/10=7m$. Thus the centered sum over every complete excursion is exactly zero. Any finite interval of window starts consists of complete excursions and at most two bounded fragments. Hence every centered partial sum is bounded deterministically, uniformly in its length. Absolute summability of the covariances of the bounded $h_1$ follows from the geometric absolute regularity of the underlying process and the three-site window. The elementary stationary variance identity then yields

$$
\sigma^2=\lim_{N\to\infty}N^{-1}
 \operatorname{Var}\!\left(\sum_{t=1}^N p_{\Pi(\bar X_t)}\right)=0 .
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
