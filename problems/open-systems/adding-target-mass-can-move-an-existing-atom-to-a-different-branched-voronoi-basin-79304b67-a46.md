# Adding target mass can move an existing atom to a different branched Voronoi basin

**Independently checked answer**

## Original problem

Fix d ≥ 1, α ∈ (0,1), N ≥ 2, and distinct sites X = {x_1,...,x_N} ⊂ R^d. Does there exist a pair of finite positive measures ν ≤ ν' on R^d such that, if μ = ∑_{i=1}^N m_i δ_{x_i} and μ' = ∑_{i=1}^N m'_i δ_{x_i} are mass-optimal quantizers for ν and ν', respectively—meaning d^α(μ,ν) = inf{d^α(σ,ν) : spt σ ⊆ X}, and analogously for μ'—and P ∈ TP(μ,ν) and P' ∈ TP(μ',ν') are optimal traffic plans, then for some i the corresponding branched Voronoi basin Bas(P,x_i) = spt((e_∞)#P^{x_i}) is not contained in Bas(P',x_i) = spt((e_∞)#(P')^{x_i})? Here P^{x_i} denotes the restriction of the traffic plan to curves starting at x_i, and ν ≤ ν' means ν(A) ≤ ν'(A) for every Borel set A.

[Remark 4.5](https://arxiv.org/abs/2309.08677)

## Result

A component from one site delivering mass $m$ to a single point $t$ has cost at least $m^\alpha|S-t|$, attained by a single straight segment. The lower bound follows also by retaining only those paths, using monotonicity of the rectifiable $\alpha$-mass under a subplan, and bounding their total arclength from below by $m|S-t|$ with multiplicity at most $m$. Consequently all optimizers for $\nu$ send its atom from $A$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
