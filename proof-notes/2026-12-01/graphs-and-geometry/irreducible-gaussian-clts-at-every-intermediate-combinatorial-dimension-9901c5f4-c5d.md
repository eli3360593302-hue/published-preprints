# Irreducible Gaussian CLTs at every intermediate combinatorial dimension

[Research question card](../../../problems/graphs-and-geometry/irreducible-gaussian-clts-at-every-intermediate-combinatorial-dimension-9901c5f4-c5d.md)

## Original problem

For every integer d≥3 and real α∈(1,d), construct a sequence of order-d Gaussian homogeneous sums with coefficients 1 and combinatorial dimension α whose normalized law obeys an irreducible CLT.

X_v i.i.d. standard Gaussians, |V_n|→∞, symmetric diagonal-free d-tuple supports E_n. Dimension requires |E_n|≥c'|V_n|^α and |E_n∩ΠA_i|≤c max_i|A_i|^α uniformly over rectangles. Irreducibility is Def. 2.1 disjoint-box approximation prohibition.

[Caravenna–Cottini–Peccati 2510.00748v2 Q2, Definitions 2.1 and 2.8, Eqs. (2.4), (2.6)](https://arxiv.org/abs/2510.00748v2)

## Result

Every $T_n$ lies in the $d$-th Gaussian Wiener chaos for the isonormal process over $\ell^2(\mathbb N)$ with $G_i$ on the coordinate basis: each monomial is a product of distinct first Hermite polynomials of independent coordinates. The [Nualart–Peccati fourth moment theorem, Ann. Probab. 33 (2005), Theorem 1](https://doi.org/10.1214/009117904000000621) applies at fixed $d$, since the variances are one and the fourth moments converge to 3. It gives $T_n\Rightarrow N(0,1)$. In the original ordered convention $Z_n=d!\sum_{e\in H_n}Y_e$, $|E_n|=d!M_n$, and $Z_n/\sqrt{d!|E_n|}=T_n$. The source's Theorem 2.11(a) applies to the symmetric, non-diagonal supports of dimension $\alpha>1$ and gives irreducibility in Definition 2.1. Thus we have the normalized irreducible Gaussian CLT with every specified $d,\alpha$, using the same supports throughout.

## Proof and verification

Original contract: F. Caravenna, F. Cottini and G. Peccati, [arXiv:2510.00748v2 §2.4.3 Q2, p.14](https://arxiv.org/html/2510.00748v2#S2.SS4.SSS3), with Definition 2.1, Definition 2.8 and Eqs. (2.4)–(2.6). Given each integer \(d\ge3\) and every fixed \(1<\alpha<d\), construct a sequence with deterministic symmetric non-diagonal supports \(E_n\), Gaussian inputs, constant coefficients one, exact combinatorial dimension \(\alpha\), and an irreducible CLT. The sparsity and Gaussian limit must hold for the same deterministic supports. The first comparison is the cost of forcing a fourth-moment contribution with four independently sampled distinct edges, since each used vertex must occur at least twice.

## 1. Random construction and uniform rectangle bound

Fix \(d,\alpha\). On vertex set \([n]\), include each unordered \(d\)-element subset independently with probability \(p_n=n^{\alpha-d}\). Write \(H\) for the resulting edge set and \(M=|H|\). The mean is \(\binom nd p_n\sim n^\alpha/d!\) and the variance is at most the mean, so
\[
 \frac{n^\alpha}{2d!}\le M\le \frac{2n^\alpha}{d!}
\tag{1}
\]
with probability tending to one.

For a vertex subset \(B\) of size \(m\ge1\), let \(X_B\) count edges contained in \(B\). Its mean is at most \(m^d p_n=m^\alpha(m/n)^{d-\alpha}\). With \(k=\lceil C m^\alpha\rceil\), choose \(C\ge e^2\) and \(C(d-\alpha)\ge3\). The factorial moment bound for a binomial variable gives
\[
 \mathbb P\{X_B\ge k\}
 \le \left(\frac{e m^d p_n}{k}\right)^k
 \le \left(e^{-1}(m/n)^{d-\alpha}\right)^k
\]
if \(k\) is no more than the number of candidate edges. Beyond that number the probability is zero. By \(\binom nm\le (en/m)^m\), the failure probability for any \(B\) of size \(m\) is at most
\[
 \exp\bigl(-(k-m)-(k(d-\alpha)-m)\log(n/m)\bigr)
 \le e^{-2m}(m/n)^{2m}.
\]
Summing \(m=1,\ldots,n\), the terms are bounded by the summable sequence \(e^{-2m}\) and tend to zero at each fixed \(m\), so the probability of any failure tends to zero. On the resulting event \(X_B\le C|B|^\alpha\) for all \(B\) (also for the empty set). For the support \(E\) of all permutations of the unordered edges, any tuple in \(A_1\times\cdots\times A_d\) uses an edge contained in \(A_1\cup\cdots\cup A_d\), which has size at most \(d\max_i|A_i|\). Thus
\[
 |E\cap(A_1\times\cdots\times A_d)|
    \le d!\,C\,d^\alpha\max_i|A_i|^\alpha.
\tag{2}
\]
With (1), this is Definition 2.8, uniformly on the good event. The construction samples unordered edges, so it has built in the required symmetry and excludes all diagonal tuples.

## 2. Gaussian fourth moment on the same support

Independently of \(H\), take i.i.d. standard normals \(G_i\). For a fixed realized support with \(M>0\) let \(T=M^{-1/2}\sum_{e\in H}Y_e\) with \(Y_e=\prod_{i\in e}G_i\). The monomials are centered and orthogonal, with variance one, so \(\mathbb E_G T^2=1\). We estimate the fourth moment conditional on \(H\).

A term for ordered edges \(e_1,\ldots,e_4\) has zero Gaussian expectation unless each vertex has even multiplicity. This excludes the patterns \(3+1\) and \(2+1+1\) of distinct-edge multiplicities, since in each case it would force the two edges of odd multiplicity to be identical. The pattern \(4\) contributes \(3^d M/M^2\). If the pattern is two distinct pairs, each pair of disjoint \(d\)-edges contributes 1 for each ordering. For intersecting pairs the factor is \(3^{|e\cap f|}\), at most \(3^d\). Write \(P(H)\) for the number of ordered pairs of distinct intersecting sampled edges, and \(Q(H)\) for the number of ordered four-tuples of pairwise distinct sampled edges with nonzero Gaussian expectation. Each of the latter terms is at most \(3^{2d}\), since their union has at most \(2d\) vertices and each factor is either \(\mathbb EG_i^2=1\) or \(\mathbb EG_i^4=3\). The disjoint-pair baseline over all different edge pairs has total \(3M(M-1)\) before division by \(M^2\). Therefore
\[
 \big|\mathbb E_G T^4-3\big|
       \le C_d\left(\frac1M+\frac{P(H)+Q(H)}{M^2}\right).
\tag{3}
\]

There are \(O_d(n^{2d-1})\) ordered pairs of distinct intersecting possible edges, since their union has at most \(2d-1\) vertices, and each is sampled with probability \(p_n^2\). There are \(O_d(n^{2d})\) ordered four-tuples eligible for \(Q\), since their union has at most \(2d\) vertices, and each is sampled with probability \(p_n^4\). The counts follow by choosing the union and then choosing the bounded number of sets within it. Consequently
\[
 \frac{\mathbb E_H P(H)}{n^{2\alpha}}=O_d(n^{-1}),\qquad
 \frac{\mathbb E_H Q(H)}{n^{2\alpha}}=O_d(n^{-2(d-\alpha)}).
\tag{4}
\]
Choose \(\eta=\min\{1/2,d-\alpha\}>0\). Markov's inequality shows that \((P(H)+Q(H))/n^{2\alpha}\le n^{-\eta}\) with probability tending to one. This event, (1), and (2) therefore hold simultaneously with probability tending to one. For each sufficiently large \(n\) select one deterministic realized support satisfying all three, for example the first in a fixed finite ordering. For finitely many smaller indices one may use a single \(d\)-edge and enough vertices. This defines deterministic \(E_n\) of dimension \(\alpha\) with \(\mathbb E_G T_n^4\to3\).

## 3. Return to Q2

Every \(T_n\) lies in the \(d\)-th Gaussian Wiener chaos for the isonormal process over \(\ell^2(\mathbb N)\) with \(G_i\) on the coordinate basis: each monomial is a product of distinct first Hermite polynomials of independent coordinates. The [Nualart–Peccati fourth moment theorem, Ann. Probab. 33 (2005), Theorem 1](https://doi.org/10.1214/009117904000000621) applies at fixed \(d\), since the variances are one and the fourth moments converge to 3. It gives \(T_n\Rightarrow N(0,1)\). In the original ordered convention \(Z_n=d!\sum_{e\in H_n}Y_e\), \(|E_n|=d!M_n\), and \(Z_n/\sqrt{d!|E_n|}=T_n\). The source's Theorem 2.11(a) applies to the symmetric, non-diagonal supports of dimension \(\alpha>1\) and gives irreducibility in Definition 2.1. Thus we have the normalized irreducible Gaussian CLT with every specified \(d,\alpha\), using the same supports throughout.

## 4. Nearest prior and difference

The source already uses Bernoulli thinning for sparsity in Theorem 2.14 (based on Blei–Peres–Schmerl, *Fractional products of sets*, RSA 6 (1995), Lemma 2, and Blei–Körner, IJM 47 (1984)). The source's \(d=2\) Theorem 2.15 uses the symmetric random graph, and Theorem 2.11(b) proves the requested existence at \(\alpha=d/b\), \(b=2,\ldots,d-1\). Blei–Janson, *Rademacher chaos: tail estimates versus limit theorems*, Ark. Mat. 42 (2004), Theorems 1.6–1.7, and [Nourdin–Peccati–Reinert arXiv:0810.2890 §§6.2–6.3, Propositions 6.6 and 6.8](https://arxiv.org/pdf/0810.2890), treat the fractional-product choices and give a normality criterion requiring extra combinatorial estimates. De Jong's 1996 random hypergraph CLT is a general conditional-fourth-moment method, not the uniform dimension verification on this Gaussian input and deterministic support. The present extension pays the missing coexistence using independent sampling of unordered edges. The fourth-moment parity condition loses the factor \(n^{-2(d-\alpha)}\) for distinct-edge diagrams in (4), which works through the entire open interval.

The original authors' November-accessible pages [Caravenna](https://fcaraven.github.io/research.html), [Cottini](https://sites.google.com/view/francescacottini/research) and [Peccati](https://sites.google.com/site/malliavinstein) link the primary preprint. Searches of exact Q2, journal/preprint records, and indexed records from GitHub, Lean, MathDB, clawrXiv and a research repository under the arXiv ID and title, plus the Gaussian version of Blei–Janson, yielded no verified earlier all-\(\alpha\) answer. The scope of known \(\alpha=d/b\) cases and the relevant prior sufficiency theorem are retained explicitly above.
