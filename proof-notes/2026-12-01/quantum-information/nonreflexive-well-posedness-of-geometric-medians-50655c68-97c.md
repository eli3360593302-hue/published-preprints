# Nonreflexive well-posedness of geometric medians

[Research question card](../../../problems/quantum-information/nonreflexive-well-posedness-of-geometric-medians-50655c68-97c.md)

## Original problem

Let (E,||·||) be a real normed vector space. For every Borel probability measure μ on E satisfying μ(L)<1 for every affine line L⊂E, with no moment assumption, define the geometric median objective φ_{0,μ}:E→R by φ_{0,μ}(α)=∫_E(||α−x||−||x||) dμ(x). Call this objective well-posed if it has a unique minimizer α_μ∈E and every sequence (α_n)_{n≥1}⊂E satisfying φ_{0,μ}(α_n)→φ_{0,μ}(α_μ) also satisfies ||α_n−α_μ||→0. Strict convexity is already known to be necessary for well-posedness for every such μ, and sufficiency is established when E is a separable, reflexive, strictly convex Banach space with the Radon–Riesz property. Is well-posedness of φ_{0,μ} for every such μ equivalent to E being a reflexive, strictly convex Banach space with the Radon–Riesz property, meaning that for every x∈E and every sequence (x_n)_{n≥1}⊂E, weak convergence x_n⇀x together with ||x_n||→||x|| implies ||x_n−x||→0?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.2.2, Remark 4.23; quote: "Consequently we conjecture that well-posedness of ϕ0 for every µ ∈ M∼ is equivalent to (2)."](https://arxiv.org/abs/2211.00035)

## Result

**Answer.** No. Take the real Banach space $E=\ell^1(\mathbb N)$ with norm $N(x)=\|x\|_1+\|x\|_2$. It is nonreflexive, yet every such probability has a unique geometric median, and every minimizing sequence converges in $N$.

## Proof and verification

**Original problem.** Gabriel Romon, *Statistical properties of approximate geometric quantiles in infinite-dimensional Banach spaces*, [arXiv:2211.00035, §4.2.2 Remark 4.23 and equation (2)](https://arxiv.org/html/2211.00035#S4.SS2.SSS2). The question reappears in the [author's thesis, Remark 4.53, printed p. 122](https://gabsens.github.io/files/manuscript.pdf#page=122). Does well-posedness of the centered population geometric median objective for every non-line-supported probability characterize reflexive, strictly convex Banach spaces with the Radon–Riesz property? The most easily missed quantifiers are that all Borel probabilities in the class are allowed, with no first moment, and that *every* minimizing sequence must converge in norm.

**Answer.** No. Take the real Banach space \(E=\ell^1(\mathbb N)\) with norm \(N(x)=\|x\|_1+\|x\|_2\). It is nonreflexive, yet every such probability has a unique geometric median, and every minimizing sequence converges in \(N\).

**Scope.** 原 Remark 4.23 的反例。单个实可分完备非自反空间中，覆盖全部不支撑于任何仿射直线的 Borel 概率，无矩条件，任意最小化序列均范数收敛。

## Coercivity and strict convexity

The norms \(N\) and \(\|\cdot\|_1\) satisfy \(\|u\|_1\leq N(u)\leq2\|u\|_1\); thus \(E\) is complete, separable and nonreflexive. For the last fact, the canonical embedding of the usual \(\ell^1\) into \((\ell^\infty)^*\) is not onto. A Hahn–Banach extension of the limit functional on convergent sequences kills all coordinate unit vectors and takes the value 1 on the constant-one vector. Such a functional cannot be given by pairing with an element of \(\ell^1\). Reflexivity is invariant under an equivalent norm.

For a Borel probability \(\mu\) on \(E\) let
\[
 F(x)=\int_E\{N(x-y)-N(y)\}\,d\mu(y).
\]
The integrand is measurable and bounded in absolute value by \(N(x)\) for each \(x\). Choose \(R<\infty\) and \(p=\mu(\{y:N(y)\le R\})>1/2\). On that ball the integrand is at least \(N(x)-2R\), and elsewhere at least \(-N(x)\). Hence
\[
 F(x)\ \ge\ (2p-1)N(x)-2pR.
\]
In particular the infimum is finite and every minimizing sequence is bounded. If \(x\ne z\), the \(\ell^2\) part of the pointwise convexity inequality at \(\theta x+(1-\theta)z\), \(0<\theta<1\), is strict at every \(y\) off the affine line through \(x,z\). Indeed, the two difference vectors are then linearly independent. The \(\ell^1\) part gives the weak convexity inequality everywhere. Integration therefore gives strict convexity of \(F\) whenever \(\mu\) gives mass less than one to every affine line.

## Exact return from coordinate limits

Suppose \(x_j\) is bounded in \(\ell^1\) and \(x_j\to x\) coordinate by coordinate. Fatou for the counting measure gives \(x\in\ell^1\). With \(h_j=x_j-x\), \(b=x-y\), one has, for each fixed \(y\in E\),
\[
 D_j(y)=\|h_j+b\|_1-\|b\|_1-\|h_j\|_1\ \longrightarrow\ 0.
\]
Indeed the absolute value of the \(i\)-th summand is at most \(2|b_i|\) and the summand tends to zero at every coordinate. Moreover the triangle and reverse triangle inequalities give \(-2\|h_j\|_1\leq D_j(y)\leq0\) uniformly in \(y\). Dominated convergence with respect to \(\mu\) applies using boundedness of \(h_j\) alone. Writing \(F_p(x)=\int(\|x-y\|_p-\|y\|_p)\,d\mu(y)\) for \(p=1,2\), we get
\[
 F_1(x_j)=F_1(x)+\|x_j-x\|_1+o(1).
\]
Also, for every fixed \(y\), the \(\ell^2\) norm of \(x-y\) is at most \(\liminf_j\|x_j-y\|_2\), by considering the squared finite coordinate sums. The \(\ell^2\) centered integrands for \(x_j\) are bounded below uniformly by \(-\sup_j\|x_j\|_2\). Fatou gives \(\liminf_j F_2(x_j)\ge F_2(x)\). Consequently
\[
 \liminf_j\{F(x_j)-\|x_j-x\|_1\}\ \ge\ F(x). \tag{1}
\]
The bound does not require \(\int N(y)\,d\mu(y)<\infty\).

A minimizing sequence has a coordinatewise convergent subsequence by boundedness and diagonal extraction. For such a subsequence, (1) gives that the limit minimizes \(F\). Strict convexity gives a unique minimizer \(x_*\). On any extracted subsequence with a coordinatewise limit, the limit must now be \(x_*\) and (1) together with \(F(x_j)\to F(x_*)\) implies \(\|x_j-x_*\|_1\to0\) on that subsequence. If a minimizing sequence did not converge in norm to \(x_*\), one could choose a subsequence with \(N\)-distance bounded below by a positive constant and apply the same extraction to that subsequence. The upper bound \(N\le2\|\cdot\|_1\) contradicts its lower bound. This proves well-posedness.

## Closest prior scope and reusable step

Romon Proposition 4.21 and Remark 4.23 prove the reflexive sufficient case and leave necessity open. The thesis Remark 4.53 still asks it. [Minsker, *Bernoulli* 21 (2015), §2, paragraph after the median definition](https://projecteuclid.org/journals/bernoulli/volume-21/issue-4/Geometric-median-and-robust-estimation-in-Banach-spaces/10.3150/14-BEJ645.pdf#page=3) notes median existence on separable dual Banach spaces without assuming reflexivity in the existence statement. Existence alone does not supply the norm convergence of arbitrary approximate minimizers, which is the operative objection here. [Brezis–Lieb (1983), Theorem 1 at \(p=1\)](https://sites.math.rutgers.edu/~brezis/PUBlications/99-journal.pdf#page=2) already gives the fixed-\(y\) norm splitting above. The proof applies it inside the centered objective with a \(y\)-uniform bound to retain the entire lost \(\ell^1\) mass, then adds the lower-semicontinuous strictly convex \(\ell^2\) objective. The resulting penalty in (1) is the step that replaces both reflexivity and a weak-to-strong argument. A targeted author bibliography, published and preprint search, GitHub/Lean search, and lane 03 bilingual V4 query (4.31.208, generation 4976) yielded no identified source covering the same all-\(\mu\) arbitrary-minimizing-sequence result on a nonreflexive space.
