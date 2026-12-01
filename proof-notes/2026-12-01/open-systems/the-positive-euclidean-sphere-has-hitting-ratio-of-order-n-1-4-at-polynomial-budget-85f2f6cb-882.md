# The positive Euclidean sphere has hitting ratio of order $n^{-1/4}$ at polynomial budget

[Research question card](../../../problems/open-systems/the-positive-euclidean-sphere-has-hitting-ratio-of-order-n-1-4-at-polynomial-budget-85f2f6cb-882.md)

## Original problem

For every positive integer n, let S^n_+ = {x in R^n : x_i >= 0 for all i and ||x||_2 = 1}. Does there exist a constant tau > 0 and a family of finite sets H^n subseteq S^n_+, with |H^n| bounded by a polynomial in n, such that for every x in S^n_+ there is a v in H^n satisfying x^T v >= tau? Equivalently, can the best polynomial-cardinality hitting ratio for S^n_+ be Omega(1), improving on the Omega(sqrt(ln n/n)) baseline discussed for this setting?

[Section 6, Concluding remarks](https://arxiv.org/abs/2307.15616v2)

## Result

Guan–He–Jiang–Li, [arXiv:2307.15616v2, §6, final paragraph](https://arxiv.org/html/2307.15616v2#S6), also in the [accepted manuscript, final paragraph of §6](https://pure.port.ac.uk/ws/portalfiles/portal/94663728/pnorm_approximate_final.pdf#page=39). Both the query vectors and the hitters are nonnegative and Euclidean unit vectors. For arbitrary sets of polynomial size the exponent $1/4$ is sharp, and a fixed positive hitting ratio needs exponentially many hitters.

## Proof and verification

Author proof by the Sol High co-research seat. Independent review pending.

**Scope.** Guan–He–Jiang–Li, [arXiv:2307.15616v2, §6, final paragraph](https://arxiv.org/html/2307.15616v2#S6), also in the [accepted manuscript, final paragraph of §6](https://pure.port.ac.uk/ws/portalfiles/portal/94663728/pnorm_approximate_final.pdf#page=39). Both the query vectors and the hitters are nonnegative and Euclidean unit vectors. For arbitrary sets of polynomial size the exponent \(1/4\) is sharp, and a fixed positive hitting ratio needs exponentially many hitters.

Let \(S_+^{n}=\{x\in\mathbb R^n:x\ge0,\ \|x\|_2=1\}\) and \(R(H)=\inf_{x\in S_+^n}\max_{v\in H}\langle x,v\rangle\). The conclusions are as follows.

- There is an explicit \(H\) of at most \(n+1\) elements with \(R(H)\ge n^{-1/4}\).
- For any fixed \(A,D>0\), all \(H\subseteq S_+^n\) of cardinality at most \(A n^D\) have \(R(H)\le \sqrt2(2D+3)n^{-1/4}\) for all sufficiently large \(n\).
- For any fixed \(0<\tau\le1\) and sufficiently large \(n\), \(R(H)\ge\tau\) implies \(|H|\ge \tfrac12\exp(\tau^4 n/128)\).

## 1. Explicit hitters

Use the \(n\) coordinate unit vectors and \(n^{-1/2}\mathbf1\). For any \(x\in S_+^n\), the maximum over these vectors is \(\max(\|x\|_\infty,\|x\|_1/\sqrt n)\). Since \(1=\sum_i x_i^2\le \|x\|_\infty\|x\|_1\), this maximum is at least \(n^{-1/4}\). With exactly \(n\) hitters one can also combine \(e_i\) and \(n^{-1/2}\mathbf1\) into the normalized sums. The largest dot product is then \((\|x\|_\infty+\|x\|_1/\sqrt n)/\sqrt{2+2/\sqrt n}\ge n^{-1/4}\).

## 2. A single sparse support defeats all polynomially many hitters

Let \(\xi_i\) be independent Bernoulli\((p)\) with \(p=n^{-1/2}\), write \(K=\sum_i\xi_i\), and set \(x=(\xi_i)_i/\sqrt K\) when \(K>0\). The sum \(K\) has mean \(\sqrt n\) and variance at most \(\sqrt n\), so
\[
 \Pr(K<\sqrt n/2)\le 4n^{-1/2}.
\]
Fix \(v\in S_+^n\), write \(Y_v=\sum_i\xi_i v_i\), and choose \(t=\tfrac12\log n\) for \(n>1\). For \(0\le a\le1\),
\[
 e^{ta}-1\le t a+a^2(e^t-1-t)
\]
by bounding \(a^j\le a^2\) in every term of degree \(j\ge2\). Independence, \(\log(1+s)\le s\), \(\sum v_i\le\sqrt n\), and \(\sum v_i^2=1\) give
\[
 \log\mathbb E e^{tY_v}
 \le p\sum_i(e^{t v_i}-1)
 \le t +p(e^t-1-t)\le t+1 .
\]
Markov's inequality at this same \(t\) gives \(\Pr(Y_v\ge 2D+3)\le e\,n^{-(D+1)}\). The union bound over \(H\) is at most \(Ae/n\). Therefore for sufficiently large \(n\) there exists one outcome with \(K\ge\sqrt n/2\) and \(Y_v<2D+3\) for all \(v\in H\). Its normalized indicator \(x\in S_+^n\) satisfies
\[
 \max_{v\in H}\langle x,v\rangle
 <\sqrt2(2D+3)n^{-1/4}.
\]
This proves the optimal dimension exponent at polynomial cardinality and rules out the proposed constant, with the degree \(D\) fixed in the statement.

## 3. A fixed positive hitting ratio costs exponentially many points

Use independent Bernoulli sampling with \(p=\tau^2/16\). The probability \(K<np/2\) is at most \(\exp(-np/8)\) by the binomial lower-tail bound. For any \(v\in S_+^n\), \(\mathbb E Y_v\le p\sqrt n\). On \(K\ge np/2\), covering by this \(v\) at ratio \(\tau\) entails
\[
 Y_v\ge \tau\sqrt{np/2}
 \ge \mathbb E Y_v+\tau^2\sqrt n/16,
\]
where the last inequality follows by inserting \(p=\tau^2/16\). The independent summands \(\xi_i v_i\) belong to intervals of lengths \(v_i\), whose squared lengths sum to \(1\). Hoeffding's inequality bounds the probability of the last event by \(\exp(-\tau^4 n/128)\). If \(R(H)\ge\tau\), then whenever \(K\ge np/2\) at least one \(v\) covers the sampled unit vector. The union bound and \(\Pr(K\ge np/2)\ge1/2\) for sufficiently large \(n\) prove the claim, including \(\tau=1\) if a finite hitting set were to exist.

## 4. Source range and reusable method

The source explicitly asks for the best polynomial-cardinality order on the nonnegative sphere and raises the possibility of a constant order. Both questions are decided by Sections 1–2. Section 3 quantifies the cost of a fixed positive ratio. The source itself cites established signed sphere covering, where both the typical directions and admissible test geometry differ. Searches on the article title, authors, positive-orthant covering, and hitting-ratio wording found the question in both the arXiv and accepted manuscript versions, with no directly matching later sharp-\(n^{-1/4}\) result located.

The reusable estimate keeps both the total mass and the second moment of the test weights in the exponent. This lets a single Bernoulli support be chosen against an arbitrary finite family using only its cardinality. For the polynomial-budget order, the test \(t=\log(1/p)\) removes the logarithmic loss from an estimate that uses only the sum of squared ranges.
