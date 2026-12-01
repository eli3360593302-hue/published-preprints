# A unique distance median is shallower in an atomless compact metric graph

**Mathematics checked, prior coverage under review**

## Original problem

Let (𝒳,d) be any complete separable metric space equipped with its Borel σ-algebra, let P_X be any probability distribution on 𝒳, and let X,X_1,X_2 have law P_X, with X_1 and X_2 independent. For μ∈𝒳 define F(μ)=E{d(X,μ)} and D(μ;P_X)=1−(1/2)E{h(X_1,X_2,μ)}, where h(x_1,x_2,μ)=0 if μ∈{x_1,x_2}, and otherwise h(x_1,x_2,μ)=[d(x_1,μ)^2+d(x_2,μ)^2−d(x_1,x_2)^2]/[d(x_1,μ)d(x_2,μ)]. Atoms are allowed; D is finite without moment assumptions, while F may take the value +∞. In Euclidean space this depth equals 1−||E{sgn(X−μ)}||², where sgn(v)=v/||v|| for v≠0 and sgn(0)=0, so a zero expected sign gives the maximal possible depth 1. Motivated by the Euclidean connection with expected-distance minimization, is it true for every such (𝒳,d) and P_X that, whenever F attains its minimum, every μ_*∈𝒳 satisfying F(μ_*)≤F(ν) for all ν∈𝒳 also satisfies D(μ_*;P_X)≥D(ν;P_X) for all ν∈𝒳?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 6, Discussion; quote: "Based on this connection, it is natural to ask whether the same holds also in a general metric space. That is, are the minimizers of µ → E{d(X, µ)} such that they also maximize D(µ; PX)?"](https://arxiv.org/abs/2306.09740)

## Result

A unique distance median is shallower in an atomless compact metric graph.

A connected finite metric graph with its intrinsic length metric and an atomless Borel probability law of finite first moment. Its unique global minimizer $m$ of $F(z)=E[d(X,z)]$ satisfies $D(m;P)<D(y;P)$ for the explicit $y$ below, using Virta's exact metric spatial depth.

Evidence · Counterexample checked independently within the stated scope.

Mathematical PASS v4290/a3594 for a compact geodesic atomless strengthening. Literal arXiv v1 allows an atomic counterexample by its displayed real-line formula, and the version-of-record existential question is covered by its Lemma 3.

[Browse topics](../README.md)
