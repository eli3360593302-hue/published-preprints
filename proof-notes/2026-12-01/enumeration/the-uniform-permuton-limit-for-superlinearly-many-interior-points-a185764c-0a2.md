# The uniform permuton limit for superlinearly many interior points

[Research question card](../../../problems/enumeration/the-uniform-permuton-limit-for-superlinearly-many-interior-points-a185764c-0a2.md)

## Original problem

For every pair n,k→∞ with k/n→∞, the uniform permutation on ASq(n,k) with n exterior and k interior points has the Lebesgue permuton limit.

Exactly k internal points, all exterior square permutations allowed; full k/n→∞ including arbitrarily slowly divergent ratios. Separate from proportional k/n→α finite in Conjecture 5.1.4(d).

[Jacopo Borga, Random Permutations — A geometric point of view, arXiv:2107.09699v1, Ch. 5 §5.1, Conjecture 5.1.4(e), physical p. 141. Also Borga–Duchi–Slivken 1910.04813v2, physical p.5, Further Questions (1) larger-than-linear regime.](https://arxiv.org/pdf/2107.09699v1#page=141)

## Result

For all sequences $n\ge4$, $k\to\infty$, $n/k\to0$, a uniform permutation with exactly $n$ exterior and $k$ interior points satisfies the uniform-permutation permuton large-deviation principle, at speed $k$ or $n+k$. In particular it converges in probability to planar Lebesgue measure. The size regime includes the original case $n\to\infty$ and permits arbitrarily slowly diverging $k/n$.

## Proof and verification

**Scope.** For all sequences \(n\ge4\), \(k\to\infty\), \(n/k\to0\), a uniform permutation with exactly \(n\) exterior and \(k\) interior points satisfies the uniform-permutation permuton large-deviation principle, at speed \(k\) or \(n+k\). In particular it converges in probability to planar Lebesgue measure. The size regime includes the original case \(n\to\infty\) and permits arbitrarily slowly diverging \(k/n\).

**Original source.** [Borga, *Random Permutations — A geometric point of view*, arXiv:2107.09699v1, Conjecture 5.1.4(e), physical p. 141](https://arxiv.org/pdf/2107.09699v1#page=141) asks this limit for \(k/n\to\infty\). It is the superlinear part of [Borga–Duchi–Slivken, *Almost square permutations are typically square*, Further Questions (1)](https://arxiv.org/pdf/1910.04813v2#page=5). Their Theorem 1.4 treats \(k=o(n)\), with a different limit. The thesis gives the formal proportional case \(k/n\to\alpha\in(0,\infty)\) as the separate part (d), with a specific conjectured shape. The present claim concerns (e).

We write \(\operatorname{ASq}(n,k)\) for all these permutations, with exterior meaning any of the left/right maxima/minima. Deleting internal points retains a square exterior, since each original record remains a record under deletion. This deletion framework is used in Borga–Duchi–Slivken §3. The additional comparison here projects onto the **interior** permutation and bounds every fibre between one and a common subexponential factor. The rate function for uniform permutations is the known theorem of Trashorras, in the permuton formulation of [Kenyon–Král–Radin–Winkler, *Permutations with fixed pattern densities*, Theorem 1](https://arxiv.org/pdf/1506.02340#page=6).

## 1. Exact two-sided fibre bounds

Set \(N=n+k\). Map \(\pi\in\operatorname{ASq}(n,k)\) to \(T(\pi)\in S_k\) by deleting all exterior points and standardizing. Let \(b_{n,k}(\sigma)\) be the size of the fibre of \(\sigma\in S_k\). For every \(n\ge4,\ k\ge1,\ \sigma\in S_k\),
\[
       1\ \le\ b_{n,k}(\sigma)\ \le\
       \binom{n+k}{n}^2\,|\operatorname{Sq}(n)|\
       \le\ \binom{n+k}{n}^2\,16^n=:M_{n,k}.                 \tag{1}
\]

For the lower bound, for \(\sigma=\sigma_1\cdots\sigma_k\) use the explicit word
\[
       2,\ k+4,\ 2+\sigma_1,\ldots,2+\sigma_k,\ 1,\ k+3,\
                   k+5,k+6,\ldots,k+n .
\]
The four values \(2,k+4,1,k+3\) provide smaller and greater witnesses on each side of every inserted value. The displayed exterior points retain records: \(2\) is first, \(k+4\) is a left maximum, \(1\) is the global minimum, \(k+3\) is a right minimum, and the final increasing tail consists of left maxima. Thus the projection is exactly \(\sigma\). This is the simultaneous insertion into the single central gap of the square seed \(2413\) followed by the increasing tail.

For the upper bound, specify the set of exterior positions, the set of exterior values and their standardized square pattern. Their complement positions and complement values must match according to the given \(\sigma\). Each such triple determines at most one \(\pi\). To bound the number of square patterns, assign to each exterior point one of its four record types, using a fixed tie order. Record types are increasing or decreasing subsequences in position order. Retain the word of colors by position and the word of colors by value. For each color, matching its positions and values in the indicated monotone order uniquely returns the original square permutation. This injects the square class into pairs of four-letter words of length \(n\).

Let \(V_{n,k}\) be uniform on \(\operatorname{ASq}(n,k)\) and \(U_k\) uniform in \(S_k\). For every set \(A\subseteq S_k\), (1) and summing all fibres give
\[
       M_{n,k}^{-1}\Pr(U_k\in A)
       \ \le\ \Pr(T(V_{n,k})\in A)\
       \le\ M_{n,k}\Pr(U_k\in A).                           \tag{2}
\]
Using \(\binom{n+k}{n}\le[e(n+k)/n]^n\) and \(t=n/k\),
\[
 \frac{\log M_{n,k}}{k}\le
 t\{\log16+2+2\log[(1+t)/t]\}\longrightarrow0
 \qquad(t\longrightarrow0).                               \tag{3}
\]

## 2. The original and projected permutons are uniformly close

Let \(\mu_\pi\) be the permuton uniform on the rank squares of a permutation \(\pi\), with each square of an \(N\)-permutation carrying mass \(1/N\). Equip permutons with the Wasserstein-1 distance on \([0,1]^2\) from the sup-norm. This metric induces weak convergence. For every \(\pi\in\operatorname{ASq}(n,k)\),
\[
           W_1(\mu_\pi,\mu_{T(\pi)})\le \frac{2n}{n+k}.    \tag{4}
\]
Indeed, coordinate rank \(j\) among the internal points is rank \(j+\delta\) in the total plot, where \(0\le\delta\le n\). Use the same fractional coordinate \(s\in[0,1]\) in the rank square on the two plots. The coordinate displacement is
\[
 \left|\frac{j+\delta-1+s}{N}-\frac{j-1+s}{k}\right|
       =\frac{|\delta-(n/k)(j-1+s)|}{N}\le\frac nN .
\]
This holds on both axes simultaneously. Couple total mass \(k/N\) by matching the internal rank squares in this manner, so the projected marginal of this portion is \((k/N)\mu_{T(\pi)}\). Couple the remaining mass \(n/N\) to the remaining copy of the projected marginal arbitrarily, at cost at most \(n/N\) since the diameter is one. This gives (4) without a discretization error.

## 3. Limit and large deviations

Write \(\lambda\) for planar Lebesgue probability measure and let \(I(\mu)=D(\mu\|\lambda)\), with \(I(\mu)=+\infty\) for \(\mu\) without a density, as usual. The cited uniform-permutation theorem is a large-deviation principle for \(\mu_{U_k}\), with good rate function \(I\) at speed \(k\) in the weak topology. Inequalities (2)–(3) carry its closed-set upper and open-set lower bounds to \(\mu_{T(V_{n,k})}\), because the log multiplicative error divided by \(k\) vanishes. By (4), the same bounds hold for \(\mu_{V_{n,k}}\): for a closed set \(F\) use the closed \(\varepsilon\)-neighborhood on the projected side and let \(\varepsilon\downarrow0\), using compact rate sublevel sets. For an open set \(G\), each \(\mu\in G\) lies in a ball whose slightly larger ball still lies in \(G\); eventually the smaller projected ball implies membership in \(G\) for the original plot. Take the best lower bound over \(\mu\in G\). Replacing speed \(k\) by \(N\) gives the same result because \(k/N\to1\).

The unique minimizer of relative entropy is \(\lambda\), by strict convexity or the equality case of Jensen's inequality. On the closed complement of any neighborhood of \(\lambda\) the infimum is positive by compactness and lower semicontinuity. Thus the probability of that complement decays exponentially in \(k\), which proves Conjecture 5.1.4(e).

The estimates also work if the exterior is required to avoid \(321\). The fixed lift's exterior is \(2413\) followed by an increasing tail of larger values, so it has that avoidance. This is a superlinear consequence only. It gives no limit for \(k/n\) bounded away from both zero and infinity.

## Replay

The companion `borga_superlinear_external_fibers_check.py` verifies the explicit fibres for every \(k\le6,\ 4\le n\le11\), verifies coordinate displacement on both axes, and compares the signatures of the actual fibres for every permutation through total size 8. The inequalities and large-deviation transfer are uniform analytic arguments, independent of these checks.
