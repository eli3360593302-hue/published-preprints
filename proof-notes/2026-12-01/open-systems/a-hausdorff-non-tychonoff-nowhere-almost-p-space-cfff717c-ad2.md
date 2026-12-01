# A Hausdorff, non-Tychonoff nowhere almost P-space

[Research question card](../../../problems/open-systems/a-hausdorff-non-tychonoff-nowhere-almost-p-space-cfff717c-ad2.md)

## Original problem

Let X be a T_1 topological space, let C(X) be the ring of real-valued continuous functions on X, and let T''(X) be the ring of all real-valued functions on X that are continuous on some dense cozero set coz(f)={x in X:f(x) != 0} of X, where f belongs to C(X). Write chi_{\{p\}} for the characteristic function of {p}. Call X a nowhere almost P-space when chi_{\{p\}} belongs to T''(X) for every p in X. The conclusions that nonzero minimal ideals of T''(X) have the stated singleton-support form and that Soc(T''(X)) consists exactly of functions nonzero on at most finitely many points are proved for Tychonoff spaces and also hold for nowhere almost P-spaces. Does there exist a nowhere almost P-space that is not Tychonoff?

[Remark 3.6](https://arxiv.org/abs/2502.15358)

## Result

Take $X=\mathbb R$ with the $K$-topology: use as a basis all Euclidean open intervals and their differences with $K=\{1/n:n\ge1\}$. The usual interval basis is included, so this topology is Hausdorff and the identity map to Euclidean $\mathbb R$ is continuous. Each nonempty basic open set contains more than one point (intervals minus the countable set $K$ do), so no point is isolated. For every $p\in X$, the continuous function $x\mapsto x-p$ has dense cozero set $X\setminus\{p\}$, and $\chi_{\{p\}}$ vanishes on it. This gives exactly $\chi_{\{p\}}\in T''(X)$ for every $p$.

## Proof and verification

Original: Dey–Bag–Mandal, [arXiv:2502.15358v1, Remark 3.6](https://arxiv.org/html/2502.15358v1#S3), with Definition 5.1 in §5. The existence question is answered affirmatively, even with Hausdorff separation.

Take \(X=\mathbb R\) with the \(K\)-topology: use as a basis all Euclidean open intervals and their differences with \(K=\{1/n:n\ge1\}\). The usual interval basis is included, so this topology is Hausdorff and the identity map to Euclidean \(\mathbb R\) is continuous. Each nonempty basic open set contains more than one point (intervals minus the countable set \(K\) do), so no point is isolated. For every \(p\in X\), the continuous function \(x\mapsto x-p\) has dense cozero set \(X\setminus\{p\}\), and \(\chi_{\{p\}}\) vanishes on it. This gives exactly \(\chi_{\{p\}}\in T''(X)\) for every \(p\).

The set \(K\) is closed since its complement is a union of basis sets. It does not contain zero. If \(U\) is any open neighborhood of zero and \(V\) any open set containing \(K\), then some \((-\delta,\delta)\setminus K\) lies in \(U\). Choose \(n\) with \(0<1/n<\delta\). No basic set of the form \(I\setminus K\) contains \(1/n\), so \(V\) contains a usual open interval about \(1/n\). This interval meets \((-\delta,\delta)\setminus K\), hence \(U\cap V\ne\varnothing\). Therefore \(X\) fails regularity and is not Tychonoff.

The load-bearing step is the existence of a dense cozero set missing any given point, which does not require complete regularity of \(X\). The classical \(K\)-topology gives the desired coexistence via its continuous injection into Euclidean space and lack of isolated points.

The public preprint literally poses this question. The same author team later published [On the classical ring of quotients of C(X)](https://www.tandfonline.com/doi/full/10.2989/16073606.2026.2730056), whose accessible abstract limits the corresponding characterization to Tychonoff spaces. Publisher full text was not accessible, so no priority assertion about its entire text is made. Exact phrase and author/GitHub/Lean searches did not surface a same-original counterexample in inspectable results.
