# Counterexample to Kolekar's Conjecture 6.10

[Research question card](../../../problems/paths-and-posets/counterexample-to-kolekar-s-conjecture-6-10-19214de6-0ce.md)

## Original problem

Can the exact Schur support of each ribbon-decomposition Temperley–Lieb immanant be specified by integer upper bounds on all coordinate subset sums, indexed by subsets of [ℓ]?

Every skew shape compatible with the chosen infinite ribbon R, ℓ components in the ribbon decomposition, any basis diagram τ in TL_ℓ(2), all partitions of the size of the original skew shape as in the displayed formula, treating zeros by padding coordinates.

[Neil Kolekar, On Support of Temperley–Lieb Immanants of Ribbon Decomposition Matrices, 2026-09-15, §6.3 Conjecture 6.10 (printed p. 27), Def. 2.4 / Remark 2.5, Theorem and Remark 2.18–2.19](https://yau-assets.yau-science-awards.org/upload/202611/05/c205255f148a489a904e9934276c9a86.pdf#page=29)

## Result

Conjecture 6.10 fails in its entire stated partition domain already for $\ell=2$, a vertical infinite ribbon, and the determinant Temperley–Lieb basis diagram. Only indexing subsets of $[\ell]$ leaves legally quantified partitions that satisfy even the sharp bounds. The witness does not address whether a row-oriented Jacobi–Trudi version, or a version with sufficiently many coordinates for arbitrary orientations, holds for all types.

## Proof and verification

Primary contract: Neil Kolekar, [*On Support of Temperley–Lieb Immanants of Ribbon Decomposition Matrices*](https://yau-assets.yau-science-awards.org/upload/202611/05/c205255f148a489a904e9934276c9a86.pdf#page=29), dated September 15, 2026, §6.3 Conjecture 6.10 (printed p. 27). The formula ranges over partitions $\nu\vdash|\lambda/\mu|$ and uses an upper bound $\sum_{i\in I}\nu_i\leq c(I)$ for each $I\subseteq[\ell]$. Parts after the length of a partition are zero. The number $\ell$ is the matrix order from the ribbon decomposition (§2.2, Definition 2.4). The witness below also has exactly $\ell$ ordinary rows, so choosing that meaning of shape length does not exclude it.

**Scope.** Conjecture 6.10 fails in its entire stated partition domain already for $\ell=2$, a vertical infinite ribbon, and the determinant Temperley–Lieb basis diagram. Only indexing subsets of $[\ell]$ leaves legally quantified partitions that satisfy even the sharp bounds. The witness does not address whether a row-oriented Jacobi–Trudi version, or a version with sufficiently many coordinates for arbitrary orientations, holds for all types.

## 1. Exact witness

Take the straight shape $\lambda=(2,2)$, $\mu=\varnothing$, and let $R$ be the infinite vertical column. The two intersections with the tiling by columns are single two-cell intervals, so the shape is compatible and $\ell=2$. This is the dual Jacobi–Trudi case named in Remark 2.5. Its matrix, up to the simultaneous indexing convention, is
\[
\begin{pmatrix}e_2&e_3\\ e_1&e_2\end{pmatrix}.
\]
Take the trivial Temperley–Lieb diagram $\tau_0$ of Remark 2.19. Equivalently, in $\operatorname{TL}_2(2)$ the identity diagram has coefficients $1$ in $\sigma(\mathrm{id})=1$ and $-1$ in $\sigma((12))=t_1-1$. Thus its immanant is the determinant $e_2^2-e_3e_1=s_{(2,2)}$, and the support consists of the single partition $\eta=(2,2)$.

Any representing bounds $c(I)$ must include $\eta$, so they satisfy $c(\varnothing)\geq0$, $c(\{1\})\geq2$, $c(\{2\})\geq2$, and $c(\{1,2\})\geq4$. But $\nu=(2,1,1)\vdash4$ has corresponding subset sums $0,2,1,3$. It satisfies all four bounds and is absent from the Schur support. Consequently no possible family of integer bounds works.

## 2. Uniform size obstruction

The same construction works with the $m\times m$ square and the vertical column ribbon for each $m\geq2$. Its matrix order is $m$ and the trivial type gives the singleton support $(m^m)$. The missing partition
\[
 \nu=(m^{m-1},m-1,1)\vdash m^2
\]
has each of its first $m$ coordinates at most the corresponding coordinate of $(m^m)$. Hence it obeys every upper subset bound from $[m]$ accepted by the latter. In this singleton example adding coordinate $m+1$ would let one recover the actual support, by requiring $\nu_{m+1}=0$ and $\nu_i\leq m$ for $i\leq m$, together with the fixed weight.

A proposed restricted right side with $\ell(\nu)\leq\ell$ removes the particular missing partition, but also cannot describe the *full* support in general when a compatible column decomposition has fewer columns than nonempty rows. For example, the vertical ribbon decomposition of $(2,2,2)$ again has two components and the trivial type support is the singleton $(2,2,2)$. The literal counterexample in §1 has both dimensions exactly two and uses the original unmodified candidate set. No claim about an amended conjecture in which both sides are restricted to partitions with at most $\ell$ parts is needed.

## 3. Evidence and source boundary

The proof uses original Definition 2.4, the dual Jacobi–Trudi specialization in Remark 2.5, and the determinant type in Remark 2.19. [Nguyen–Pylyavskyy arXiv:2605.12880v4](https://arxiv.org/abs/2605.12880) gives the general positive coefficient model and includes matrix orientations beyond rows. Ordinary Horn inequalities in a sufficiently long ambient coordinate vector do not assert the specific dimension-restricted formula in §6.3. The literature, original author/institutional posting, arXiv version, GitHub/issue/PR and Lean searches located no explicit earlier answer to this conjecture. The V4 dual query returned a local timeout/pending and is not evidence of a negative search. No finite enumeration is required for the counterexample.
