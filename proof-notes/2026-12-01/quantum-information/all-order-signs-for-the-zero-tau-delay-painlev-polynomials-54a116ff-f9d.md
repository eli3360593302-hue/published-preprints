# All-order signs for the zero-$\tau$ delay Painlevé polynomials

[Research question card](../../../problems/quantum-information/all-order-signs-for-the-zero-tau-delay-painlev-polynomials-54a116ff-f9d.md)

## Original problem

Let T act on polynomials by (Tg)(z)=g(z+1). Define polynomials Phi_n(z) recursively by Phi_0(z)=0 and, for each n>=1, by (T+1)Phi_n=Psi_n, with Psi_1'(z)=2 and Psi_n'(z)=(T-1)sum_{i=1}^{n-1} Phi_i(z)Phi_{n-i}(z) for n>=2, and with the integration constants Psi_n(0)=0 for all n>=1. Prove or disprove that, for every integer k>=0, Phi_{2k+1}(0) is nonzero and Phi_{2k+1}(0)Phi_{2k+3}(0)<0.

Exact recursion as stated (unique polynomial solutions since T+1 is invertible on polynomials).

[Section 4.2, Polynomials Φ_n(z) with all τ_i=0](https://arxiv.org/abs/2401.08343v2)

## Result

With every $\tau_n=0$ and $\Phi_0=0$, $(-1)^{k+1}\Phi_{2k+1}(0)>0$ for every $k\ge0$. This is the absolute sign starting at $\Phi_1(0)=-1/2$, and proves the strict alternating products in the original conjecture. The proof gives a coefficientwise sign statement in $z(1-z)$.

## Proof and verification

Source: Gibbons–Stokes–Veselov, [arXiv:2401.08343v2](https://arxiv.org/html/2401.08343v2#S4.SS2), §4.2, the alternating-sign conjecture immediately after Proposition 4.4. Exact recurrence (4.3) and zero-\(\tau\) specialization (4.23); source key arxiv-open-problems:2401.08343#1. Journal reference [J. Geom. Phys. 202 (2024), 105225](https://doi.org/10.1016/j.geomphys.2024.105225).

**Scope.** With every \(\tau_n=0\) and \(\Phi_0=0\), \((-1)^{k+1}\Phi_{2k+1}(0)>0\) for every \(k\ge0\). This is the absolute sign starting at \(\Phi_1(0)=-1/2\), and proves the strict alternating products in the original conjecture. The proof gives a coefficientwise sign statement in \(z(1-z)\).

## The exact normalized recurrence

Put \(w=z-1/2\), \(x=1/4-w^2=z(1-z)\), and \(P_n(w)=\Phi_n(w+1/2)\). For a polynomial \(p\) let \(D=\partial_w\) and
\[
 \mathcal Kp=\frac{\tanh(D/2)}{D}p.
\]
The quotient is its formal even Taylor series applied to a polynomial. For \(n\ge2\) write \(S_n=\sum_{i=1}^{n-1}P_iP_{n-i}\). By the exact differential recurrence, \(P_n=\mathcal K S_n+\text{constant}\). To fix that constant, use \(\tau_n=P_n(-1/2)+P_n(1/2)=0\). With \(P_1(w)=w\), induction gives parity \(P_n(-w)=(-1)^nP_n(w)\) since \(\mathcal K\) preserves parity and the normalization removes the constant for odd \(n\). For even \(n\) it subtracts the value of \(\mathcal K S_n\) at \(w=1/2\), corresponding to \(x=0\).

## Coefficient positivity of the even operator

Define the polynomial \(H_j(x)=(\mathcal K x^j)(w)\) for \(j\ge0\), and let \(A_{j,k}=[x^k]H_j(x)\), setting it to zero for \(k>j\). The leading coefficient is \(A_{j,j}=1/2\). Since
\[
 (1+e^D)\mathcal Kp=\frac{e^D-1}{D}p
                   =\int_0^1 p(w+t)\,dt,
\]
by evaluation at \(w=-1/2\) on the even polynomial we obtain
\[
 A_{j,0}=\frac12\int_0^1[z(1-z)]^j\,dz=\frac{(j!)^2}{2(2j+1)!}. \tag{1}
\]
In the \(x\) variable, \(D^2=(1-4x)\partial_x^2-2\partial_x\). Commute \(D^2\) through \(\mathcal K\) and compare coefficients. For \(j\ge2\) and \(k\ge0\),
\[
 (k+1)(4k+2)A_{j,k+1}
  =(k+2)(k+1)A_{j,k+2}
    +j(4j-2)A_{j-1,k}-j(j-1)A_{j-2,k}. \tag{2}
\]
At \(k=0\), (1) makes the last two terms cancel. Thus \(A_{j,1}=A_{j,2}\) for \(j\ge2\).

For every \(j\ge2\), we prove
\[
 A_{j,k}>\frac{j-1}{2}A_{j-1,k}\qquad(1\le k\le j). \tag{3}
\]
The low rows \(k\ge1\), in ascending order, are
\[
 (1/2),\quad (1/2,1/2),\quad (5/4,5/4,1/2),\quad
 (13/2,13/2,7/3,1/2)
\]
for \(j=1,2,3,4\), directly from (1), (2) and the leading coefficient. These give (3) for \(j=2,3,4\). Suppose \(j\ge5\), and put \(b_j=(j-1)/2\) and \(\Delta_{j,k}=A_{j,k}-b_j A_{j-1,k}\). Subtract \(b_j\) times (2) in row \(j-1\) from (2) in row \(j\). The forcing in the new equation (the terms other than \((k+2)(k+1)\Delta_{j,k+2}\)) is
\[
 j(4j-2)A_{j-1,k}
  -[j(j-1)+b_j(j-1)(4j-6)]A_{j-2,k}
  +b_j(j-1)(j-2)A_{j-3,k}.
\]
For \(k\ge1\), the preceding rows give \(A_{j-1,k}\ge b_{j-1}A_{j-2,k}\) and all coefficients used are nonnegative, allowing the zero convention above their degrees. The displayed forcing is at least \((j^2-5j+3)A_{j-2,k}\ge0\). Starting from \(\Delta_{j,j}=1/2\), (2) then propagates strict positivity down from \(k=j\) through \(k=2\), and equality of the coefficients at degrees 1 and 2 supplies \(k=1\). This completes induction.

Let \([H]_+=H-H(0)\) mean deletion of the constant coefficient. We have established three facts:

1. \([H_j]_+\) has positive coefficients at degrees \(1,\ldots,j\) for \(j\ge1\).
2. \([H_{j+1}-H_j/4]_+\) has positive coefficients at degrees \(1,\ldots,j+1\) for \(j\ge0\). For \(j\ge1\) this uses \(b_{j+1}\ge1/2>1/4\) in (3); for \(j=0\) it follows from \(H_1(x)=x/2+1/12\).
3. \(\mathcal K(w x^j)=w H'_{j+1}(x)/(j+1)\) for \(j\ge0\), by commuting \(D\) with \(\mathcal K\) and using \(D x^{j+1}=-2(j+1)w x^j\). The polynomial multiplying \(w\) has positive coefficients at degrees \(0,\ldots,j\).

## Return to the original signs

Write
\[
 P_{2l}=(-1)^l E_l(x)\quad(l\ge1),\qquad
 P_{2l+1}=(-1)^l w O_l(x)\quad(l\ge0),
\]
and prove by induction that \(E_l\) is nonzero with nonnegative coefficients and no constant term, and that \(O_l\) is coefficientwise nonnegative with \(O_l(0)>0\). Initially \(O_0=1\). The normalized even recurrence for \(P_{2l}\), after extracting \((-1)^l\), consists of \(\mathcal K\) applied to positive-coefficient products \(E_iE_j\) with \(i+j=l\), plus products \((x-1/4) O_iO_j\) with \(i+j=l-1\), followed by removal of the constant. The factor \(x-1/4\) results from the opposite sign of the odd–odd products and the identity \(w^2=1/4-x\). Facts 1–2 act on each monomial and yield the asserted coefficients. There is always an odd–odd pair \(O_0,O_{l-1}\) in the recurrence, so \(E_l\) is nonzero. In particular the first even output gives \(E_1=x/2\).

After extracting \((-1)^l\), the odd recurrence for \(P_{2l+1}\), \(l\ge1\), is \(\mathcal K\) applied to sums of \(w E_iO_j\) with \(i+j=l\). No new constant is imposed by parity. Fact 3 gives nonnegative coefficients and a positive constant for the resulting \(O_l\), since there is at least the nonzero \(E_lO_0\) term. Evaluating at \(w=-1/2,x=0\) now gives \(\Phi_{2l+1}(0)=(-1)^{l+1}O_l(0)/2\), proving the original strict sign assertion at every order.

## Related results and version boundary

The original Prop. 4.7 concerns coefficients of a different specialization with all \(s_i=0\), expressed in powers of \(w\). It neither uses the normalized zero-\(\tau\) equation here nor evaluates odd terms at \(x=0\). The argument above uses the original normalization and proves the missing positivity for the \(z(1-z)\) basis. The even sign conjecture of §5 for the numbers \(\tau_{2n}^*\) also concerns that other specialization and is separate.

Exact-title, arXiv identifier, alternate “trivial seed”/“Bernoulli–Catalan” names, 2026 successors, author [Stokes](https://www.waseda.jp/inst/wias/other-en/2024/04/01/15414/) and [Veselov](https://publications.lboro.ac.uk/publications/all/collated/maapv.html) listings, GitHub, trureturing and Lean searches found no all-order solution of this zero-\(\tau\) assertion. The open-access journal DOI, manuscript metadata and original arXiv section were verified. The currently served publisher preview did not return the full journal text on the checked route; journal-section comparison remains a version check. The proof is self-contained relative to the exact original arXiv statement.
