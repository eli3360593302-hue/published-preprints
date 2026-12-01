# A Hausdorff, non-Tychonoff nowhere almost P-space

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-hausdorff-non-tychonoff-nowhere-almost-p-space-cfff717c-ad2.md)

**Independently checked answer**

## Original problem

Let X be a T_1 topological space, let C(X) be the ring of real-valued continuous functions on X, and let T''(X) be the ring of all real-valued functions on X that are continuous on some dense cozero set coz(f)={x in X:f(x) != 0} of X, where f belongs to C(X). Write chi_{\{p\}} for the characteristic function of {p}. Call X a nowhere almost P-space when chi_{\{p\}} belongs to T''(X) for every p in X. The conclusions that nonzero minimal ideals of T''(X) have the stated singleton-support form and that Soc(T''(X)) consists exactly of functions nonzero on at most finitely many points are proved for Tychonoff spaces and also hold for nowhere almost P-spaces. Does there exist a nowhere almost P-space that is not Tychonoff?

[Remark 3.6](https://arxiv.org/abs/2502.15358)

## Result

Take $X=\mathbb R$ with the $K$-topology: use as a basis all Euclidean open intervals and their differences with $K=\{1/n:n\ge1\}$. The usual interval basis is included, so this topology is Hausdorff and the identity map to Euclidean $\mathbb R$ is continuous. Each nonempty basic open set contains more than one point (intervals minus the countable set $K$ do), so no point is isolated. For every $p\in X$, the continuous function $x\mapsto x-p$ has dense cozero set $X\setminus\{p\}$, and $\chi_{\{p\}}$ vanishes on it. This gives exactly $\chi_{\{p\}}\in T''(X)$ for every $p$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
