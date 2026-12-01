# A sharp lower threshold for every online permutation-embedding strategy

[Read the full proof](../../proof-notes/2026-12-01/enumeration/a-sharp-lower-threshold-for-every-online-permutation-embedding-strategy-fc7a1e74-73b.md)

**Independently checked answer**

## Original problem

Do vanishing sequences δ_k,δ'_k exist such that for every k-target permutation π and for every admissible online strategy A, P(T_A<(1−δ_k)β(π))<δ'_k?

Original iid uniform host, irreversible increasing stopping times for the requested pattern, infimum expected completion β, all randomized/adaptive strategies, all fixed targets uniform in k. Canonical variance result is already known and addresses a smaller strategy class.

[§1.3 Question 1.8 first sentence and own formula; Theorem 1.3 and §4.1 as known bounds.](https://arxiv.org/html/2608.19050v1#S1.SS3)

## Result

For every $k\ge1$, every target $\pi\in\Pi_k$, and every online algorithm $\mathcal A\in\mathrm{OA}(\pi)$ on the original iid uniform stream, write $B=\beta(\pi)$. For

$$
2k^{-1/3}\le \delta\le1,
$$

the probability of $T_{\mathcal A}<(1-\delta)B$ is at most

$$
\exp\big(-\delta^2 k^{2/3}/128\big).
 \tag{1}
$$

In particular, $\delta_k=\min(1,2k^{-1/4})$ and $\delta'_k=\exp(-k^{1/6}/64)$ answer the all-target, all-strategy [Question 1.8 of Altschuler–Dubroff–Tikhomirov](https://arxiv.org/html/2608.19050v1#S1.SS3) affirmatively: the probability is strictly less than $\delta'_k$ for every $k$, all $\pi$, and all $\mathcal A$. The original weaker almost-every-target variant follows.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
