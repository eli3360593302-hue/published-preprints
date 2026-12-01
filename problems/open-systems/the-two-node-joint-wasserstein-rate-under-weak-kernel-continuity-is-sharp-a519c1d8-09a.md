# The two-node joint Wasserstein rate under weak kernel continuity is sharp

**Mathematics checked, prior coverage under review**

## Original problem

Work on the cube X = [0,1]^6, written as X = X_1 x X_2 with X_1 = X_2 = [0,1]^3, equipped with the sup-norm, and let W_1 denote the first-order Wasserstein distance on P(X) for that norm. Fix a constant L > 0 and let Q_L be the set of Borel probability measures mu on X (no density assumed; discrete components allowed) whose disintegration mu(dx_1, dx_2) = mu(dx_1) mu(dx_2 | x_1) along the two-node directed graph 1 -> 2 has a kernel that is Lipschitz in the Wasserstein sense, i.e. W_1(mu(dx_2 | x_1), mu(dx_2 | tilde x_1)) <= L || x_1 - tilde x_1 || for all x_1, tilde x_1 in [0,1]^3; the first marginal mu(dx_1) is otherwise arbitrary. Define the minimax risk V_{Q_L}(n) = inf over all estimators E_n : X^n -> P(X) of sup over mu in Q_L of the expectation, under n i.i.d. samples from mu, of W_1(mu, E_n(X^1, ..., X^n)). Here the local dimension max{ max(2, d_1), max(2, d_2) + d_1 } equals 6, so the known upper bound reads V_{Q_L}(n) <= C(L) n^{-1/6}, which is exactly the rate available with no graphical assumption at all. Is this rate sharp: does there exist L > 0 and c > 0 with V_{Q_L}(n) >= c n^{-1/6} for all n, or does the Wasserstein-Lipschitz kernel condition in fact permit an estimator achieving a rate strictly faster than n^{-1/6} on Q_L?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 1.1.4, Fast (and sharp) rates under continuous kernels; quote: "While Theorem 1.3 gives a simple way to exploit the graphical structure and leads to rates depending only on the local dimension, it is open whether the given continuity condition is used optimally by our estimator—that is, whether the given rates are sharp. Indeed, even in the simple case with two nodes and the graph 1 → 2, with d_1 = d_2 = 3, we could not formally establish a matching lower bound on the rate."](https://arxiv.org/abs/2510.09270)

## Result

The two-node joint Wasserstein rate under weak kernel continuity is sharp.

Theorem 4.1 of the original preprint and standard full-cube packing lower bounds do not require a weak Lipschitz kernel. Theorem 1.6 in that preprint is a lower bound with the different exponent for the strong continuity class. The same preprint §1.1.4 explicitly leaves the two-node weak-continuity case open in version 2 after revision in May 2026. The authors' site and the [IMS forthcoming list](https://imstat.org/journals-and-publications/annals-of-statistics/annals-of-statistics-future-papers/) point to its Annals of Statistics acceptance; no different final full text was located. Park, Moon and Kim [arXiv:2610.35490v1, §3.2 and Appendix D.2](https://arxiv.org/html/2610.35490v1) use covariate replication and conditional-law attenuation for **integrated conditional loss**. Such a lower bound does not transfer by loss domination to the original weaker joint metric, where couplings can change covariate. The law above pays this joint comparison using common support and a uniform separation floor. Older Wasserstein packing arguments, such as [Singh–Póczos arXiv:1802.08855](https://arxiv.org/abs/1802.08855), supply the unconditional lower bound and not the guaranteed kernel extension. Targeted title, author, GitHub and Lean searches did not locate a prior proof of the exact original joint question.

For any fixed $L>0$, any $n\ge1$, and any measurable estimator $\widehat\mu$ of the joint law from $n$ i.i.d. pairs, there exists a joint law on $[0,1]^3\times[0,1]^3$ admitting an everywhere-defined $L$-Lipschitz conditional kernel $x\mapsto Q_x$ in $W_1$ such that

$$
\mathbb E W_1(\widehat\mu,\mu)\ \ge\
\frac{\min(L,1/2)}{32\cdot 2^{1/6}}\ n^{-1/6}.
$$

Both joint and conditional metrics use the original sup-norm. Thus the cited $n^{-1/6}$ upper rate is sharp. The lower bound allows unrestricted estimator outputs in the full probability space.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
