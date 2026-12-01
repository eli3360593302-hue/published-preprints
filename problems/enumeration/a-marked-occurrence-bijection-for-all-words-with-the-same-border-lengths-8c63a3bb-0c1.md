# A marked-occurrence bijection for all words with the same border lengths

**Independently checked answer**

## Original problem

For every finite alphabet, equal-length nonempty words p,q with the same set of border lengths, and every n, construct a natural length-preserving, directly computable bijection between words avoiding p and words avoiding q as contiguous factors.

Only lengths of proper borders coincide; the border strings need not be identical and cross-borders need not be symmetric. Distinct p,q may be assumed; equal words take identity.

[§1 motivation, Theorem 3.1 and §3.1 Table 1; explicit full natural-bijection question also articulated by R. Naimi arXiv:2610.31967v2 abstract and §1.](https://arxiv.org/html/2212.08959v2#S1)

## Result

**Theorem.** Let $p,q$ be nonempty words of the same length over an arbitrary finite alphabet, with identical sets of border lengths. For every $n$ there is an explicit bijection $F_{p,q}$ on length-$n$ words whose inverse is $F_{q,p}$ and

$$
\operatorname{Occ}_q(F_{p,q}(w))=\operatorname{Occ}_p(w).
$$

Here $\operatorname{Occ}$ records the *complete* set of starting positions of contiguous copies. Restricting to the empty occurrence set gives the requested avoidance bijection. It fixes common avoiders, commutes with simultaneous renaming of the alphabet, and requires neither a count nor an ordering of avoider sets.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
