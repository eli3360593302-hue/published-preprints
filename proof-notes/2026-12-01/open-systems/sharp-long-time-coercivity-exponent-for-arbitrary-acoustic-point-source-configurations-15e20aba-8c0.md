# Sharp long-time coercivity exponent for arbitrary acoustic point-source configurations

[Research question card](../../../problems/open-systems/sharp-long-time-coercivity-exponent-for-arbitrary-acoustic-point-source-configurations-15e20aba-8c0.md)

## Original problem

Determine the optimal small-frequency exponent of the minimum angular Gram eigenvalue for arbitrary fixed configurations of distinct sources, and give the matching physical long-time coercivity exponent in the original problem.

Arbitrary number M of distinct fixed point sources in R³; original sinc angular Gram and true compact-in-time H0^1 controls on each source; all fixed configurations, including degenerate collinear and non-unisolvent placements.

[arXiv:2611.20059v1 p.22, first paragraph after Proposition 7.6, with entries from Lemma 3.4 and original cost (7.1)](https://arxiv.org/pdf/2611.20059v1#page=22)

## Result

For any fixed finite set of distinct three-dimensional source positions, the optimal low-frequency exponent of the minimum angular Gram eigenvalue and the matching sharp long-time coercivity exponent in Ammari–Sini are determined by a finite Taylor calculation. The upper bound uses real temporal controls compactly supported in the original time interval, allowing the spatial combination to vary with frequency. Universal geometric bounds, their generic and collinear extremizers, and a ten-source example where static moment cancellation misses the correct exponent are included. [Original §7 question after Proposition 7.6](https://arxiv.org/pdf/2611.20059v1#page=22).

## Proof and verification

**Scope.** For any fixed finite set of distinct three-dimensional source positions, the optimal low-frequency exponent of the minimum angular Gram eigenvalue and the matching sharp long-time coercivity exponent in Ammari–Sini are determined by a finite Taylor calculation. The upper bound uses real temporal controls compactly supported in the original time interval, allowing the spatial combination to vary with frequency. Universal geometric bounds, their generic and collinear extremizers, and a ten-source example where static moment cancellation misses the correct exponent are included. [Original §7 question after Proposition 7.6](https://arxiv.org/pdf/2611.20059v1#page=22).

## 1. A finite sharp exponent for all configurations

Use \(x_j=z_j/c\), and let \(G_{ij}(\omega)=\operatorname{sinc}(\omega|x_i-x_j|)\). Write \(\operatorname{ord}_0\) for first nonzero Taylor degree at zero. Let
$$
d_0=\operatorname{ord}_0\det G,\qquad
d_1=\min_{1\le j\le M}\operatorname{ord}_0 \det G_{\widehat j,\widehat j},
\qquad
p=\frac{d_0-d_1}{2},
\tag{1}
$$
with the empty determinant equal to one for \(M=1\). Then \(p\) is a nonnegative integer and
$$
\lambda_{\min}(G(\omega))\asymp \min\{|\omega|^{2p},1\},
\qquad
c_T\asymp T^{-2p}\quad(T\longrightarrow\infty).
\tag{2}
$$
The constants can depend on the positions, their number and the wave speed. Here \(c_T\) is exactly the energy coercivity constant in source (7.1), so the best constant bounding the source norm by the square root of energy grows as \(T^p\).

To prove the first comparison, use source Lemma 3.4: \(G\) is positive definite for real \(\omega\ne0\), \(0\preceq G\preceq MI\), and it tends to the identity as \(|\omega|\to\infty\). Put \(A(\omega)=\operatorname{adj}G(\omega)\). Its diagonal entries are positive for real \(\omega\ne0\), and all its entries and \(\det G\) are real analytic and even. The positive diagonal coefficients at their first nonzero even degrees cannot cancel in the sum. Thus \(\operatorname{Tr}A\asymp |\omega|^{d_1}\) near zero. For real nonzero \(\omega\) there is the exact identity and comparison
$$
\frac{\det G}{\operatorname{Tr}A}
=\frac1{\sum_{i=1}^M \lambda_i(G)^{-1}},\qquad
\frac{\lambda_{\min}(G)}M\le
\frac{\det G}{\operatorname{Tr}A}\le \lambda_{\min}(G).
\tag{3}
$$
This proves the sharp local exponent and its evenness. Boundedness gives \(p\ge0\), and strict positivity off zero plus the limit at infinity gives the first part of (2) globally.

For an exact finite calculation, a principal subconfiguration of size \(m\) needs only the coefficients through degree \(m(m-1)\), as shown in §3. Compute these coefficients by the truncated Taylor series \(\operatorname{sinc}(r\omega)=\sum_{\ell\ge0}(-1)^\ell r^{2\ell}\omega^{2\ell}/(2\ell+1)!\) and finite polynomial determinant operations. In particular the test depends only on finite exact polynomial evaluations in the squared pairwise distances.

## 2. Frequency-dependent combinations paid by physical time controls

The lower bound \(c_T\gtrsim T^{-2p}\) follows from the first part of (2) and source (4.3), which tests the Gram matrix outside \(|\omega|<\pi/(2T)\). It is uniform over all the permitted time histories.

For the matching upper bound choose an index \(j_*\) for which \(A_{j_*j_*}\) has order \(d_1\). It is comparable to \(\operatorname{Tr}A\) near zero. For every \(i\), positivity of \(A\) on the punctured real axis gives \(|A_{ij_*}|^2\le A_{ii}A_{j_*j_*}\), so \(A_{ij_*}\) vanishes to order at least \(d_1\). Consequently the column
$$
v(\omega)=\frac{A(\omega)e_{j_*}}{A_{j_*j_*}(\omega)}
$$
extends to a real even analytic vector near zero, has \(v_{j_*}=1\), and satisfies the exact energy identity
$$
v(\omega)^T G(\omega)v(\omega)=\frac{\det G(\omega)}{A_{j_*j_*}(\omega)}
=O(|\omega|^{2p}).
\tag{4}
$$
The identity follows from \(GA=(\det G)I\). Truncate \(v\) at even degree \(2\lfloor p/2\rfloor\), obtaining \(P(\omega)=\sum_{\ell=0}^{\lfloor p/2\rfloor}v_\ell\omega^{2\ell}\). Since \(v-P=O(|\omega|^{p+1})\), \(\|G\|\le M\) and the \(G\)-seminorm obeys its triangle inequality, we have \(P(\omega)^TG(\omega)P(\omega)\le C|\omega|^{2p}\) near zero. This inequality holds globally with a larger constant, because the polynomial has degree at most \(p\) and \(G\) is uniformly bounded.

Take any nonzero real \(g\in C_c^\infty(0,1)\), set \(g_T(t)=g(t/T)\), and prescribe the real vector control
$$
q(t)=\sum_{\ell=0}^{\lfloor p/2\rfloor}(-1)^\ell v_\ell\,g_T^{(2\ell)}(t).
\tag{5}
$$
Its time support is compactly contained in \((0,T)\), hence each component has the required zero endpoint traces. Its Fourier transform is \(P(\omega)\widehat g_T(\omega)\) and \(q_{j_*}=g_T\). Source (3.7) and Plancherel give
$$
\frac{E(S_Tq)}{\kappa_0\sum_i\|q'_i\|_2^2}
\le C\frac{\|g_T^{(p+1)}\|_2^2}{\|g_T'\|_2^2}
=C T^{-2p}\frac{\|g^{(p+1)}\|_2^2}{\|g'\|_2^2}.
$$
This bounds the original infimum in the required direction. It also explains why testing fixed spatial coefficients can give too small a decay exponent.

## 3. Universal bounds, generic configurations and the collinear maximum

Write the radiation map \(R_\omega v=\sum_jv_j e^{i\omega\theta\cdot x_j}\), using normalized surface measure on \(\mathbb S^2\), so that \(R_\omega^*R_\omega=G(\omega)\). For any complex homogeneous harmonic polynomial \(H_\ell\) of degree \(\ell\), its angular row is
$$
\int_{\mathbb S^2} H_\ell(\theta)e^{i\omega\theta\cdot x_j}\,d\sigma(\theta)
=a_\ell(i\omega)^\ell H_\ell(x_j)+O(|\omega|^{\ell+1}),\qquad a_\ell>0 .
\tag{6}
$$
Indeed its symmetric tensor is trace free. In each rotationally invariant sphere moment, contractions pairing two entries of that tensor vanish. A monomial of lower degree in \(\theta\cdot x_j\) cannot match all its indices, and at degree \(\ell\) the surviving pairings give the displayed positive constant. For degree zero the same formula is the normalized average.

Choose \(u=a+ib\) with \(a,b\) orthonormal real vectors such that their plane normal is parallel to none of the nonzero differences \(x_j-x_i\). Then \(u\cdot u=0\), all complex numbers \(u\cdot x_j\) are distinct, and \(H_\ell(x)=(u\cdot x)^\ell\) is harmonic. For an \(m\)-point subconfiguration use the \(m\) rows \(\ell=0,\ldots,m-1\) in (6). After division of row \(\ell\) by \((i\omega)^\ell\), their limiting matrix is an invertible Vandermonde times a fixed invertible diagonal matrix. The row measurements are bounded linear functionals of \(R_\omega v\). Hence
$$
\|R_\omega v\|_2\ge C|\omega|^{m-1}\|v\|,
\qquad
\det G\ge C|\omega|^{m(m-1)}
\tag{7}
$$
for this principal subconfiguration near zero. For the determinant, the square row matrix \(M_\omega\) satisfies \(M_\omega^*M_\omega\preceq C G\), and its determinant has order \(\sum_{\ell=0}^{m-1}\ell\). This establishes the finite Taylor bound in §1 and \(p\le M-1\).

Set \(L=\lceil\sqrt M\rceil-1\). If \(L>0\), the sphere harmonics of orders \(0,\ldots,L-1\) span a space of dimension \(L^2<M\). At each \(\omega\), choose a unit \(v\) annihilating those rows of \(R_\omega\). The Taylor polynomial of degree \(L-1\) of any \(e^{i\omega\theta\cdot x_j}\) lies in that angular space. The projection of \(R_\omega v\) onto its orthogonal complement has norm \(O(|\omega|^L)\), uniformly in unit \(v\). For this choice of \(v\) it is the whole output, giving \(p\ge L\). Thus
$$
\lceil\sqrt M\rceil-1\le p\le M-1 .
\tag{8}
$$
If the harmonic polynomials of degrees at most \(L\) have evaluation matrix of rank \(M\) on the points, choose \(M\) independent evaluation rows and apply (6) to get \(p\le L\). The rank condition holds on a Zariski-open dense set of configurations: there exist distinct evaluation points on the sphere attaining rank \(M\), since the independent degree-\(\le L\) spherical harmonics have total dimension \((L+1)^2\), so some real evaluation minor is a nonzero polynomial in the positions. Hence \(p=L\) generically. For collinear distinct points, a nonzero fixed vector kills the first \(M-1\) one-variable moments and has radiation norm \(O(|\omega|^{M-1})\). By (7), \(p=M-1\) for every such configuration, including arbitrary spacings.

## 4. Ten points where fixed moment cancellation misses the exponent

Take the ten points
$$
0,\quad e_i,\quad 2e_i\ (1\le i\le3),\qquad e_i+e_j\ (1\le i<j\le3).
$$
The ten ordinary monomials of degree at most two have invertible evaluation matrix here. A vanishing quadratic has constant term zero at the origin, linear and square terms zero via \(e_i,2e_i\), and mixed terms zero via \(e_i+e_j\). Thus the source condition (7.10) with \(p\ge3\) has no nonzero fixed vector for this placement. On the other hand (8) gives \(p\ge3\). In fact \(p=3\): the nine harmonic polynomials of degrees at most two have independent evaluations, and the evaluations of the harmonic cubic \(x_1^3-3x_1x_2^2\) are outside their span. Its unique ordinary quadratic interpolant has square coefficients \(3,0,0\), as seen along the three axes, so it is not harmonic. Using these ten harmonic rows in (6) proves \(p\le3\). The smallest eigenvalue is therefore of order \(|\omega|^6\), and the physical scale in (2) is \(T^{-6}\), despite the absence of a fixed third-order moment cancellation.

**Prior scope.** Barthelmé–Usevich develop determinant and eigenvector methods for flat analytic kernel matrices. Their explicit multivariate group-order statements impose the pertinent Vandermonde and leading Wronskian ranks. For the sinc kernel the spectral measure lives on the sphere, so the degree-two derivative moment matrix already annihilates the polynomial \(|\theta|^2-1\). The finite test (1), universal bound and compact-time physical return (5) cover arbitrary configurations even when these generic-rank assumptions fail. Ammari–Sini's exact pair and collinear-triple exponents agree with (8), and the original arbitrary-position upper bound tests the more restrictive fixed moment criterion. [Flat kernel comparison](https://doi.org/10.1137/19M129677X), [source known cases and original remaining scope](https://arxiv.org/pdf/2611.20059v1#page=21).
