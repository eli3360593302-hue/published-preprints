# The fixed-sample Pearson VII location MLE is integrable at m=0.6, n=10

[Research question card](../../../problems/graphs-and-geometry/the-fixed-sample-pearson-vii-location-mle-is-integrable-at-m-0-6-n-10-e0c633fb-44b.md)

## Original problem

Let \theta\in\mathbb R and let X_1,\ldots,X_{10} be i.i.d. with density x\mapsto c_{0.6}(1+(x-\theta)^2)^{-0.6} on \mathbb R, where c_{0.6}=(\int_{\mathbb R}(1+x^2)^{-0.6}\,dx)^{-1}; the scale is known and equal to 1. Let \hat{\theta}_{10} be a measurable maximizer, over t\in\mathbb R, of \prod_{i=1}^{10}(1+(X_i-t)^2)^{-0.6}. Although the paper's integrability theorem gives a polynomial upper-tail bound only for all sufficiently large n, do there exist constants C>0 and r_0>0 such that, for every r\ge r_0, P(\hat{\theta}_{10}-\theta>r)\ge C r^{-1}? In particular, can one rigorously prove that \hat{\theta}_{10} is not integrable?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 8.1, Bias; quote: "This table suggests that θ̂_n is not integrable for m = 0.6 and n = 10. In this case, it is interesting to compute P(θ̂_n - θ > r) for large r. We approximate this probability by the proportion of simulated values which are larger than r among the N = 10^7 simulated observations. ... This table suggests that there exists C > 0 such that P(θ̂_n - θ > r) ≥ Cr^{-1} for large r, which implies θ̂_n is not integrable."](https://arxiv.org/abs/2511.03535)

## Result

For all real location parameters θ and every measurable choice of a global likelihood maximizer for the known unit-scale Pearson VII model with m=0.6 and n=10, the absolute error has a finite p-th moment exactly for 0<p<9/5. Its positive tail has logarithmic power exponent −9/5. In particular it is integrable, and its right tail is o(r⁻¹).

## Proof and verification

**Scope.** For all real location parameters θ and every measurable choice of a global likelihood maximizer for the known unit-scale Pearson VII model with m=0.6 and n=10, the absolute error has a finite p-th moment exactly for 0<p<9/5. Its positive tail has logarithmic power exponent −9/5. In particular it is integrable, and its right tail is o(r⁻¹).

## Original question and first test

[Okamura, arXiv:2511.03535v2, §8.1, discussion after Table 2](https://arxiv.org/html/2511.03535v2#S8.SS1) asks from simulations for an eventual positive c/r lower bound on the right tail at m=0.6 and n=10 and suggests failure of integrability. The estimate here has the opposite implication and is uniform in the choice of maximizer. The first comparison is to use the second derivative of the same empirical log-likelihood to localize a maximizer within a fixed distance of a sample value.

## Upper bound

Translate all observations and the chosen estimator by θ and take θ=0. Put α=1/5, B(x)=sqrt(1+x²), and denote the density by f(x)=c B(x)^{−1−α}. The estimator minimizes Q(t)=∏_{i=1}^{10}B(X_i−t), because the likelihood is a strictly decreasing power of Q. The objective is positive, smooth and tends to infinity at both ends.

At any minimizer t, one has |X_j−t|≤1 for some j. Otherwise every term of (log Q)″(t)=∑_i(1−(X_i−t)²)/(1+(X_i−t)²)² would be negative, in contradiction to the second derivative condition. For u=X_j with |u−t|≤1, the Euclidean triangle inequality gives B(X_i−u)≤B(X_i−t)+1≤2B(X_i−t) for all i. In particular Q(u)≤2^{10}Q(t)≤2^{10}Q(0). Let W_u(x)=B(x)/B(x−u). The preceding comparison is equivalent to
\[
\prod_{i\ne j} W_u(X_i)\ge 2^{-10}/B(u).
\]

For |u|≥2 the one-observation moment satisfies
\[
E\,W_u(X)^{\alpha}\le C |u|^{-\alpha}(1+\log |u|).
\]
To check it, take u≥2 by evenness of f and B and split into three regions.

1. On |x|≤u/2, use B(x−u)≥u/2. The integral of B(x)^α f(x) over this interval is c∫ B(x)⁻¹ dx≤C(1+log u).
2. On |x|>u/2 and |x−u|≤u/2, use f(x)≤C u^{−1−α} and B(x)≤2u. Thus the integral is at most C u⁻¹∫_{−u/2}^{u/2}B(y)^{−α}dy≤C u^{−α}. Here 0<α<1.
3. On |x|>u/2 and |x−u|>u/2, B(x)≤B(x−u)+u≤3B(x−u) and P(|X|>u/2)≤C u^{−α} by the density bound.

If some minimizer satisfies |t|>r, then one of the ten anchors has |X_j|>r−1 and satisfies the product condition. For a fixed j, condition on X_j=u. Independence and Markov's inequality give conditional probability at most
\[
 (2^{10}B(u))^\alpha\big(E\,W_u(X)^\alpha\big)^9
 \le C |u|^{-8\alpha}(1+\log |u|)^9
 \qquad (|u|\ge2).
\]
Integrate with density f(u)≤C |u|^{−1−α} and take the union bound over j. For r≥3 the probability that any global minimizer has absolute value greater than r is at most
\[
C\int_{r-1}^{\infty} u^{-1-9\alpha}(1+\log u)^9\,du
\le C' r^{-9\alpha}(1+\log r)^9.
\]
For the last step use u=(r−1)s and finiteness of ∫₁^∞s^{−1−9α}(1+\log s)^9 ds. The bound is uniform over all estimator choices and gives finiteness of every positive moment of order below 9α=9/5 by the tail integral formula.

## Matching exponent and endpoint moment

For r≥8 require the first nine observations to lie in [2r,17r/8] and the tenth to lie in [−1,1]. For any t≤r, the first nine distances to t are at least r, so Q(t)≥r⁹. At t=X₁ the first factor is 1, the next eight factors are at most B(r/8)≤r/4, and the tenth factor is at most 4r. Consequently Q(X₁)≤4r(r/4)^8<r⁹. Every global minimizer is then greater than r.

Each far interval has probability at least c₁ r^−α, since its length is r/8 and f(x)≥c₂ r^{−1−α} throughout it. Independence and the fixed positive mass of [−1,1] imply P(t>r)≥c₃r^−9α for the estimator on the entire event. Together with the upper bound this gives
\[
\lim_{r\to\infty}\frac{\log P(\hat\theta_{10}-\theta>r)}{\log r}=-9/5.
\]
The lower bound also makes the p=9/5 moment diverge, and so do all larger positive moments. Thus the original proposed asymptotic lower bound is false, the first absolute moment is finite, and the second moment is infinite.

## Prior and review

The same author's v2 Theorem 1.5 is a bound at all sufficiently large sample sizes with a shape-dependent threshold. Section 8.1 of v2 still states the fixed n=10 speculation, so that general theorem has not been used to conclude it. [The Sankhya A version of record, DOI 10.1007/s13171-026-00438-9](https://link.springer.com/article/10.1007/s13171-026-00438-9) and [the author's institutional bibliography](https://tdb.shizuoka.ac.jp/rdb/public/Default2.aspx?id=11312&l=1) were identified. The publisher page exposed metadata rather than the corresponding full section. The proof and conjecture are pinned to the publicly readable v2. Prior work on Cauchy likelihood addresses shape m=1. Searches by source ID, DOI, title and tail/moment formulation in preprints, journal indexing, author listings, MathDB, clawrXiv, Hexagon and GitHub/Lean indexes gave no separate proof of this fixed-shape, fixed-sample contract. Independent review is pending.
