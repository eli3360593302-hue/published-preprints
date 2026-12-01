# A simple three-dimensional counterexample to the section-distance question

**Independently checked answer**

## Original problem

For every simple polyhedron P ⊆ R^n, every pair of vertices v,w of P, every shortest edge path v=v^0,v^1,…,v^k=w in P, and every (a,γ) ∈ R^{n+1} satisfying a v^0 < γ < a v^1 and a v^{k-1} > γ > a v^k, let v^{0,1} ∈ conv(v^0,v^1) and v^{k-1,k} ∈ conv(v^{k-1},v^k) be the points with a v^{0,1}=a v^{k-1,k}=γ, and let P'=P ∩ {x : a x=γ}. Is the vertex-edge distance d_{P'}(v^{0,1},v^{k-1,k}) bounded by O(k), with an absolute constant independent of P, n, k, a, and γ? This would improve the paper's current d(Ā)-based jump bound, which yields a quadratic 2-sum diameter bound, to a linear one.

[Section 2, Remark 1](https://arxiv.org/abs/2311.02047v2)

## Result

For every integer $m\ge 0$ there exists a rational bounded simple 3-polytope $P_m$ and a shortest 3-edge path with the required two strict crossing signs whose marked section vertices have graph distance exactly $m+2$. The same plane works throughout, and all internal vertices of the shortest path stay strictly on the upper side.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
