# Escape from the square-root scale for almost-square 321-avoiding exteriors

[Read the full proof](../../proof-notes/2026-12-01/enumeration/escape-from-the-square-root-scale-for-almost-square-321-avoiding-exteriors-67485c98-e97.md)

**Independently checked answer**

## Original problem

Prove or refute the explicitly predicted loss of √n fluctuation scale of the original exterior-point process on ASq(Av_n(321),k) when k grows, with no imposed relation between n,k beyond divergence.

Uniform permutations with n external points inducing an Av321 pattern, k internal points, both n,k growing. The comparison uses the original process from Theorem1.7, which samples external points at their original coordinates and scales by sqrt(2(n+k)).

[Borga–Duchi–Slivken, Almost square permutations are typically square, Annales IHP 57(4), 2021, DOI 10.1214/20-AIHP1135. arXiv:1910.04813v2 Further Questions (2) p5, exterior process §1 physical p4. Also Borga thesis 2107.09699 §5.4 same question.](https://arxiv.org/pdf/1910.04813v2#page=5)

## Result

For every pair $n,k\to\infty$, let $\pi$ be uniform in $\operatorname{ASq}(\operatorname{Av}_n(321),k)$, where the exterior induced by its $n$ records avoids $321$, and its length is $N=n+k$. Then the original exterior-point process at scale $\sqrt{2N}$ has sup norm tending to infinity in probability. For every fixed $\varepsilon>0$, on $k\ge\varepsilon n$ the maximum displacement is even at least $c_\varepsilon N$ with probability $1-\exp(-\Omega(k))$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
