# Generic trivariate Gaussian log-Voronoi cells are not semialgebraic

**Independently checked answer**

## Original problem

For general positive-definite correlation matrices Σ in the 3×3 elliptope, the logarithmic Voronoi cell of Σ (all S≻0 for which Σ maximizes centered Gaussian likelihood among all positive-definite unit-diagonal matrices) is not semialgebraic.

Fix m=3 for the primary conjecture. Use all Gaussian sample covariance S in the defining positive definite space. General is the original wording. An isolated special point gives a weaker existence statement, and algebraicity over ℚ is a distinct question.

[Yulia Alexandr and Serkan Hoşten, JSC DOI 10.1016/j.jsc.2023.102256, §5.3 Conjecture 27; Alexandr thesis §5.3.8 p.116.](https://doi.org/10.1016/j.jsc.2023.102256)

## Result

Generic trivariate Gaussian log-Voronoi cells are not semialgebraic.

**Theorem.** Write the three off-diagonal entries of a positive-definite correlation matrix $\Sigma$ as $\Sigma_{12}=x,\ \Sigma_{13}=z_1,\ \Sigma_{23}=z_2$. If

$$
z_1 z_2(x-z_1z_2)\ne0 ,
$$

then the set of all $S\succ0$ for which $\Sigma$ globally minimizes
$\ell_S(C)=\log\det C+\operatorname{tr}(S C^{-1})$
over all positive-definite $3\times3$ correlation matrices $C$ is not semialgebraic over $\mathbb R$. This set of matrices $\Sigma$ is Zariski open and dense in the parameter space, which proves Conjecture 27.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
