# Parabolic-only control needs two transport derivatives for zeroth-order coupling

[Research question card](../../../problems/open-systems/parabolic-only-control-needs-two-transport-derivatives-for-zeroth-order-coupling-563013f8-287.md)

## Original problem

Let \mathbb T=\mathbb R/(2\pi\mathbb Z), let ω⊂\mathbb T be a nonempty open set, and let ℓ(ω) denote the supremum of the lengths of connected components of \mathbb T\setminus ω. Fix real constants d>0, a'≠0, k_{12}≠0 and arbitrary real constants a_{21}, a_{22}, k_{11}, k_{21}, k_{22}, and fix T>ℓ(ω)/|a'|. Consider the periodic system ∂_t h+a'∂_x h+k_{11}h+k_{12}p=0, ∂_t p-d∂_x^2p+a_{21}∂_x h+a_{22}∂_x p+k_{21}h+k_{22}p=1_ω u on (0,T)×\mathbb T, with real scalar control u∈L^2((0,T)×ω), extended by zero outside ω. Every initial state in H^2(\mathbb T)×L^2(\mathbb T) can be driven to (h(T),p(T))=(0,0), whereas some initial states in L^2(\mathbb T)×L^2(\mathbb T) cannot. Does every initial state (h(0),p(0))∈H^1(\mathbb T)×L^2(\mathbb T) admit such a control, or, as conjectured, does there exist an initial state in this intermediate space that cannot be driven to zero?

[Section 5.1, Control properties of 2 × 2 systems: statements](https://arxiv.org/abs/2301.00471v1)

## Result

Proposition 5.2 explicitly places the $H^2$ sufficient branch at $a_{12}=0,\ k_{12}\ne0$. The following paragraph refers to that branch using $a_{21}=0,\ k_{21}\ne0$, also in the preprint. The stated $H^1$ question for the zeroth-order-input branch is settled for all $a_{21},k_{21}$ by (1), including $a_{21}=0,k_{21}\ne0$. Reading only the printed restriction on $a_{21},k_{21}$ without imposing the stated branch cannot give a universal negative answer, since the proposition itself proves control for every $H^1\times L^2$ datum when $a_{12}\ne0$ and $k_{12}\ne0$. The modal criterion handles both index readings.

Koenig–Lissy, [arXiv:2301.00471v1, §5.1, following Proposition 21](https://arxiv.org/html/2301.00471v1#S5.SS1), retained after Proposition 5.2, p. 31, in the [published 2026 paper](https://doi.org/10.5802/aif.3787). For the parabolic-only control problem and $a_{12}=0,\ k_{12}\ne0$, arbitrarily long finite time and even whole-torus $L^2$ control cannot null-control any $L^2\times L^2$ initial pair whose first coordinate lies outside $H^2$. By Proposition 5.2, for the stated local control set and $T>\ell(\omega)/|a'|$, $H^2\times L^2$ is exactly the space of controllable data. The printed indices in the follow-up paragraph are addressed in Section 3.

## Proof and verification

Author proof by the Sol High co-research seat. Independent review pending.

**Scope.** Koenig–Lissy, [arXiv:2301.00471v1, §5.1, following Proposition 21](https://arxiv.org/html/2301.00471v1#S5.SS1), retained after Proposition 5.2, p. 31, in the [published 2026 paper](https://doi.org/10.5802/aif.3787). For the parabolic-only control problem and \(a_{12}=0,\ k_{12}\ne0\), arbitrarily long finite time and even whole-torus \(L^2\) control cannot null-control any \(L^2\times L^2\) initial pair whose first coordinate lies outside \(H^2\). By Proposition 5.2, for the stated local control set and \(T>\ell(\omega)/|a'|\), \(H^2\times L^2\) is exactly the space of controllable data. The printed indices in the follow-up paragraph are addressed in Section 3.

## 1. The exact per-mode obstruction

Let \(U\) be the extension by zero of the \(L^2((0,T)\times\omega)\) control. Enlarge the permissible controls to all \(U\in L^2((0,T)\times\mathbb T)\). Writing \(X_n=(h_n,p_n)^{\mathsf T}\) in an orthonormal Fourier basis, the modal system is
\[
 \dot X_n=B_nX_n+\binom{0}{1}U_n,\qquad
 B_n=\begin{pmatrix}A_n & b_n\\ c_n&D_n\end{pmatrix},
\]
where \(A_n=-ia'n-k_{11}\), \(D_n=-dn^2-ia_{22}n-k_{22}\), \(b_n=-ia_{12}n-k_{12}\), and \(c_n=-ia_{21}n-k_{21}\). For weak as well as mild solutions the individual Fourier coefficients solve this finite-dimensional ODE, by testing against the Fourier modes.

For large \(|n|\), the two row Gershgorin disks of \(B_n\) are disjoint, since their center separation is \(d n^2+O(|n|)\) in modulus and both radii are \(O(1+|n|)\). Let \(\lambda_n\) be the eigenvalue in the disk centered at \(A_n\). The determinant identity gives
\[
 |\lambda_n-D_n|\asymp n^2,\qquad
 \lambda_n-A_n=\frac{b_n c_n}{\lambda_n-D_n}=O(1).
\]
In particular \(|\operatorname{Re}\lambda_n|\) is bounded uniformly for large \(|n|\). The normalized algebraic left eigenvector is the row
\[
 \ell_n=(1,\eta_n),\qquad \eta_n=\frac{b_n}{\lambda_n-D_n}.
\]
The second component follows from \(\ell_n B_n=\lambda_n\ell_n\) in the second column, and the first component equation follows from the determinant identity. Multiplying the modal dynamics by this row, integrating and using \(X_n(T)=0\) yields the exact range constraint
\[
 h_n(0)+\eta_n p_n(0)
   =-\eta_n\int_0^T e^{-t\lambda_n}U_n(t)\,dt .
 \tag{1}
\]
In particular the norm of each time functional in (1) is bounded by \(\sqrt T e^{CT}\), independently of \(n\), for a fixed finite \(T\). For \(a_{12}=0,\ k_{12}\ne0\), \(|\eta_n|\le C/|n|^2\), and (1) gives
\[
 |n|^2|h_n(0)|\le C_T
      \bigl(|p_n(0)|+\|U_n\|_{L^2(0,T)}\bigr)
\]
for all sufficiently large \(|n|\). Square and sum, using spatial Parseval followed by integration in time, to obtain \(h(0)\in H^2\). Neither the geometry of \(\omega\) nor a positive lower bound on \(T\) entered this implication. It holds for any \(a_{21},k_{21}\).

## 2. Sharp conclusion in the stated control geometry

A common explicit witness for all coefficients in the zeroth-order branch is
\[
 h(0,x)=\sum_{n=1}^{\infty}n^{-5/2}\cos(nx),\qquad p(0,x)=0 .
\]
It is real, mean zero, and belongs to \(H^s\times L^2\) for every \(s<2\), but not to \(H^2\times L^2\). Thus it cannot be driven to zero for any finite time, already with whole-space forcing of the parabolic component. When \(T>\ell(\omega)/|a'|\), Proposition 5.2 of the cited paper supplies exactly the converse for all \(H^2\times L^2\) data using the specified local control support.

The same calculation also tightens the neighbouring first-order branch of Proposition 5.2. For \(a_{12}\ne0\), \(|\eta_n|=O(1/|n|)\), hence \(h(0)\in H^1\) is necessary. If \(k_{12}=0\) the zero Fourier mode has \(\dot h_0=-k_{11}h_0\) and therefore additionally requires mean zero of the initial \(h\). The relevant sufficiency statements in Proposition 5.2 now give exact spaces at the stated \(T\) in both first-order cases. For \(a_{12}=k_{12}=0\), the uncoupled transport preserves every nonzero spatial profile up to the invertible unforced evolution, consistent with its null-controllability obstruction.

## 3. Printed indices and prior range

Proposition 5.2 explicitly places the \(H^2\) sufficient branch at \(a_{12}=0,\ k_{12}\ne0\). The following paragraph refers to that branch using \(a_{21}=0,\ k_{21}\ne0\), also in the preprint. The stated \(H^1\) question for the zeroth-order-input branch is settled for all \(a_{21},k_{21}\) by (1), including \(a_{21}=0,k_{21}\ne0\). Reading only the printed restriction on \(a_{21},k_{21}\) without imposing the stated branch cannot give a universal negative answer, since the proposition itself proves control for every \(H^1\times L^2\) datum when \(a_{12}\ne0\) and \(k_{12}\ne0\). The modal criterion handles both index readings.

The published article still raises the \(H^1\) question after the proposition and proves lack of \(L^2\times L^2\) null control through a separate WKB argument. [Beauchard–Koenig–Le Balc'h](https://doi.org/10.5802/jep.127) treat control placement and coupling conditions for a related model. Lissy's later [Hybrid range inclusions](https://doi.org/10.1016/j.jmaa.2026.130909) applies its theorem to a coupled heat system with different modal evolution, while the [2026 compactness–uniqueness preprint](https://arxiv.org/abs/2611.14790) cites the original control work. No explicit same-case sharp regularity statement was located in these successor checks.

The reusable step is the left-eigenvector control overlap. A bounded-real-part branch with control overlap \(O(|n|^{-r})\) turns terminal null steering into a summable \(|n|^r\)-weighted constraint, provided that the overlap with the uncontrolled initial coordinate is normalized away from zero and the other initial components obey the corresponding lower regularity. Doing this on the enlarged whole-domain control space avoids observability costs from the local window. Local sufficiency is a separate return and here is inherited from the exact source proposition.
