# The spectral hierarchy on the real sphere has a sharp first-order worst-case rate

[Research question card](../../../problems/open-systems/the-spectral-hierarchy-on-the-real-sphere-has-a-sharp-first-order-worst-case-rate-73bac588-79e.md)

## Original problem

Let n,d be positive integers, let p be a homogeneous real polynomial of degree 2d in n variables, and let p_min=min{p(x): x in R^n, ||x||_2=1}. Let Q(p) and M=MaxSym((x_1^2+...+x_n^2)^d) be the maximally symmetric tensor-indexed matrices representing p and (x_1^2+...+x_n^2)^d, respectively; for every integer r>=d, set Q_r(p)=Pi_r(Q(p) tensor I_n^(tensor(r-d)))Pi_r and M_r=Pi_r(M tensor I_n^(tensor(r-d)))Pi_r, where Pi_r is the orthogonal projection onto the symmetric subspace of (R^n)^(tensor r), and define spec_r(p)=max{nu in R: Q_r(p)-nu M_r is positive semidefinite}. The known general estimate gives p_min-spec_r(p)=O(1/r) as r tends to infinity, while the five-variable quartic obtained by viewing the Choi-Lam form x_1^2x_2^2+x_1^2x_3^2+x_2^2x_3^2+x_4^4-4x_1x_2x_3x_4 as independent of a fifth variable has p_min-spec_r(p)=Omega(1/r^2). Does there exist an exponent k with 1<k<=2 such that, for every fixed n,d and every such p, there is a constant C_{p,n,d}>0 for which p_min-spec_r(p)<=C_{p,n,d}/r^k for all integers r>=d?

[Section 5.3](https://arxiv.org/abs/2412.13191)

## Result

The original spectral hierarchy cannot have a universal exponent $k>1$, even with constant depending on the form. A single fixed binary quartic $p(x,y)=x^2y^2$ gives, for every integer $r\ge2$,

$$
p_{\min}-\mathrm{sp}_r(p)\ \ge\ \frac1{33r}.
$$

The known upper bound $O(r^{-1})$ for all fixed forms is therefore sharp in its exponent.

## Proof and verification

Alexander Taveira Blomenhofer and Monique Laurent, [*Moment-sos and spectral hierarchies for polynomial optimization on the sphere and quantum de Finetti theorems*, arXiv:2412.13191v3](https://arxiv.org/pdf/2412.13191v3), §5.1 definition (28), §5.3, and conclusion §6. The source leaves the gap between \(O(r^{-1})\) and \(\Omega(r^{-2})\) open. [Official accepted-manuscript record](https://research.tilburguniversity.edu/en/publications/moment-sos-and-spectral-hierarchies-for-polynomial-optimization-o/) pins v3 for the 2026 SIAM journal article, pp. 204–232.

**Scope.** The original spectral hierarchy cannot have a universal exponent \(k>1\), even with constant depending on the form. A single fixed binary quartic \(p(x,y)=x^2y^2\) gives, for every integer \(r\ge2\),
\[
p_{\min}-\mathrm{sp}_r(p)\ \ge\ \frac1{33r}.
\]
The known upper bound \(O(r^{-1})\) for all fixed forms is therefore sharp in its exponent.

## Exact certificate

Use two real orthonormal basis vectors \(e_1,e_2\). Let \(e_I\) be the \(r\)-fold tensor word using \(e_2\) precisely at positions in \(I\subseteq[r]\) and \(e_1\) elsewhere. Set
\[
u=e_{\varnothing},\qquad w=\sum_{|I|=2}e_I,\qquad v=u-\frac{w}{4r}.
\]
Both \(u,w\) are symmetric; disjoint support gives \(\|v\|^2=1+\binom r2/(16r^2)\le33/32\). The fully symmetric flattening \(Q=\mathrm{MaxSym}(x^2y^2)\) has entry \(1/6\) exactly when the two bra and two ket slots together have two copies of \(e_2\), and zero otherwise. There are six such slot assignments, accounting for the normalization of the polynomial.

Let \(Q_r=\Pi_r(Q\otimes I^{\otimes(r-2)})\Pi_r\). On these bilinear forms the projections may be dropped. The last \(r-2\) tensor slots must agree across each nonzero summand. Thus
\[
\langle u,Q_ru\rangle=0,\qquad
\langle u,Q_rw\rangle=\tfrac16,\qquad
\langle w,Q_rw\rangle=\tfrac{4(r-2)}6.
\]
For the mixed term only \(I=\{1,2\}\) contributes. For the last term each side has the same number of \(e_2\)'s inside the first two slots, since the tails agree. To give two in total each side must contribute one, so the shared tail contains one \(e_2\) and the first two slots give two choices on each side. These formulas include \(r=2\). Consequently
\[
\langle v,Q_rv\rangle=-\frac{1}{12r}+\frac{r-2}{24r^2}
=-\frac{r+2}{24r^2}.
\]

For \(\Omega=e_1\otimes e_1+e_2\otimes e_2\) and the two-slot swap \(F\), the fully symmetric representation of \((x^2+y^2)^2\) is \(M=(I+F+|\Omega\rangle\langle\Omega|)/3\). The three pairings of four tensor slots give this expression. As an operator it is nonnegative, has norm \(4/3\), and on the two-slot symmetric subspace it dominates \(2I/3\). Therefore the test vector has
\[
0<\langle v,M_r v\rangle\le(4/3)(33/32)=11/8
\]
because a tensor symmetric in all slots is in particular symmetric in the first two. The proposed constraint \(Q_r-\nu M_r\succeq0\) therefore implies
\[
\nu\le \frac{\langle v,Q_rv\rangle}{\langle v,M_rv\rangle}
\le-\frac{1}{33r}.
\]
The real minimum of \(x^2y^2\) on the unit circle is zero. The bound for all \(r\) contradicts \(O(r^{-k})\) for any fixed \(k>1\) on this fixed polynomial.

## Scope and prior comparison

The mechanism is the coupling between the vacuum word \(u\), whose quadratic form is zero, and the symmetric two-excitation word sum. With the \((4r)^{-1}\) mixing coefficient the negative interference and its diagonal cost are both order \(1/r\); their signed difference stays strictly negative. Exact word-pair enumeration at every \(2\le r\le10\) independently reproduced the three counts \(0,1,4(r-2)\) before the \(1/6\) factor; the proof above covers all levels.

[Lovitz–Johnston, arXiv:2310.17827 and final article](https://link.springer.com/article/10.1007/s10107-025-02251-y) supply the matching upper rate for this spectral hierarchy. The original Blomenhofer–Laurent \(r^{-2}\) lower-bound example puts an indefinite quartic wholly on slots transverse to an unused variable; it does not yield an order-\(r^{-1}\) defect. Here \(p\) itself is a square, so unrestricted moment-SOS already certifies its zero minimum, whereas the specific maximally symmetric matrix hierarchy is the one bounded above by a negative value. This packet leaves the separate SOS lower-rate question unchanged. Searches of the original/latest versions, authors' publication pages, exact hierarchy terminology and GitHub/Lean did not locate this first-order obstruction before the calculation. Separate hierarchies based on SOS density, moments, or generic finite convergence do not supply its lower bound.
