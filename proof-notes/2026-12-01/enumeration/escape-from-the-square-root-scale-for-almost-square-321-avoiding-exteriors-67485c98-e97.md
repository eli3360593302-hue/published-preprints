# Escape from the square-root scale for almost-square 321-avoiding exteriors

[Research question card](../../../problems/enumeration/escape-from-the-square-root-scale-for-almost-square-321-avoiding-exteriors-67485c98-e97.md)

## Original problem

Prove or refute the explicitly predicted loss of √n fluctuation scale of the original exterior-point process on ASq(Av_n(321),k) when k grows, with no imposed relation between n,k beyond divergence.

Uniform permutations with n external points inducing an Av321 pattern, k internal points, both n,k growing. The comparison uses the original process from Theorem1.7, which samples external points at their original coordinates and scales by sqrt(2(n+k)).

[Borga–Duchi–Slivken, Almost square permutations are typically square, Annales IHP 57(4), 2021, DOI 10.1214/20-AIHP1135. arXiv:1910.04813v2 Further Questions (2) p5, exterior process §1 physical p4. Also Borga thesis 2107.09699 §5.4 same question.](https://arxiv.org/pdf/1910.04813v2#page=5)

## Result

For every pair $n,k\to\infty$, let $\pi$ be uniform in $\operatorname{ASq}(\operatorname{Av}_n(321),k)$, where the exterior induced by its $n$ records avoids $321$, and its length is $N=n+k$. Then the original exterior-point process at scale $\sqrt{2N}$ has sup norm tending to infinity in probability. For every fixed $\varepsilon>0$, on $k\ge\varepsilon n$ the maximum displacement is even at least $c_\varepsilon N$ with probability $1-\exp(-\Omega(k))$.

## Proof and verification

**Scope.** For every pair $n,k\to\infty$, let $\pi$ be uniform in $\operatorname{ASq}(\operatorname{Av}_n(321),k)$, where the exterior induced by its $n$ records avoids $321$, and its length is $N=n+k$. Then the original exterior-point process at scale $\sqrt{2N}$ has sup norm tending to infinity in probability. For every fixed $\varepsilon>0$, on $k\ge\varepsilon n$ the maximum displacement is even at least $c_\varepsilon N$ with probability $1-\exp(-\Omega(k))$.

**Original question.** [Borga–Duchi–Slivken, *Almost square permutations are typically square*, §1, Further Questions (2), arXiv:1910.04813v2, physical p. 5](https://arxiv.org/pdf/1910.04813v2#page=5), [journal DOI](https://doi.org/10.1214/20-AIHP1135). The question predicts that the $\sqrt n$ fluctuations of their fixed-$k$ Brownian-excursion process cease to apply when $k\to\infty$. We use the actual process from Theorem 1.7, which samples exterior points in the augmented permutation and normalizes by $\sqrt{2(n+k)}$. The result answers the explicit loss-of-scale assertion in its functional topology. A determination of the new process or pointwise limit remains separate. Their Theorem 1.5, insertion counts in §3 and Lemmas 5.2–5.3 apply to the same exterior law and are credited below.

## 1. Terminal displacement controls every intermediate insertion

Write $D(\pi)=\max_i|\pi_i-i|$. If an interior point $(i,y)$ has $y\ge i$, it has an exterior point strictly above and to its left. To find one, take the maximum of the entries strictly before it, which is itself a left record. That witness has larger positive displacement. For a point with $y<i$ use the right minimum, which has larger negative displacement in absolute value. Thus the maximum is attained at an exterior point of $\pi$. Each exterior point is visited by the process in Theorem 1.7, by selecting time $i/N$ for its original position $i$. Consequently its sup norm is $D(\pi)/\sqrt{2N}$.

Every standardized subpermutation $\sigma$ of a permutation $\pi$ satisfies
$$
                       D(\sigma)\le 2D(\pi).
\tag{1}
$$
In fact let $D=D(\pi)$ and consider any retained point at original coordinates $x,y$. Its new position and value are the retained counts with respective coordinates at most $x,y$. Their difference is the difference between the two counts in the mismatching quadrants. A retained point with position $u\le x$ and value $\pi_u>y$ must satisfy $u>y-D\ge x-2D$; there are at most $2D$ such positions. A point with $u>x$ and $\pi_u\le y$ must satisfy $u\le y+D\le x+2D$; its count is also at most $2D$. This proves (1) for each retained point.

Let $I(\sigma)$ be the set of allowable one-point internal insertions, in the sense of Borga–Duchi–Slivken §3. For a size-$m$ permutation with maximum displacement at most $2D$, an allowable gap $(i,j)$, with $i$ positions to its left and $j$ values below, must have a northwest witness and a southeast witness. The first implies $j<i+2D$, and the second implies $j\ge i+1-2D$. Therefore
$$
                       |I(\sigma)|\le 4D(m+1).              \tag{2}
$$
This also holds for $D=0$, when there are no internal gaps.

Every outcome in our class with $D(\pi)\le D$ has exactly $k!$ internal insertion histories from its exterior, by [Borga–Duchi–Slivken Corollary 3.4](https://arxiv.org/pdf/1910.04813v2#page=9). Every intermediate permutation in any such history is obtained by a subset of the final points, so (1) applies. Thus (2) bounds each branching factor even when the intermediate prefixes are restricted to those that can finish with displacement at most $D$. With $C_n=|\operatorname{Av}_n(321)|$, the number of such outcomes is at most
$$
                          C_n\,\frac{[4D(N+1)]^k}{k!}.       \tag{3}
$$

## 2. A positive fraction of large gap counts

For every fixed $B>0$ there are $p_B>0$, $n_B$ such that
$$
 \#\{\tau\in\operatorname{Av}_n(321):|I(\tau)|\ge Bn^{3/2}\}
             \ \ge\ p_B C_n\qquad(n\ge n_B).                \tag{4}
$$
This follows from prior fixed-budget enumeration with only a finite number of moments for each $B$. Here are the details. Let $\tau$ be uniform in $\operatorname{Av}_n(321)$ and set $X_n=|I(\tau)|/(2n)^{3/2}$. For a positive integer $r$, [Borga–Duchi–Slivken Lemma 5.3, Eq. (10)](https://arxiv.org/pdf/1910.04813v2#page=12) bounds the number of its length-$r$ internal insertion histories between $|I(\tau)|^r$ and $(|I(\tau)|+2nr+r^2)^r$. Summing over exteriors and using the exact $r!$ multiplicity gives
$$
 \mathbb E X_n^r \ \le\
 \frac{r!\,|\operatorname{ASq}(\operatorname{Av}_n(321),r)|}{C_n(2n)^{3r/2}}
 \ \le\ \mathbb E(X_n+\eta_{n,r})^r,\qquad
 \eta_{n,r}=(2nr+r^2)/(2n)^{3/2}.
$$
[Theorem 1.5](https://arxiv.org/pdf/1910.04813v2#page=4) identifies the middle limit as $\mathbb E\mathcal A^r$, with $\mathcal A=\int_0^1e(t)\,dt$ for a standard Brownian excursion. Every fixed smaller moment is bounded by the left inequality and the same theorem. Since $\eta_{n,r}=O_r(n^{-1/2})$, expanding the right-hand side proves moment convergence $\mathbb E X_n^r\to\mathbb E\mathcal A^r$ for every integer $r\ge1$.

The excursion has the [law of the norm of a three-dimensional Brownian bridge](https://digicoll.lib.berkeley.edu/record/85813/files/621.pdf#page=10). Its area dominates the absolute integral of the first coordinate, a nondegenerate Gaussian in absolute value (its variance before taking the absolute value is $1/12$). Thus $\mathcal A$ has unbounded support. For $b=B/2^{3/2}$, choose fixed $r$ with $\mathbb E\mathcal A^r>b^r$. The inequality
$$
 E X_n^r\le b^r + (E X_n^{2r})^{1/2}\Pr(X_n>b)^{1/2}
$$
and the converging moments give a positive uniform lower bound for $\Pr(X_n>b)$ for $n$ large. This proves (4). The index $r$ does not grow with $n$ or $k$.


## 3. Full range of growth of the interior budget

For $1\le k\le n$, every exterior in (4) yields at least $(Bn^{3/2})^k/k!$ distinct augmentations. Indeed the one-step gap count is nondecreasing along any internal-insertion history by Borga–Duchi–Slivken Lemma 5.2, and each final outcome has $k!$ histories. Different exteriors produce disjoint families. Dividing (3) by the resulting lower bound gives
$$
            \Pr(D(\pi)\le D)\ \le\
       p_B^{-1}\left(\frac{4D(N+1)}{B n^{3/2}}\right)^k.     \tag{5}
$$
Take $D=\lfloor M\sqrt{2N}\rfloor$ for any fixed $M>0$. Since $N\le2n$, for $n\ge1$ the ratio in parentheses is at most $24M/B$. Choose $B>48M$. For sufficiently large $n$ the probability is at most $p_B^{-1}2^{-k}$.

For $k\ge n$, reuse the fixed exterior $2413$ followed by an increasing tail of higher values from the separately reviewed superlinear fibre proof. It avoids $321$, and realizes every interior permutation $\sigma\in S_k$ by the word
$$
       2,\ k+4,\ 2+\sigma_1,\dots,2+\sigma_k,\ 1,\ k+3,\
        k+5,\ldots,k+n.
$$
The four displayed exterior witnesses justify all the interior points, and the first two, the global minimum, the right minimum and the increasing tail remain records. Hence the full class has at least $k!$ outcomes. Combining this with (3), $C_n\le4^n$, and $k!\ge(k/e)^k$, gives
$$
                \Pr(D(\pi)\le D)\le
         4^n\left(\frac{4e^2D(N+1)}{k^2}\right)^k.          \tag{6}
$$
For $k\ge n$ and $D=\lfloor M\sqrt{2N}\rfloor$, the right-hand side is at most $(K_M/\sqrt{k})^k$ for a finite constant $K_M$, and goes to zero. Together with (5) this applies to arbitrary joint growth of $n,k$. It proves the asserted divergence and thus non-tightness of the original process. In particular, compact sets in the Skorokhod $J_1$ topology have bounded sup norm, since $J_1$ time changes preserve that norm. The normalization by $\sqrt n$ only increases the scale escape.

The same finite upper bound (6) yields the additional proportional statement. Its denominator proof applies for every $k\ge1$ and $n\ge4$. If $k\ge\varepsilon n$ then $4^n\le 4^{k/\varepsilon}$, $N/k\le1+1/\varepsilon$, and $N+1\le2N$. Take
$$
       c_\varepsilon=\big[16e^2\,4^{1/\varepsilon}(1+1/\varepsilon)^2\big]^{-1}.
$$
At $D=\lfloor c_\varepsilon N\rfloor$ the right-hand side of (6) is at most $2^{-k}$. This last statement concerns the maximum displacement and does not prescribe an entire limiting shape.

## Replay

The companion `borga_growing_interior_excursion_escape_check.py` checks every permutation and every subset through length 7 for the norm and restriction bounds, the actual admissible gaps and all available short histories from $321$-avoiding exteriors. It verifies the $k!$ multiplicity and invariance of exterior on these histories. The joint growth proof uses exact counts and only fixed-order inherited asymptotics.
