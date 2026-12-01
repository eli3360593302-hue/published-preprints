# High-frequency maximality for short-capable Kelly stock trading

[Research question card](../../../problems/open-systems/high-frequency-maximality-for-short-capable-kelly-stock-trading-8987cf19-41b.md)

## Original problem

For i.i.d. scalar stock returns with bounded support −1<X_min<0<X_max, E X≤0, no fees, holding n trades, and the survival interval K_n intersected with [−1,1], prove or disprove g_n^*≤g_1^* for every n≥1.

Source wealth multiplier 1+K(∏(1+X_j)−1); K_n=[−1/((1+X_max)^n−1),1/(1−(1+X_min)^n)]. Extended log at bankruptcy; constraints at actual updates as in source. Include non-atomic law touching survival boundary.

[§6.9.2 p.108, with §6.7 p.105 survival set, §6.8 optimal stock position and §6.9 cash-financing unit cap](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf#page=117)

## Result

For strictness when $n\ge2$, if $A<1$ then the power function is strictly convex between $1$ and $B<1$, so the relevant moment inequality is strict. If $A=B=1$, equality of log growth would require $W_n(-q)=D_n$ almost surely by strictness of log Jensen. In this case $Y$ cannot be constant: a constant $Y<1$ and the optimal $a>0$ would give $D>1$ and $A<1$. Condition on the first $n-1$ returns and view the proposed almost sure equality as affine functions of the independent nonconstant $Y_n$. Equality of their constant terms requires $(1+a)D_{n-1}=1+q$ almost surely. This is impossible since $a>0$ and $D(Y)>0$ is a nonconstant function of $Y$, so the product of $n-1$ independent copies is nonconstant. One can see this by conditioning on all but its first factor. Hence every feasible weight at horizon $n\ge2$ is strictly worse; attainment gives strict inequality of optimal values.

## Proof and verification

**Scope.** Hsieh 2019 dissertation §6.9.2，原 i.i.d. 有界股票收益、无交易费、原现金融资限额 \(K\in[-1,1]\) 与逐持有周期生存区间 \(K_n\) 同时保留。所有 \(n\ge1\) 和 \(\mathbb E X\le0\) 成立。负均值时，在所有 \(n\ge2\) 均严格。

## Source and result

The original question is [Chung-Han Hsieh, *Contributions to the Theory of Kelly Betting with Applications to Stock Trading*, §6.9.2, printed p. 108](https://asset.library.wisc.edu/1711.dl/TD2KRX5JSZAGB84/R/file-19c6d.pdf#page=117). Section 6.7 specifies the survival weights, while the opening of §6.9 imposes the cash-financing cap in addition. The conjecture asks whether \(g_n^*\le g_1^*\) for all \(n\) when the stock's mean simple return is nonpositive. Example 6.9.3 gives numerical supporting cases.

Let \(Y=1+X\) have bounds \(0<\underline y<1<\overline y<\infty\), and let \(P_n=Y_1\cdots Y_n\) for independent copies. The terminal normalized account at initial weight \(K\) is \(W_n(K)=1+K(P_n-1)\). The original feasible weight set is
$$
\mathcal K_n=[-1,1]\cap
\left[-\frac1{\overline y^n-1},\,\frac1{1-\underline y^n}\right].
$$
Use \(\log0=-\infty\), and write \(g_n(K)=n^{-1}\mathbb E\log W_n(K)\), with \(g_n^*=\max_{\mathcal K_n}g_n(K)\). The maxima at finite horizons exist by upper semicontinuity on these compact intervals, using reverse Fatou and the common deterministic upper bound on the logarithms for any fixed \(n\). The conclusions hold for laws with an atom at a support endpoint and for laws merely approaching it.

## One-period optimal weights and the relative cash and stock moments

If \(\mathbb E Y=1\), Jensen bounds every \(g_n(K)\) above by zero, since \(\mathbb E W_n(K)=1\); \(K=0\) attains zero. For the rest assume \(\mathbb E Y<1\). Then every \(K\ge0\) gives \(g_n(K)\le0\) by Jensen, using \(\mathbb E P_n=(\mathbb E Y)^n<1\). A small strictly negative feasible position attains strictly positive one-period growth, since the derivative at zero is \(\mathbb E(Y-1)<0\). The optimal one-period weight is therefore \(-a\) with \(a>0\) and \(g_1^*>0\).

Put \(D(Y)=1+a-aY\). The optimizing position has \(\mathbb E\log D(Y)=g_1^*>0\), so \(D>0\) almost surely and its logarithm is integrable. Define
$$
A=\mathbb E[D^{-1}],\qquad B=\mathbb E[YD^{-1}].
$$
The direction from the optimal weight to cash gives \(A\le1\). To justify it even at the survival endpoint consider, for \(0<t\le1/2\), the feasible interpolation that has terminal one-period account \((1-t)D+t\). Optimality gives
$$
\mathbb E\, t^{-1}\log(1+t(D^{-1}-1))\le0.
$$
For \(t\downarrow0\) the difference quotients increase pointwise to \(D^{-1}-1\) by concavity in \(t\), and they are bounded below by \(t^{-1}\log(1-t)\ge-2\). Monotone convergence gives \(A-1\le0\), including the integrability of \(D^{-1}\). Boundedness of \(Y\) gives finiteness of \(B\), and
$$
(1+a)A-aB=1,\qquad A-B=\frac{1-A}{a}\ge0.
$$

If a position \(-q\in\mathcal K_1\) with \(q>a\) is feasible, the same first variation toward that position uses \(W_1(-q)/D\ge0\) in place of \(D^{-1}\). It yields
$$
(1+q)A-qB\le1.
$$
The left side minus one equals \((q-a)(A-B)\), so this forces \(A=B=1\). The variation is legitimate even if \(W_1(-q)=0\) with positive probability because the direction is tested on \(0<t\le1/2\), where the interpolated account is positive almost surely.

## Terminal comparison at the original hold horizon

Consider \(K=-q\in\mathcal K_n\), \(q\ge0\). The rebalanced reference account held at the legal weight \(-a\) each period is \(D_n=\prod_{j=1}^n D(Y_j)\). Independence factors the true terminal wealth ratio as an expectation:
$$
\mathbb E\frac{W_n(-q)}{D_n}
=(1+q)A^n-qB^n.
$$
The two moments are finite, and \(W_n(-q)\ge0\) by the exact source survival interval. If \(q>a\), the nesting \(\mathcal K_n\subseteq\mathcal K_1\) makes the first variation above available, so \(A=B=1\) and the ratio has mean one. If \(0\le q\le a\), then \(A\ge B\), and the moment relation expresses \(A\) as the convex combination \((1+a)^{-1}1+a(1+a)^{-1}B\). Thus convexity of the power function gives
$$
(1+q)A^n-qB^n
\le (1+a)A^n-aB^n\le1.
$$
Jensen now gives
$$
ng_n(-q)-ng_1^*
=\mathbb E\log\frac{W_n(-q)}{D_n}
\le \log\mathbb E\frac{W_n(-q)}{D_n}\le0.
$$
If the buy-and-hold account can vanish or has a divergent negative log moment, the left side is \(-\infty\). For nonnegative positions the earlier zero bound applies. This proves the original comparison.

For strictness when \(n\ge2\), if \(A<1\) then the power function is strictly convex between \(1\) and \(B<1\), so the relevant moment inequality is strict. If \(A=B=1\), equality of log growth would require \(W_n(-q)=D_n\) almost surely by strictness of log Jensen. In this case \(Y\) cannot be constant: a constant \(Y<1\) and the optimal \(a>0\) would give \(D>1\) and \(A<1\). Condition on the first \(n-1\) returns and view the proposed almost sure equality as affine functions of the independent nonconstant \(Y_n\). Equality of their constant terms requires \((1+a)D_{n-1}=1+q\) almost surely. This is impossible since \(a>0\) and \(D(Y)>0\) is a nonconstant function of \(Y\), so the product of \(n-1\) independent copies is nonconstant. One can see this by conditioning on all but its first factor. Hence every feasible weight at horizon \(n\ge2\) is strictly worse; attainment gives strict inequality of optimal values.

The same argument applies to i.i.d. blocks of any fixed size \(m\), with gross return \(P_m\), time measured in blocks, the one-block survival interval \(\mathcal K_m\), and the \(j\)-block interval \(\mathcal K_{jm}\). It gives \(g_{jm}^*<g_m^*\) when \(\mathbb E Y<1\) and \(j\ge2\).

## Proof interface and prior scope

The decomposition behind #21865 v3907 compares actual held account multipliers. That proof conditions on the random updated *long* fraction, which remains in the original long admissible set. A held short fraction can leave the one-period absolute position cap even on a perfectly surviving trajectory. For the present contract the two account components are compared directly at the terminal horizon on the same realization. Their relative signed payoff has the moment \((1+q)A^n-qB^n\). The one-period first variation plus the convex power inequality pays exactly the missing cap issue and never invokes feasibility of an intermediate normalized short fraction as a new order.

[Hsieh–Barmish–Gubner, arXiv:1907.08771](https://arxiv.org/pdf/1907.08771) treats the long high-frequency theorem in the related execution-delay work. [Hsieh, arXiv:2103.04898](https://arxiv.org/pdf/2103.04898) uses nonnegative weights on a simplex. [Karatzas and Kardaras](https://www.math.columbia.edu/~ik/numeraire.pdf), Definition 2.1 and §2, establish the numéraire comparison when the rival strategies obey the imposed predictable constraint. This is the standard relative-wealth inspiration; the theorem does not establish the terminal signed moment bound for a rival whose passive intermediate weights may exceed that cap. [The 2026 study of discrete-time short-selling admissibility](https://arxiv.org/html/2606.11191v1) addresses survival and portfolio geometry under its own rules, without this timing comparison. The source's separate arbitrary adjacent-horizon monotonicity conjecture is outside the interval-multiple comparison proved here.
