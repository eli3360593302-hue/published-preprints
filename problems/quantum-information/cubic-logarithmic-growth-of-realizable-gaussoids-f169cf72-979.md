# Cubic logarithmic growth of realizable gaussoids

**Independently checked answer**

## Original problem

Prove or refute the existence of a fixed epsilon>0 such that the logarithm of the number of realizable Gaussian conditional independence structures on n labelled nodes is Omega(n^(2+epsilon)) for every infinite field, with the source algebraic principally-regular setting and positive version on ordered fields respected. Return to the resulting asymptotically vanishing proportion of graphical gaussoids.

The set of zero almost-principal minors must come from a symmetric principally regular matrix over each specified infinite field. The positive realization interpretation uses positive definite matrices over ordered fields. No restriction to characteristic zero or to one conditioning-set size.

[Tobias Boege, The Gaussian conditional independence inference problem (2022), DOI 10.25673/86275, §7.2 Conjecture 7.3 printed p.128, also compare Theorem 4.6 and Corollary 4.18–4.19.](https://taboege.de/research/dissert.pdf#page=140)

## Result

**Answer.** Over every infinite field, at least $2^{\lfloor n/3\rfloor^3}$ different labelled gaussoids are realizable. Over every ordered field the same lower bound is realized by positive definite matrices in every prescribed coordinate neighborhood of the identity. Thus $\varepsilon=1$ works uniformly. With Boege's existing Proposition 4.46, the logarithmic order is exactly $\Theta(n^3)$ in both versions. The fraction of graphic gaussoids is at most $2^{\binom n2-\lfloor n/3\rfloor^3}$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
