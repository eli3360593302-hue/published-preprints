# A sharp lower threshold for every online permutation-embedding strategy

[Research question card](../../../problems/enumeration/a-sharp-lower-threshold-for-every-online-permutation-embedding-strategy-fc7a1e74-73b.md)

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

## Proof and verification

**Scope.** For every \(k\ge1\), every target \(\pi\in\Pi_k\), and every online algorithm \(\mathcal A\in\mathrm{OA}(\pi)\) on the original iid uniform stream, write \(B=\beta(\pi)\). For
\[
 2k^{-1/3}\le \delta\le1,
\]
the probability of \(T_{\mathcal A}<(1-\delta)B\) is at most
\[
 \exp\big(-\delta^2 k^{2/3}/128\big).
 \tag{1}
\]
In particular, \(\delta_k=\min(1,2k^{-1/4})\) and \(\delta'_k=\exp(-k^{1/6}/64)\) answer the all-target, all-strategy [Question 1.8 of Altschuler–Dubroff–Tikhomirov](https://arxiv.org/html/2608.19050v1#S1.SS3) affirmatively: the probability is strictly less than \(\delta'_k\) for every \(k\), all \(\pi\), and all \(\mathcal A\). The original weaker almost-every-target variant follows.

## 1. Bellman costs and one-step geometry

For a fringe tree \(S\) of the target write \(r(S)=\sqrt{\beta(S)}\), with \(r(\varnothing)=0\). If \(S\) has child radii \(s,t\) and radius \(r\), [Theorem 1.1 and Proposition 3.2, specifically equation (16)](https://arxiv.org/html/2608.19050v1#S3) give
\[
 r^2=G(s^2,t^2), \qquad
 \int_0^1\left[r^2-\frac{s^2}{z}-\frac{t^2}{1-z}\right]_+\,dz=1.
 \tag{2}
\]
Here \([a]_+=\max(a,0)\). As in the source, a term with zero numerator is zero throughout, including at an endpoint. A positive cost over zero width is \(+\infty\).

The Cauchy–Schwarz inequality gives \(s^2/z+t^2/(1-z)\ge(s+t)^2\). The Bellman infimum over acceptance intervals therefore gives \(r\ge s+t\). For \(R=s+t+1\), the interval \([s/R,(s+1)/R]\) has length \(1/R\), and the continuation cost throughout its interior is at most \((s+t)R\). The Bellman expected cost of this feasible interval, namely the reciprocal length plus the interval-average continuation cost, is at most \(R+(s+t)R=R^2\). Thus
\[
 0\le r-s-t\le1.
 \tag{3}
\]
Induction on the number of vertices gives \(r(S)\le |S|\). At the full target, the finite lower bound in [Lemma 5.1 and its proof in §5.2](https://arxiv.org/html/2608.19050v1#S5.SS2) gives \(B\ge(k+1)^2/4\) for \(k\ge1\). In particular,
\[
 k^2/4\le B\le k^2.
 \tag{4}
\]

After an algorithm has accepted \(j\) observations, delete the first \(j\) chronological vertices from the target binary search tree. The remaining components are fringe trees. Their allowable value intervals are determined by the accepted prefix, as in the proof of the source's Proposition 3.3. To see why the next step uses only one interval, the first chronological vertex in each component is its root, and the \((j+1)\)-st vertex is the root of exactly one component. Every completion must select the \((j+1)\)-st value inside its prescribed interval. Conditional on its value having real offset \(x\) in an interval of width \(d\), its two child intervals have widths \(x\) and \(d-x\). All other pending intervals and components stay unchanged. This applies to each valid accepted prefix, for any irreversible rejection decisions and for any independent randomization allowed by the source filtration. Events of equality between two distinct observations or with stream endpoints have probability zero.

## 2. A regularized continuation potential

Fix \(\eta>0\) for the entire run. Define, at every observation time,
\[
 V=\sum_{\text{pending }S}\frac{r(S)^2}{d_S+\eta r(S)},
 \tag{5}
\]
where \(d_S\) is the real interval width of component \(S\). Give an empty component cost zero. The potential starts at \(B/(1+\eta\sqrt B)\), and stays zero once the target is complete.

Take a history with next component \(r\), child radii \(s,t\), and real interval width \(d\). Put \(D=d+\eta r\) and \(e=r-s-t\). On accepting a legal observation at relative real offset \(x\in(0,d)\), let \(y=x+\eta s\). The regularized right-child width is \(d-x+\eta t=D-y-\eta e\). By (3), it is no larger than \(D-y\). Enlargement can only decrease its continuation cost. For each such observation the positive decrease of \(V\) is therefore bounded by
\[
  \left[\frac{r^2}{D}-\frac{s^2}{y}
                   -\frac{t^2}{D-y}\right]_+.
 \tag{6}
\]
If the algorithm rejects the observation, the decrease is zero. Given the past, the new host value has density one. The translation from \(x\) to \(y\) preserves length and maps the real eligible interval into \([0,D]\). Integrating (6) over that full virtual interval, and then setting \(z=y/D\), shows that the conditional mean positive decrease is at most the integral in (2), namely one.

Also (6) is bounded by
\[
 \frac{r^2-(s+t)^2}{D}
 \le \frac{2r}{D}
 \le \frac 2\eta.
 \tag{7}
\]
The first inequality is Cauchy–Schwarz on the virtual interval and the second follows from (3). The case of a singleton is covered by \(s=t=0\). Thus for each stream time \(j\), the positive decrease \(Y_j=[V_{j-1}-V_j]_+\) satisfies
\[
 0\le Y_j\le H:=2/\eta,\qquad
 \mathbb E[Y_j\mid\mathcal F_{j-1}]\le1.
 \tag{8}
\]
Negative decreases are permitted. They do not impair the conclusion, since the sum of positive decreases dominates the net decrease. This regularization supplies both estimates in (8) simultaneously, including on histories with arbitrarily narrow real intervals.

## 3. From the conditional estimates to the original sharp threshold

Given \(0<\delta<1\), choose \(\eta=k^{-4/3}\), and put \(m=\lfloor(1-\delta)B\rfloor\). By (4),
\[
 V_0=\frac{B}{1+\eta\sqrt B}\ge B(1-k^{-1/3}).
\]
When \(\delta\ge2k^{-1/3}\) we have \(V_0-m\ge\delta B/2\). Completion by time \(m\) forces \(\sum_{j=1}^mY_j\ge V_0\).

For \(\lambda\ge0\), convexity on \([0,H]\) and (8) give
\[
 \mathbb E[e^{\lambda Y_j}\mid\mathcal F_{j-1}]
 \le 1+\frac{e^{\lambda H}-1}{H}
 \le \exp\!\left(\frac{e^{\lambda H}-1}{H}\right).
\]
Iterate this conditional bound and apply the exponential Markov inequality. With \(\lambda=\delta/(4H)\) and \(e^u-1-u\le u^2\) on \(0\le u\le1\), the resulting bound is
\[
\begin{aligned}
 \mathbb P(T_{\mathcal A}\le m)
 &\le \exp\!\left(-\lambda(m+\delta B/2)
                     +m(e^{\lambda H}-1)/H\right)\\
 &\le \exp\!\left(-\lambda\delta B/2+B\lambda^2H\right)
  = \exp\!\left(-\frac{\delta^2 B}{16H}\right)
 \le \exp\!\left(-\frac{\delta^2 k^{2/3}}{128}\right).
\end{aligned}
\]
The last inequality uses (4) and \(H=2k^{4/3}\). Since completion time is integer valued, this also bounds the strict early-completion event in the question. At \(\delta=1\) that event is empty. For the displayed \(\delta_k\), either this empty-event case holds or the estimate gives at most \(\exp(-k^{1/6}/32)<\delta'_k\).

## Source comparison

The original [Theorem 1.3 and §4.1](https://arxiv.org/html/2608.19050v1#S4.SS1) give a sharp upper threshold for the mean-optimal algorithm and a coarse lower threshold for all algorithms. The proof of Proposition 3.3 already uses the unregularized pending-tree potential and a bounded submartingale to obtain its coarse lower threshold. The added step here is the virtual-width substitution (5)–(7), which both preserves the Bellman mean bound and supplies a uniform bound on the positive jumps. The online-permutation case in [Guo–Mo–Li–Deng, EPOCH, arXiv:2610.06986v1 §J.6, (S50)–(S58)](https://arxiv.org/html/2610.06986v1#A10.SS6) studies the alternating family's mean and its second-order asymptotic, a separate question. No assertion about the all-strategy lower-tail threshold appears in that case.
