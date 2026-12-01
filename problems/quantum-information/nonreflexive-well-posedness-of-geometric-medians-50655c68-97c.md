# Nonreflexive well-posedness of geometric medians

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/nonreflexive-well-posedness-of-geometric-medians-50655c68-97c.md)

**Independently checked answer**

## Original problem

Let (E,||·||) be a real normed vector space. For every Borel probability measure μ on E satisfying μ(L)<1 for every affine line L⊂E, with no moment assumption, define the geometric median objective φ_{0,μ}:E→R by φ_{0,μ}(α)=∫_E(||α−x||−||x||) dμ(x). Call this objective well-posed if it has a unique minimizer α_μ∈E and every sequence (α_n)_{n≥1}⊂E satisfying φ_{0,μ}(α_n)→φ_{0,μ}(α_μ) also satisfies ||α_n−α_μ||→0. Strict convexity is already known to be necessary for well-posedness for every such μ, and sufficiency is established when E is a separable, reflexive, strictly convex Banach space with the Radon–Riesz property. Is well-posedness of φ_{0,μ} for every such μ equivalent to E being a reflexive, strictly convex Banach space with the Radon–Riesz property, meaning that for every x∈E and every sequence (x_n)_{n≥1}⊂E, weak convergence x_n⇀x together with ||x_n||→||x|| implies ||x_n−x||→0?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.2.2, Remark 4.23; quote: "Consequently we conjecture that well-posedness of ϕ0 for every µ ∈ M∼ is equivalent to (2)."](https://arxiv.org/abs/2211.00035)

## Result

**Answer.** No. Take the real Banach space $E=\ell^1(\mathbb N)$ with norm $N(x)=\|x\|_1+\|x\|_2$. It is nonreflexive, yet every such probability has a unique geometric median, and every minimizing sequence converges in $N$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
