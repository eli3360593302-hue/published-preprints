# All six ordinal patterns, positive marginal variance, zero limit variance

[Research question card](../../../problems/quantum-information/all-six-ordinal-patterns-positive-marginal-variance-zero-limit-variance-911fe8fd-06c.md)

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

## Proof and verification

**Original problem.** Alexander Schnurr, Angelika Silbernagel and Manuel Ruiz Marin, *Limit Theorems for the Symbolic Correlation Integral and the Rényi-2 Entropy under Short-range Dependence*, [arXiv:2410.18726v2, §4 text after Proposition 4.6](https://arxiv.org/html/2410.18726v2#S4), Theorem 4.4 and equation (7). The [formal publication §4, PDF p. 14](https://www.tandfonline.com/doi/epdf/10.1080/02331888.2025.2552184) also asks about nonuniform pattern probabilities with positive \(\operatorname{Var}(h_1)\) but zero long-run variance. We give such a process with \(d=3\). All six probabilities are positive and all finite-dimensional distributions at distinct times are absolutely continuous. The process obeys the authors' actual summability condition with geometric absolute regularity.

**Scope.** 原公开存在性问题的肯定构造。长度三、六个模式全支撑、有限维绝对连续、严格平稳且几何绝对正则。方差严格值为 \(3/500\)，原式 (7) 严格等于零。另给适用该构造的一般回路判据。

## Process and exact pattern law

On states with labels \(1,\ldots,7\), use the two directed circuits
\[
 1\to2\to3\to1,\qquad
 1\to2\to3\to5\to4\to7\to6\to1.
\]
The transition probabilities at state 3 are \(1/2\) to 1 and \(1/2\) to 5. All other states have their only indicated outgoing transition. Let \(J_t\) be the two-sided stationary chain. Its stationary mass is \(1/5\) on each of \(1,2,3\), and \(1/10\) on each other state, by equating the incoming and outgoing masses. It is irreducible and aperiodic because at state 1 it has returns at times 3 and 7.

Independently take i.i.d. \(U_t\) uniform on \((0,1/4)\), and observe \(X_t=J_t+U_t\). For distinct observation times, conditioning on the corresponding finite state vector gives a product of uniform densities, so the unconditional finite-dimensional law has a density. Within each three-point window, the states are distinct, including those crossing a return to 1. The gaps between the three \(X\) values are greater than \(3/4\), and their order equals that of the state labels.

Group window starting indices into excursions starting at state 1 and excluding the next visit to 1. The last two windows are counted using the next initial states 1 and 2, the same whichever circuit follows. Write a pattern in the original time order, with each coordinate replaced by its rank within its window. For the short and long excursions the ordered pattern lists are
\[
\begin{array}{c|l}
3 & 123,\ 231,\ 312\\
7 & 123,\ 123,\ 132,\ 213,\ 132,\ 321,\ 312 .
\end{array}
\]
Each visit to 1 has stationary probability \(1/5\), and chooses a short or long excursion with conditional probability \(1/2\). Thus each position in each of the two lists contributes stationary frequency \(1/10\). This follows also by taking the expectation of the indicator that the most recent 1 is precisely \(j\) times in the past and starts the specified excursion, separately at all its positions \(j\). In lexicographic pattern order,
\[
 (p_{123},p_{132},p_{213},p_{231},p_{312},p_{321})
   = (3,2,1,1,2,1)/10 .
\]
Consequently \(h_1(\bar X_t)=p_{\Pi(\bar X_t)}\), its mean is \(m=\sum_\pi p_\pi^2=1/5\), and its variance is
\(\sum_\pi p_\pi^3-m^2=23/500-20/500=3/500\).

## Variance cancellation with the original assumptions

The chain's finite transition matrix is primitive by irreducibility and aperiodicity, so a fixed positive power admits a uniform minorization. Iterating that minorization makes \(\sup_i\|\Pr(J_k\in\cdot\mid J_0=i)-\Pr(J_0\in\cdot)\|_{\rm TV}\) decay geometrically. The future trajectory from time \(k\) is obtained by applying the same Markov kernel to the distribution at that time, and the future jitter is independent. Total variation contraction therefore gives geometric absolute regularity of \((J_t,U_t)\), and the same upper bound applies to its coordinatewise image \(X_t\). Use \(Z_t=X_t\) as the original definition's real-valued underlying process. Its time-zero coordinate already gives the exact observation, so the conditional approximation errors are zero for all window sizes. One can take positive bounding constants \(a_k=2^{-k-3}\); \(\phi(a_k)=2\Pr(\operatorname{ms}(\bar X_0)\le 2a_k)=0\) because the gap exceeds \(3/4\). This verifies the exact weighted series hypothesis.

On a complete short excursion the sum of \(h_1\) is \(3/10+1/10+2/10=3/5=3m\). On a complete long excursion the sum is \(14/10=7m\). Thus the centered sum over every complete excursion is exactly zero. Any finite interval of window starts consists of complete excursions and at most two bounded fragments. Hence every centered partial sum is bounded deterministically, uniformly in its length. Absolute summability of the covariances of the bounded \(h_1\) follows from the geometric absolute regularity of the underlying process and the three-site window. The elementary stationary variance identity then yields
\[
\sigma^2=\lim_{N\to\infty}N^{-1}
 \operatorname{Var}\!\left(\sum_{t=1}^N p_{\Pi(\bar X_t)}\right)=0 .
\]

## Criterion for a finite-state source and prior scope

For an irreducible aperiodic finite-state source whose length-\(d\) patterns are determined by blocks of states (for example, by separated intervals for jitter), let \(P\) be the transition matrix of the chain of legal \(d\)-blocks and \(g\) its pattern reward centered by its stationary mean. The long-run variance vanishes exactly when the sum of \(g\) on each directed cycle is zero. In fact solve \((I-P)u=g\), possible since the sole left null direction of \(I-P\) is the stationary law. With block chain \(W_t\), summing gives
\[
 \sum_{t=0}^{N-1}g(W_t)=u(W_0)-u(W_N)
       +\sum_{t=0}^{N-1}\{u(W_{t+1})-(Pu)(W_t)\}.
\]
The last sum has orthogonal martingale differences, all with the same second moment under stationarity. The bounded boundary term has no effect on the variance divided by \(N\), by Cauchy–Schwarz. Therefore zero variance is equivalent to \(u(j)=(Pu)(i)\) on every transition \(i\to j\) of positive probability, i.e. \(g(i)=u(i)-u(j)\). The latter implies vanishing sums around all cycles. Conversely if all directed cycles have zero sum, the \(g\)-sum along a directed path from a vertex to a fixed root is independent of the path (append the same path from the root back to the vertex), yielding the stated potential differences. The criterion applies to state-determined patterns and makes no characterization claim for arbitrary short-range processes.

The standard finite-state Poisson argument explains cancellation once the self-consistent pattern reward is given. It does not by itself produce an admissible process with nonuniform full-support pattern frequencies and that same reward. The source Proposition 4.6 only treats the uniform distribution, and the subsequent paragraph expressly leaves positive marginal variance with cancellation open. Its mentioned MA(1) requires uniform \(d=2\) patterns, and the i.i.d. precedent uses a different rate. The source authors' preprint, formal journal text, thesis continuation, and targeted follow-up and repository searches yielded no identified earlier all-positive nonuniform example with this limit variance.
