# Shubin ends impose the exact exterior Cauchy boundary condition

[Research question card](../../../problems/quantum-information/shubin-ends-impose-the-exact-exterior-cauchy-boundary-condition-ae50123c-899.md)

## Original problem

Let M be a connected non-compact manifold with a compact subset K such that M\setminus K is diffeomorphic to a finite disjoint union \bigsqcup_i(R^n\setminus K_i), with each K_i\subset R^n compact. Let D be an order-m differential operator on M acting on vector bundles that are trivial on M\setminus K, assume that D is elliptic of order m at every point, and assume that, on the i-th Euclidean end R^n\setminus K_i, D extends to an order-m differential operator D_i on R^n with trivial bundles that is elliptic in Shubin's sense. Does this endwise Shubin-elliptic extendability impose an elliptic boundary condition for the restriction of D to the compact core K, possibly after replacing K by a larger compact subset?

[Section 2.3, Extending index theorems to non-compact manifolds, Example 2.4](https://arxiv.org/abs/2511.06375v1)

## Result

The endwise Shubin ellipticity hypothesis in Magnus Fries, [arXiv:2511.06375v1, §2.3 Example 2.4, final paragraph](https://arxiv.org/html/2511.06375v1#S2.SS3), for an arbitrary order-$m$ elliptic differential operator on the stated finite-end manifold. After enlarging the compact core, the Cauchy data of genuinely homogeneous exterior solutions on the natural Shubin domain define an elliptic pseudodifferential boundary condition on the core. The index of the resulting realization is the original global index. No self-adjointness, index-zero assumption on the model, product collar, or unique continuation assumption is required. This answers the source's existence of an induced elliptic boundary condition. It also specifies which boundary data to use.

## Proof and verification

**Scope.** The endwise Shubin ellipticity hypothesis in Magnus Fries, [arXiv:2511.06375v1, §2.3 Example 2.4, final paragraph](https://arxiv.org/html/2511.06375v1#S2.SS3), for an arbitrary order-\(m\) elliptic differential operator on the stated finite-end manifold. After enlarging the compact core, the Cauchy data of genuinely homogeneous exterior solutions on the natural Shubin domain define an elliptic pseudodifferential boundary condition on the core. The index of the resulting realization is the original global index. No self-adjointness, index-zero assumption on the model, product collar, or unique continuation assumption is required. This answers the source's existence of an induced elliptic boundary condition. It also specifies which boundary data to use.

For order zero, if included, pointwise invertibility and the Shubin lower bound give a bounded inverse on the ends, while compactness controls the inverse over the core. The trace condition is empty and the index is zero. Below assume that the order is positive.

## 1. An inverse with its defects supported on the discarded side

For one end write \(P=D_i\) on \(\mathbb R^n\) with its given trivial bundles, and \(Q^s\) for the Shubin Sobolev scale. Global Shubin ellipticity gives a parametrix \(B\) of order \(-m\) with Schwartz remainders and yields Fredholm \(P:Q^s\to Q^{s-m}\) for every \(s\); the kernel and the distributional adjoint kernel are finite-dimensional Schwartz spaces. These are the standard global parametrix and regularity theorems in Shubin, *Pseudodifferential Operators and Spectral Theory*, Ch. IV, cited concretely as Theorem 25.3 by Fries in Example 2.4 before (2.2).

Choose \(F:\mathbb C^c\to C_c^\infty(\mathbb R^n;\text{target})\) projecting isomorphically onto the cokernel of \(P\), and \(E:C^\infty(\mathbb R^n;\text{source})\to\mathbb C^k\) given by compactly supported smooth test functions whose evaluations restrict to an isomorphism on \(\ker P\). Here \(k=\dim\ker P\), \(c=\dim\ker P^*\). Such choices exist because compactly supported test functions separate either finite-dimensional subspace of distributions. A finite list suffices, so their supports are all inside some ball; no unique continuation is used. Global ellipticity makes the same choices valid for every \(s\), with \(F\) paired against the same distributional adjoint kernel. Then
\[
 \mathcal P=\begin{pmatrix}P&F\\ E&0\end{pmatrix}:
 Q^{s}\oplus\mathbb C^c\longrightarrow Q^{s-m}\oplus\mathbb C^k
\]
is invertible. Given the two output components, the first determines the \(F\)-coefficient by the cokernel, the solvable part determines the function modulo \(\ker P\), and the second determines the missing kernel component. The inverse is bounded and consistent on the scale. Denote its upper-left block by \(G\), its upper-right by \(U\), and its lower-left by \(V\). Then \(PG=1-FV\) and \(GP=1-UE\). If \(PB=1-R\) with Schwartz remainder \(R\), it follows that \(G=B+GR-UEB\); both correction terms are smoothing. Indeed \(R\) gains arbitrary Shubin order, \(G\) is bounded on every order, and the columns of \(U\) and the functionals in \(EB\) are Schwartz by elliptic regularity and the mapping properties of \(B\). In particular locally \(G\) has the usual elliptic parametrix symbol. In a collar its action on boundary distributions is that of a classical local differential-operator parametrix modulo a smooth kernel. This last fact only uses that the given operator is differential near the collar, so a classical local parametrix there can also be used to compute the boundary symbol.

Enlarge the end cutoff to a sphere \(\Sigma\) containing \(K_i\) and the supports of \(F,E\) strictly inside. Let \(\Omega\) be its exterior, \(r_\Omega\) restriction and \(e_\Omega\) extension by zero as a distribution. Write \(Q^{m}(\Omega)\) for the restrictions of \(Q^{m}\), with the quotient norm. Use the full jet trace \(\gamma=(\gamma_0,\dots,\gamma_{m-1})\) with a common normal coordinate through \(\Sigma\) on both sides and space
\[
 \mathcal H(\Sigma)=\bigoplus_{j=0}^{m-1}H^{m-j-1/2}(\Sigma;\text{source}|_\Sigma).
\]
The trace is surjective and has a bounded right inverse supported in a compact exterior collar by the usual jet trace theorem; there Shubin and ordinary Sobolev norms are equivalent. There is an associated boundary source \(J\), defined on such jets, with
\[
 P(e_\Omega u)=e_\Omega(Pu)+J(\gamma u).
\]
This is the distributional differentiation rule for zero extension, as seen by each term of the differential expression in a collar. Vanishing all the jets makes the extension have no jump terms. General jets give a finite sum of normal derivatives of surface delta with tangential differential coefficients. The identity extends from smooth \(u\) to \(Q^m(\Omega)\) by continuity into negative orders, and \(E(e_\Omega u)=0\) by support. The input \(J(\gamma u)\) is therefore in a sufficiently negative Shubin order for the block inverse.

## 2. Exact exterior Poisson and Calderón operators

For \(h\in\mathcal H(\Sigma)\) and \(f\in L^2(\Omega)\) define
\[
 Lh=r_\Omega GJh,\qquad R_\Omega f=r_\Omega G e_\Omega f .
\]
The first expression is in \(Q^m(\Omega)\): with a bounded exterior collar lift \(w\) of \(h\), exact inversion of \(\mathcal P(e_\Omega w,0)\) gives
\[
 Lh=w-R_\Omega(Pw).
\]
The second map is bounded into \(Q^m(\Omega)\) directly from the global inverse. Since \(F\) is supported on the inside, the upper equation \(PG=1-FV\) gives \(PLh=0\) and \(P R_\Omega f=f\) on \(\Omega\). Conversely every \(u\in Q^m(\Omega)\) with \(Pu=0\) is \(L\gamma u\), by inversion of \(\mathcal P(e_\Omega u,0)\). In particular the exterior homogeneous trace has zero kernel. Thus \(C_\Omega=\gamma L\) is a bounded projection on \(\mathcal H\) whose range is exactly the Cauchy data of the prescribed exterior solutions. This conclusion uses the stabilization on the inside only.

For completeness, the symbol of \(C_\Omega\) is the exterior Calderón symbol. This is the local Seeley layer construction \(\gamma r_\Omega GJ\) of the Calderón matrix. In the full jet formulation, its entry from the \(j\)-th input to the \(l\)-th output has order \(l-j\). The standard construction uses the inverse normal principal polynomial and the one-sided trace, and handles higher order systems, for example in [Grubb, *Distributions and Operators*, Ch. 11, The Cauchy data spaces](https://web.math.ku.dk/~grubb/dist11n.pdf). Here the same calculation applies unchanged because the kernel of \(G\) at the collar is a local differential-operator parametrix modulo a smooth kernel. To identify the range and the sign of the principal projection explicitly, freeze a point and a nonzero tangential frequency. The normal principal polynomial has no real zeros by ellipticity and has invertible leading coefficient. Its solutions decaying on the positive and negative half-lines have full-jet spaces \(V_{\rm ext}\) and \(V_{\rm int}\); they are complementary by the stable/unstable splitting of the companion system. The inverse normal Fourier multiplier applied to the layer source for arbitrary jump \(h=h_{\rm ext}+h_{\rm int}\) is the piecewise exponentially decaying solution having exterior jet \(h_{\rm ext}\) and interior jet \(-h_{\rm int}\). Its distributional jump gives precisely the layer source by the zero-extension identity. Uniqueness follows from the absence of real roots. The exterior trace is hence the projection onto \(V_{\rm ext}\) along \(V_{\rm int}\). This argument is in the common normal coordinate, so it introduces no sign mismatch between the full jets on the two sides. With the usual order reductions on \(\mathcal H\), this is an order-zero pseudodifferential projection.

## 3. The compact core and the index

Apply this independently on the finitely many ends, taking the enlarged core \(K'\) and let \(C\) be the direct sum of \(C_\Omega\) along its boundary. On the core use the domain
\[
 \mathcal D_C=\{u\in H^m(K'):\ (1-C)\gamma u=0\}.
\]
The boundary-symbol map of \(1-C\) on the decaying interior jet space is the identity onto its symbol range \(V_{\rm int}\). This is the complementing condition for a pseudodifferential projection boundary condition and establishes ellipticity. Its actual trace constraint extends each allowed core trace by a unique homogeneous end solution from the Shubin class. It is thus the condition imposed by all the original ends.

There is also an exact Fredholm comparison. The global domain consists of a core \(H^m\) function and exterior \(Q^m\) functions with matching full jets. This is the piecewise Sobolev gluing theorem on a collar (equality of derivatives through \(m-1\) removes every boundary delta). Away from the collar it is the natural domain at the Shubin ends. It agrees with the global maximal \(L^2\) domain: local elliptic regularity gives \(H^m_{\rm loc}\), and for a cutoff on each end apply the global Shubin estimate to the cutoff solution. The commutator is supported in a compact collar, where it is \(L^2\) by local regularity. The converse is immediate from the mapped pieces. Smooth compactly supported approximants can be used in the weighted Sobolev domain, since the Shubin scale is the closure of Schwartz functions and cutoff/mollification then gives compact approximation. This identifies the Fredholm realization used in the source's end comparison.

For given exterior right-hand sides, \(R_\Omega f\) is a bounded particular exterior solution on each end. Lift its traces into the core by a bounded jet extension and glue. This gives a bounded right inverse of the exterior-output map of \(D\). Its kernel identifies by core restriction with \(\mathcal D_C\), with inverse given by adjoining the unique homogeneous exterior solutions \(L\gamma u\). In the resulting domain coordinates and the natural core/exterior range coordinates, the original operator is
\[
 \begin{pmatrix}D|_{\mathcal D_C}&T\\0&I\end{pmatrix}
\]
with bounded \(T\). Subtracting \(T\) times the exterior output from the core output gives a block diagonal operator. Thus its Fredholm index is exactly the index of the compact elliptic realization. The condition itself needs only that the cut be outside a sufficiently large compact set on each end, with no modification of \(D\) there.

## Prior comparison

The original Example 2.4 receives its global Fredholmness and topological index comparison from the model operators; it expressly leaves the induced compact-core boundary condition as an expectation. Classical Seeley/Grubb gives the local layer symbol and compact boundary calculus. [Fritzsch–Grieser–Schrohe, arXiv:2006.04645, Theorem 1](https://arxiv.org/abs/2006.04645) constructs the genuine projector at fibred cusp ends with its own smooth end structure and normal-family hypotheses. These are not included in the original general Shubin hypothesis. [Lyko, arXiv:2602.22748](https://arxiv.org/abs/2602.22748) treats uniformly elliptic boundary realizations and their \(K\)-homology with bounded geometry. It does not identify the end-induced Cauchy subspace for the source's arbitrary globally elliptic Shubin models. The indexed author/2026 preprint/GitHub/Lean checks revealed no same-contract end construction. The extra step is using the actual full-space Shubin Fredholm inverse augmented by finite-dimensional tests and inputs strictly behind the enlarged cutoff, obtaining the exact exterior Poisson identity and index transfer rather than only a principal-symbol boundary projector.
