# An explicit everywhere local-surjectivity threshold for real CP factors

[Research question card](../../../problems/quantum-information/an-explicit-everywhere-local-surjectivity-threshold-for-real-cp-factors-28296974-3b6.md)

## Original problem

Work over R. For positive integers d, n_1, n_2, n_3, define the order-3 CP factorization map H_CP : R^{d x n_1} x R^{d x n_2} x R^{d x n_3} -> R^{n_1 x n_2 x n_3} by H_CP(X,Y,Z) = [[X,Y,Z]], where ([[X,Y,Z]])_{ijk} = <x_i, y_j, z_k> := sum_{p=1}^{d} X_{pi} Y_{pj} Z_{pk}, with x_i, y_j, z_k the columns of X, Y, Z. Say that a map F : R^N -> R^M has the local surjection property at a point w if for every t > 0 there exists r > 0 such that F(w) + rB is contained in F(w + tB), where B denotes the closed unit ball of the relevant space (note the quantifier order: r may depend on t, and no linear rate is demanded, so this is weaker than linear openness); say F is locally surjective everywhere if this holds at every point of its domain. It is known in the matrix case that H_MF(X,Y) = X^T Y, from R^{d x m} x R^{d x n} to R^{m x n}, has the local surjection property at (X,Y) whenever d >= dim span({x_i}_{i=1}^m union {y_j}_{j=1}^n) + min{m,n}, and hence is locally surjective everywhere as soon as d >= m + n + min{m,n}. For the tensor map only two partial facts are known: H_CP has the local surjection property at the origin whenever d >= min_{i in {1,2,3}} prod_{j != i} n_j, and the degenerate map (x,Y,Z) |-> Y^T diag(x) Z on R^d x R^{d x n_2} x R^{d x n_3} is locally surjective everywhere once d >= n_2 + n_3 + min{n_2,n_3}. Question: fixing n_1, n_2, n_3, does there exist a threshold d_0 = d_0(n_1,n_2,n_3), and if so what is it explicitly, such that for every d >= d_0 the map H_CP has the local surjection property at EVERY point of R^{d x n_1} x R^{d x n_2} x R^{d x n_3}? The known obstruction is that, unlike the bilinear form x^T y, the trilinear form <a,b,c> is coordinate dependent, which blocks the change-of-basis reduction used in the matrix proof.

[Section 3.4](https://arxiv.org/abs/2410.05022)

## Result

Guan–So arXiv:2410.05022v1 §3.4 following Proposition 3.18. All three positive mode dimensions, every real factor triple, every original perturbation radius, all larger latent row counts. A sufficient explicit row threshold is proved. Its least possible value is a separate question.

## Proof and verification

**Scope.** Guan–So arXiv:2410.05022v1 §3.4 following Proposition 3.18. All three positive mode dimensions, every real factor triple, every original perturbation radius, all larger latent row counts. A sufficient explicit row threshold is proved. Its least possible value is a separate question.

[Original, §3.4, eq. (17) and the paragraph following Propositions 3.17 and 3.18](https://arxiv.org/html/2410.05022v1#S3.SS4). The original expresses the belief that some row threshold exists, with local surjectivity everywhere. It proves a threshold only at the origin and in a one-dimensional-mode model. Its matrix result uses a latent-coordinate change that does not preserve the rowwise cubic form. The present proof instead keeps the actual rowwise products. Targeted 2026-12-01 search covered the title and ID, both authors' publications (including Guan's latest tensor studies and So's survey/courses), nearest multilinear openness and Hadamard-term formulations, arXiv, journal and publication indexes, GitHub/Lean, GitLab, a research repository, and searches for this source in OpenAI/math and SECQUOIA. No exact full-domain bound covering the stated original was located. ArXiv lists only v1. Guan, Jiang & Li arXiv:2510.04647 concerns the tensor nuclear norm, rather than openness of the coordinate factorization at every base point.

## The threshold

After permuting modes let \(n_1\le n_2\le n_3\), and set
\[
 m_0=1+n_1n_2+n_1n_3+n_2n_3+2n_1+n_2+n_3,\qquad
 d_0=n_1n_2m_0 .
\]
For every \(d\ge d_0\), define \(F(X,Y,Z)_{ijk}=\sum_{r=1}^{d} X_{ri}Y_{rj}Z_{rk}\). For every point \(W=(X,Y,Z)\) and every \(t>0\), a radius \(r=r(W,t)>0\) satisfies
\[
 F(W)+r\mathbb B \ \subseteq\ F(W+t\mathbb B).
\]
Here the domain norm is the product Frobenius norm and the range norm is the tensor Frobenius norm. Changing to any other norms in these finite-dimensional spaces preserves the statement. Since the threshold can be chosen for all dimension triples after sorting, this establishes the global existence assertion with an explicit bound and returns the original fixed-base local image.

## A cubic perturbation with all lower terms zero

Restrict the base matrices to any \(m_0\) rows. Denote their columns by \(\mathbf x_i,\mathbf y_j,\mathbf z_k\in\mathbb R^{m_0}\), use \(u\odot v\) for coordinatewise multiplication, and put
\[
 L_{23}=\operatorname{span}\{\mathbf y_j\odot\mathbf z_k\},\quad
 L_{13}=\operatorname{span}\{\mathbf x_i\odot\mathbf z_k\},\quad
 L_{12}=\operatorname{span}\{\mathbf x_i\odot\mathbf y_j\},\qquad
 U_1=\operatorname{span}\{\mathbf x_i\}.
\]
We construct unit vectors \(\alpha,\beta,\gamma\) such that the three linear and three quadratic coefficient families vanish,
\[
\begin{split}
 &\alpha\perp L_{23},\qquad \beta\perp L_{13},\qquad \gamma\perp L_{12},\\
 &\alpha\odot\beta\perp\operatorname{span}\{\mathbf z_k\},\quad
 \alpha\odot\gamma\perp\operatorname{span}\{\mathbf y_j\},\quad
 \beta\odot\gamma\perp U_1 ,
\end{split}
\]
while \(\sigma=\langle\alpha\odot\beta,\gamma\rangle>0\).

Write \(r_{23}=\dim L_{23}\) and \(r_1=\dim U_1\). Pick \(\alpha\in L_{23}^{\perp}\) so that
\[
 \#\{j:\alpha_j=a_j\}\ \le r_{23}+r_1\quad\text{for all }a\in U_1 .
\]
For every index set \(I\) of size \(r_{23}+r_1+1\), the coordinate projection of \(L_{23}^{\perp}\) onto \(I\) has dimension at least \(|I|-r_{23}=r_1+1\), whereas the projected \(U_1\) has dimension at most \(r_1\). Thus equality with any projected \(U_1\) member excludes just a proper linear subspace of \(L_{23}^{\perp}\). The complement of the union of these finitely many proper subspaces is nonempty. Normalize the chosen \(\alpha\), preserving the property since \(U_1\) is linear.

Next define
\[
 V=(L_{13}+\operatorname{span}\{\alpha\odot\mathbf z_k\})^\perp,
 \qquad U=L_{12}+\operatorname{span}\{\alpha\odot\mathbf y_j\}.
\]
A vector \(\beta\in V\) satisfies its first-order constraint and the pairing with \(\alpha\) on \(Z\). The obstruction to choosing the last direction is
\[
 \alpha\odot\beta\ \in\ U+\beta\odot U_1 ,
\]
equivalently \((\alpha-a)\odot\beta\in U\) for some \(a\in U_1\). We now bound the dimension of this undesirable set. For each possible zero set \(I=\{j:\alpha_j=a_j\}\) of \(\alpha-a\), the pairs \((a,\beta)\) with this obstruction are parameterized by \(a\in U_1\) with that exact zero set, \(u\in U\), and \(|I|\) free coordinates \((\beta_j)_{j\in I}\). In the other coordinates take \(\beta_j=u_j/(\alpha_j-a_j)\). To cover the undesirable set it even suffices to ignore the necessary conditions \(u_j=0\) on \(I\). The parameter domain has dimension at most \(r_1+\dim U+|I|\le r_{23}+2r_1+\dim U\). Concretely \(a\) ranges in a relatively open subset of the affine linear set cut out by \(a_j=\alpha_j\) on \(I\), since the other equalities are excluded. Each parametrization is a smooth map on an open subset of an affine space of the stated dimension. After orthogonal projection to \(V\), its image therefore has Lebesgue measure zero in \(V\) whenever that dimension is less than \(\dim V\). This follows by covering the domain by countably many compact coordinate boxes on which the map has bounded derivative, then covering the image by scaled boxes. There are only finitely many \(I\).

The inequalities
\[
 \dim V\ \ge m_0-n_1n_3-n_3,\qquad
 r_{23}+2r_1+\dim U\ \le n_2n_3+2n_1+n_1n_2+n_2
\]
give a strict dimension gap by the choice of \(m_0\). Some \(\beta\in V\) is therefore outside the undesirable set: if \(\beta\) belongs to \(V\), projection fixes it. The undesirable set is a cone under real scalar multiplication, so normalize \(\beta\). Finally take \(\gamma\) to be the normalized orthogonal projection of \(\alpha\odot\beta\) onto \((U+\beta\odot U_1)^\perp\). It is nonzero by construction and has \(\sigma>0\). This establishes all six cancellations and the retained cubic coefficient at the original arbitrary base point, without changing any base row or passing to a nearby generic base point.

## Assembling the local image on the same rows

Let \(k=n_1n_2\) and take \(k\) disjoint groups of \(m_0\) rows, labeled \((i,j)\). In group \((i,j)\) construct the triple just proved from the base rows there, and denote its scalar by \(\sigma_{ij}\). The remaining rows are unperturbed. For tensor increment \(T\) let \(T_{ij,:}\in\mathbb R^{n_3}\), and set \(u=t/(2\sqrt k)\), \(\sigma_{\min}=\min_{ij}\sigma_{ij}>0\). In that group change the \(X\) and \(Y\) matrices by \(u\alpha_{ij}e_i^{\mathsf T}\) and \(u\beta_{ij}e_j^{\mathsf T}\), respectively, and change \(Z\) by
\[
 \gamma_{ij}\big(T_{ij,:}/(u^2\sigma_{ij})\big)^{\mathsf T}.
\]
Multilinear expansion on these same rows cancels the three first- and three second-order terms by the six displayed orthogonality conditions. The remaining change is exactly \(e_i\otimes e_j\otimes T_{ij,:}\). Each CP summand uses exactly one row from each factor with the same row index, so distinct groups have no mixed terms. The output increment is exactly \(T\).

Both \(X,Y\) perturbations have Frobenius norm \(t/2\), and the \(Z\) norm is at most \(\|T\|_F/(u^2\sigma_{\min})\). Taking \(r=t u^2\sigma_{\min}/2>0\) places all three perturbations jointly within \(t\) for every increment in \(r\mathbb B\). This is the required local surjection everywhere, including degenerate base points and every \(d>d_0\).

As a direct consequence the equality-type Clarke chain rule in the paper holds at every factor triple for locally Lipschitz outer loss at these row counts. The usual chain-rule inclusion holds because \(F\) is smooth. In the reverse direction, each sequence of differentiability points of the outer loss tending to \(F(W)\) can, after subselection, be lifted exactly to factor triples tending to \(W\) by the local-surjection result. Ordinary gradient chain rules at the lifts and continuity of \(DF\) realize the pulled-back cluster gradients. Their convex hull gives the reverse inclusion.
