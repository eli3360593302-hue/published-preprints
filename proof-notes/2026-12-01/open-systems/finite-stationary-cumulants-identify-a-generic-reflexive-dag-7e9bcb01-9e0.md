# Finite stationary cumulants identify a generic reflexive DAG

[Research question card](../../../problems/open-systems/finite-stationary-cumulants-identify-a-generic-reflexive-dag-7e9bcb01-9e0.md)

## Original problem

For each p, are arbitrary p-vertex reflexive DAGs generically structurally identifiable in the non-Gaussian graphical discrete Lyapunov model from some finite number of orders of stationary cumulants?

Reflexive DAGs on the same labelled p vertices, all stable transition matrices with prescribed structural entries, independent non-Gaussian noise coordinates independent over time, all moments and moment determinacy as in source, and their finite-coordinate Lebesgue-generic definition. Different candidates may have different noise laws.

[Explicit open question after Theorem 3.0.1, Section 3, Definitions 1.0.1 and Remark 1.0.1, Assumption 1.0.1, Eq. (13), Appendix B.2](https://arxiv.org/html/2610.25935v1#S3)

## Result

Yes. For every $p\ge2$, the stationary cumulants of orders $2,\dots,K$, with

$$
K=\max\{p^2,\,2p+1\},
\tag{1}
$$

give pairwise disjoint generic structural images of all reflexive DAGs on $p$ vertices. The exceptional sets can be taken to be finite unions of proper polynomial zero sets in the edge parameters and innovation cumulants of these same orders. The case $p=1$ is trivial. The source's distributional assumptions are sufficient, and the proof only uses finite moments through order $K$.

## Proof and verification

**Original question.** Luo and Robeva, [arXiv:2610.25935v1 §3, immediately after Theorem 3.0.1](https://arxiv.org/html/2610.25935v1#S3), ask whether generic structural identifiability of reflexive DAGs can be achieved from finitely many stationary cumulants of their non-Gaussian graphical discrete Lyapunov model. We use the finite-coordinate genericity convention in their Definition 1.0.1 and Remark 1.0.1. A reflexive DAG here has all self-loops and is acyclic after deleting the self-loops, and the vertices are labeled.

**Scope.** Yes. For every \(p\ge2\), the stationary cumulants of orders \(2,\dots,K\), with
\[
K=\max\{p^2,\,2p+1\},
\tag{1}
\]
give pairwise disjoint generic structural images of all reflexive DAGs on \(p\) vertices. The exceptional sets can be taken to be finite unions of proper polynomial zero sets in the edge parameters and innovation cumulants of these same orders. The case \(p=1\) is trivial. The source's distributional assumptions are sufficient, and the proof only uses finite moments through order \(K\).

## 1. Stationary tensors and source ratios

Write the model as \(X_t=AX_{t-1}+\varepsilon_t\), with \(A\) Schur-stable and nonzero patterns prescribed by the graph, where \(A_{vu}\) corresponds to \(u\to v\). The innovations are independent over time and their coordinates are independent. Their order-\(k\) cumulants are \(\omega^{(k)}_u\). Means can be dropped when considering orders at least two. For the stationary order-\(k\) tensor \(T^{(k)}\),
\[
T^{(k)}=\sum_{u\in V}\omega^{(k)}_u
               \sum_{j=0}^\infty(A^j e_u)^{\otimes k}.
\tag{2}
\]
In finite dimension the powers of a Schur-stable matrix are bounded by \(C\rho^j\) for some \(\rho<1\), so the stationary series converges in \(L^K\). Multilinearity, independence, and continuity of its cumulant polynomials give (2). Equivalently the sum uses the inverse \(I-A^{\otimes k}\), so its entries are rational functions of the edge parameters and the noise cumulants, with nonzero denominator throughout the stable domain.

For a source \(u\) in a graph of size \(r\), permute it first and write \(A=\begin{pmatrix}a&0\\b&C\end{pmatrix}\). Here \(a=A_{uu}\) and \(C\) is the transition matrix on the other vertices. For \(v\ne u\), equation (2) gives the source's ratio as in Eq. (13):
\[
R_{v/u}^{(k)}
 =\frac{T^{(k)}(v,u,\ldots,u)}{T^{(k)}(u,\ldots,u)}
 =(1-a^k)(I-a^{k-1}A)^{-1}_{vu}
 =\chi_v(a^{k-1}) .
\tag{3}
\]
These formulae are used at measured orders only where the diagonal denominator is nonzero. The last equality follows by inverting the source block:
\[
f_v(z)=(I-zA)^{-1}_{vu}
       =\frac{z[(I-zC)^{-1}b]_v}{1-a z},\qquad
\chi_v(z)=(1-a z)f_v(z).
\tag{4}
\]
Thus \(\chi_v=P_v/Q\) where \(\deg P_v,\deg Q\le r-1\), \(P_v(0)=0\), and \(Q(0)=1\). The denominator \(Q(z)=\det(I-zC)\) is nonzero for \(|z|<1\).

## 2. A correct finite generic source test

For \(r\ge2\), put \(k_0=2r+1\). Consider the \(2r\) rational functions
\[
\left(\frac{P(a^{k-1})}{Q(a^{k-1})}\right)_{2\le k\le k_0}
\]
of \(2r-1\) formal variables: the \(r-1\) nonconstant coefficients of each of \(P,Q\) and the parameter \(a\), with \(P(0)=0,Q(0)=1\). They satisfy some nonzero polynomial relation \(g_r\) by algebraic dependence over \(\mathbb R\). The relation is valid on every source vector (3), since its denominators are nonzero there. One may compute a polynomial \(g_r\) by eliminating the common-denominator equations, or by increasing the degree of candidate relations and solving the linear dependence equations after clearing denominators.

Test whether \(g_r((R_{v/u}^{(k)})_{2\le k\le k_0})=0\) for **every** \(v\ne u\). Any source passes, including an isolated one. For a nonsource \(u\), let \(w\ne u\) be a parent. There is no path from \(u\) to \(w\). In the mixed numerator with one \(w\), the summand with source of innovation \(u\) is therefore zero in (2), while the pure \(u\) denominator receives the coefficient \(1/(1-A_{uu}^k)\) of \(\omega_u^{(k)}\). Consequently
\[
R_{w/u}^{(k)}
   =\frac{\alpha_k}{\beta_k\omega_u^{(k)}+\gamma_k},\qquad
\beta_k=(1-A_{uu}^k)^{-1},
\tag{5}
\]
where \(\alpha_k,\gamma_k\) do not depend on any of the \(u\)-noise coordinates \(\omega_u^{(2)},\dots,\omega_u^{(k_0)}\). The mixed numerator \(\alpha_k\) is not identically zero. For a same-graph witness choose all allowed edge and loop coefficients small and strictly positive, and each innovation a centered exponential. The term in (2) from innovation coordinate \(w\) at time \(j=1\) is then strictly positive because \(A_{ww}>0,A_{uw}>0\); all terms are nonnegative. For these fixed non-\(u\) parameters, varying the \(2r\) formal \(u\)-noise cumulants independently near the witness gives a full-rank diagonal Jacobian of (5). Its image contains a nonempty open set. A nonzero polynomial \(g_r\) cannot vanish on that entire image. Therefore, after clearing denominators, the test for \(w\) is a nonzero polynomial condition on the full parameter space of the nonsource graph. Failure of the source characterization is confined to a proper algebraic subset of the finite-coordinate chart. The diagonal denominator in (3) is itself a nonzero rational function for every vertex and measured order, because of the coefficient \(\beta_k\) of its own noise cumulant; discard its zero set also.

This is the parent-witness argument of the source's Appendix B.2 with the quantifier needed for the proof. Testing only one \(v\ne u\) could accept a nonsource solely because an unrelated vertex gives a zero ratio, which is also a source ratio. The all-\(v\) test follows from the same argument and prevents this possibility.

## 3. A finite comparison of two source-ratio sequences

Suppose two stable reflexive DAG models on the same \(r\) vertices have identical measured cumulants, and \(u\) is a source in both. Use tildes for the second model. Discard zero self-loop parameters in both models as a proper polynomial exception. For each \(v\ne u\) the equality of ratios at orders \(2,\dots,K\) gives
\[
P_v(a^{k-1})\,\widetilde Q(\widetilde a^{k-1})
-\widetilde P_v(\widetilde a^{k-1})\,Q(a^{k-1})=0 .
\tag{6}
\]
As a bivariate polynomial in \(a^{k-1}\) and \(\widetilde a^{k-1}\), the left side has degree at most \(r-1\) in each variable, and its constant coefficient is zero. Thus (6), as a function of \(k\), is a sum over at most \(r^2-1\) exponential sequences \((a^i\widetilde a^j)^{k-1}\). All bases are nonzero. Combine repeated bases, of whatever sign, before forming the Vandermonde matrix. A sum of \(L\) distinct nonzero bases evaluated at exponents \(1,\ldots,L\) has full-rank coefficient matrix, as the usual Vandermonde matrix times an invertible base diagonal. Since \(K\ge r^2\), the finite observed equalities force every combined coefficient to vanish. Therefore the two formal source sequences (3) agree for every integer \(k\ge2\), even at unobserved orders where one would not divide by the actual diagonal cumulant.

Either all \(\chi_v\) vanish in both models, or some \(\chi_v\) is nonzero in each. Indeed, any nonzero rational function regular at zero cannot vanish on all of the distinct points \(a^{k-1}\) accumulating at zero. By (4), the identically zero case means \(b=0\) in both models, so \(u\) is isolated and can be dropped. We assume each allowed coefficient on a structural edge is nonzero, another proper polynomial exception.

For a nonzero \(\chi_v\), let \(d_v\ge1\) be its order of vanishing at zero. For large \(k\) the corresponding ratios are nonzero and
\[
\lim_{k\to\infty}\frac{\chi_v(a^k)}{\chi_v(a^{k-1})}=a^{d_v}.
\tag{7}
\]
Since \(\chi'_v(0)=A_{vu}\), a child of \(u\) has \(d_v=1\), and there is at least one because \(u\) is a non-isolated source. The limits of largest absolute value across the nonzero sequences are therefore all equal to the signed value \(a\). This is the larger-magnitude comparison dictated by the source's Eq. (14): \(|a|^{d}\) decreases as \(d\) increases. Equation (6) makes all corresponding limits equal in the two models, so \(a=\widetilde a\). The common infinite rational values now lie at the same distinct points \(a^{k-1}\). Hence \(\chi_v=\widetilde\chi_v\) for every \(v\ne u\), since their cross-multiplied polynomials have infinitely many roots. Formula (4), together with \(f_u(z)=1/(1-a z)\), gives equality of the entire formal transfer columns \((I-zA)^{-1}e_u\) and \((I-z\widetilde A)^{-1}e_u\). In particular their first coefficients show that the source has exactly the same outgoing edges in the two graphs.

## 4. Peeling with finite-coordinate exceptions

For every measured order \(k\), the source's noise cumulant is \((1-a^k)T^{(k)}(u,\ldots,u)\). The transfer column just recovered is the generating function of the vectors \(A^j e_u\). Thus equation (2) gives the same entire contribution from innovation \(u\) in both models, at each measured order. Subtract it and restrict the tensor to the other vertices. The remaining terms are exactly the stationary cumulants for the induced subgraph model with its original remaining noise laws: the source receives no input from these vertices, so every vector \(A^j e_v\) with \(v\ne u\) has zero \(u\)-coordinate and its restriction is \(C^j e_v\). If the source was isolated, restricting alone removes its contribution. Stability persists on restriction because the original graph is triangular in some topological order and its induced subgraphs retain subsets of the diagonal loop weights.

For each full candidate graph, impose the tests and nonzero conditions above for every nonempty induced subgraph of size at least two, using the same global \(K\) from (1). Each exception on an induced subgraph is a zero set of a nonzero polynomial in a subset of the original parameters and remains proper on pullback. There are finitely many subgraphs and finitely many orders at every subgraph. Thus the full exceptional set is Lebesgue null in the source's finite-coordinate parameter space. The genericity conditions have nonvacuous meaning for actual noise laws: at any finite \(K\), fixed sufficiently many distinct atoms on both sides of zero with strictly positive probabilities and mean zero provide an open set of possible moments of orders \(2,\dots,K\), by Vandermonde rank on the affine space of probability weights. The polynomial change to cumulants is triangular and invertible in these finite coordinates. These laws are non-Gaussian and moment determinate.

Take any two candidates outside their respective exceptions with the same \(T^{(2)},\dots,T^{(K)}\). Section 2 identifies exactly the same set of sources from these tensors. Choose a common source, apply §3, and peel as just proved using only the equality of the measured cumulants. The two reduced models share the exact retained tensors and remain outside their fixed exceptions. Iterate to one vertex. Every outgoing edge of each peeled source was determined and no edge entered it from the remaining vertices; self-loops are prescribed by reflexivity. The graphs are equal. This proves pairwise disjointness in exactly the finite-coordinate sense of Remark 1.0.1.

**Prior and scope.** [Luo–Robeva v1 §3](https://arxiv.org/html/2610.25935v1#S3) proves the infinite-order result and [§4](https://arxiv.org/html/2610.25935v1#S4) gives order 5 for reflexive directed trees. Its source-ratio and peeling structure is retained here. The structural finite bound comes from cross-multiplying the bounded-degree source-block rational functions and applying Vandermonde before any passage to unobserved orders. [Recke et al.](https://arxiv.org/abs/2601.21818) address parameter identifiability conditional on the graph and associated special cases. Exact identifier, title, author and public repository searches yielded no direct finite-order solution over all reflexive DAGs. The bound (1) is sufficient; this proof does not optimize it.
