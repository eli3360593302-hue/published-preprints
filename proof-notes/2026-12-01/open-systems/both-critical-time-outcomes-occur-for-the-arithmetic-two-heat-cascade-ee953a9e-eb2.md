# Both critical-time outcomes occur for the arithmetic two-heat cascade

[Research question card](../../../problems/open-systems/both-critical-time-outcomes-occur-for-the-arithmetic-two-heat-cascade-ee953a9e-eb2.md)

## Original problem

For the source two-adjacent-interval arithmetic multiplication couplings with 0<theta<infinity, does the energy space H lie in the fixed-horizon null-controllable data at T=theta?

Retain any fixed observation interval omega=(a,b) inside (0,pi), fixed permitted quadratic irrational ell, two supported adjacent equal intervals of opposite unit sign to the left, and irrational width alpha defining the original exact limsup theta/2.

[arXiv v1 §4 At the critical times p.27, explicit H subset C_theta question for §2.8 Example 2.14 p.15](https://arxiv.org/pdf/2610.14134v1#page=27)

## Result

Fix any observation interval $\omega=(a,b)\Subset(0,\pi)$, any allowed quadratic irrational $\ell\in(2a/(3\pi),4a/(3\pi))$, and any $0<\vartheta<\infty$. Within the two-interval couplings of Example 2.14 of Lhachemi, Prieur and Trélat, there are widths with the same $T^\star=\vartheta$ for which $H\subset\mathcal C_\vartheta$ holds and widths for which it fails. In particular, the widths furnished by the 2016 source's more specific convergent asymptotic (A.1) give failure. The same two outcomes apply to $W_\sigma\subset\mathcal C_T$ along $T+\sigma=\vartheta$, $T>0$. This decides whether the original quadratic-limsup assumption forces endpoint inclusion. [Example 2.14](https://arxiv.org/pdf/2610.14134v1#page=15), [original §4 critical-time question](https://arxiv.org/pdf/2610.14134v1#page=27).

## Proof and verification

**Scope.** Fix any observation interval \(\omega=(a,b)\Subset(0,\pi)\), any allowed quadratic irrational \(\ell\in(2a/(3\pi),4a/(3\pi))\), and any \(0<\vartheta<\infty\). Within the two-interval couplings of Example 2.14 of Lhachemi, Prieur and Trélat, there are widths with the same \(T^\star=\vartheta\) for which \(H\subset\mathcal C_\vartheta\) holds and widths for which it fails. In particular, the widths furnished by the 2016 source's more specific convergent asymptotic (A.1) give failure. The same two outcomes apply to \(W_\sigma\subset\mathcal C_T\) along \(T+\sigma=\vartheta\), \(T>0\). This decides whether the original quadratic-limsup assumption forces endpoint inclusion. [Example 2.14](https://arxiv.org/pdf/2610.14134v1#page=15), [original §4 critical-time question](https://arxiv.org/pdf/2610.14134v1#page=27).

## 1. Fourier signal in the original geometry

For an irrational \(\alpha\in(0,a/(3\pi))\), set \(a_1=\ell/2-\alpha\) and take the coupling \(\beta\) equal to \(+1\) on \([a_1\pi,(a_1+\alpha)\pi)\), \(-1\) on \([(a_1+\alpha)\pi,(a_1+2\alpha)\pi)\), and zero elsewhere. The parameter bounds imply \(a_1>0\) and \((a_1+2\alpha)\pi<a\). With the source's sine modes,
$$
I_{1,k}=I_k=-\frac{2}{k\pi}\sin^2(\pi k\alpha)\sin(\pi k\ell).
\tag{1}
$$
Both sine factors are nonzero for every \(k\). The quadratic irrational \(\ell\) gives \(|\sin(\pi k\ell)|\ge c_\ell/k\). By Proposition 2.12 the observed block weight \(\rho_k\) satisfies
$$
c k^{-3}|\sin(\pi k\alpha)|^2\le\rho_k\le C k^{-1}|\sin(\pi k\alpha)|^2,\qquad
T^\star=\limsup_k\frac{-2\log|\sin(\pi k\alpha)|}{k^2}.
\tag{2}
$$
The constants can depend on \(\omega,\ell,\alpha\). These inequalities allow a subquadratic refinement of the limsup to determine the endpoint for the following widths.

## 2. Widths with a prescribed subquadratic margin

For signs \(\pm\), choose an irrational by specifying its continued fraction. Start with a prefix whose continued-fraction cylinder is inside \((0,a/(3\pi))\), with sufficiently large final denominator. For each following denominator \(q_n\), choose the next partial quotient so
$$
\log q_{n+1}=F_\pm(q_n)+o(1),\qquad
F_\pm(x)=\frac{\vartheta}{2}x^2\pm x^{3/2}.
\tag{3}
$$
For example, use the integer \(\lfloor e^{F_\pm(q_n)}/q_n\rfloor\) in the recurrence \(q_{n+1}=a_{n+1}q_n+q_{n-1}\). For all sufficiently large \(q_n\) this is positive, and the relative rounding error tends to zero. The infinite sequence defines the stated irrational by the common prefix. The standard continued-fraction bounds and the best approximation of the second kind give
$$
\frac1{q_{n+1}+q_n}<\|q_n\alpha\|_{\mathbb R/\mathbb Z}<\frac1{q_{n+1}},
\quad
\|k\alpha\|_{\mathbb R/\mathbb Z}\ge\|q_n\alpha\|_{\mathbb R/\mathbb Z}\quad
(q_n\le k<q_{n+1}).
\tag{4}
$$
For \(d=\|x\|_{\mathbb R/\mathbb Z}\in[0,1/2]\), \(2d\le|\sin(\pi x)|\le\pi d\). Thus at \(k=q_n\),
$$
-\log|\sin(\pi q_n\alpha_\pm)|= \vartheta q_n^2/2\pm q_n^{3/2}+O(1).
\tag{5}
$$
On the entire range \(q_n\le k<q_{n+1}\), (4) gives \(-\log|\sin(\pi k\alpha_\pm)|\le F_\pm(q_n)+O(1)\le F_\pm(k)+O(1)\), since both \(F_\pm\) eventually increase. Equations (2) and (5) give \(T^\star=\vartheta\) for both widths.

For \(\alpha_-\), the all-frequency lower bound in (2) is
$$
\rho_k\ge c k^{-3}\exp(-\vartheta k^2+2k^{3/2}) .
\tag{6}
$$
The finitely many frequencies below the construction threshold can be included by decreasing \(c>0\). In the coefficient basis of the source, \(W_\sigma\) has norm comparable to \(\sum_k e^{2\sigma k^2}(|c_{1,k}|^2+|c_{2,k}|^2)\). At \(T+\sigma=\vartheta>0\), the sufficient estimate (26) of Theorem 2.7 has bounded ratio to that weight, since the worst first-coordinate ratio is at most \(Ck^6e^{\kappa_2 k-4k^{3/2}}\). The ratio in the second coordinate is at most \(e^{\kappa_2 k-2\vartheta k^2}\). Thus \(W_\sigma\) embeds continuously in \(\mathcal C_T\).

For \(\alpha_+\), at each sufficiently large \(k=q_n\) the opposite side of (2) gives
$$
\rho_{q_n}\le C q_n^{-1}\exp(-\vartheta q_n^2-2q_n^{3/2}).
\tag{7}
$$
Remark 2.8, Eq. (27), now makes the cost of the unit block datum \(e^{-\sigma q_n^2}\Phi_{1,q_n}\) unbounded at \(T+\sigma=\vartheta\). There is also an explicit datum outside \(\mathcal C_T\): take \(c_{1,q_n}=q_n^{-1}e^{-\sigma q_n^2}\) with all remaining coefficients zero. It belongs to \(W_\sigma\), since \(\sum_n q_n^{-2}<\infty\), and the necessary side of Theorem 2.7 diverges by (7).

## 3. The widths from the earlier prescribed-time construction

The 2016 antecedent's Theorem 7.3 chooses \(\alpha\) using Appendix A.1 with its parameter \(\tau_0=\vartheta/2\). It produces approximating fractions \(p_n/q_n\) with
$$
|\alpha-p_n/q_n|\sim \exp(-\vartheta q_n^2/2).
$$
Thus (1) gives \(|I_{q_n}|\le C q_n e^{-\vartheta q_n^2}\). A sharper one-block test pays precisely the lost factor for these widths.

Use the adjoint weak basis vector \(\Psi_{1,k}\) adapted as in the original Lemma 2.1 and in the proof of Proposition 2.12. Its spatial observation on \(\omega\) is \(\theta_k\), orthogonal to \(\phi_k|_\omega\). The proof of Proposition 2.12, specifically (36) and the distance estimate immediately following it, gives \(\|\theta_k\|_{L^2(\omega)}\le C(|I_{1,k}|+|I_k|)/k=C'|I_k|/k\) for this geometry. Its adjoint observation trajectory is
$$
e^{-k^2s}(\theta_k+s I_k\phi_k|_\omega).
$$
The squared norm in \(L^2((0,T)\times\omega)\) is at most \(C|I_k|^2/k^4\): the constant spatial term has squared coefficient \(O(|I_k|^2/k^2)\) and time integral \(O(k^{-2})\), while the \(s\)-term has integral \(O(k^{-6})\). The free terminal pairing for \(e^{-\sigma k^2}\Phi_{1,k}\) against this adjoint vector is \(e^{-(T+\sigma)k^2}\) by biorthogonality and the first-vector chain. Every null control for that datum therefore has \(L^2\) norm at least \(c k^2 e^{-(T+\sigma)k^2}/|I_k|\). Along the earlier chosen denominators at \(T+\sigma=\vartheta\), this is at least \(c q_n\to\infty\). Even for the earlier constructed widths the endpoint claim is false. The set inclusion would imply a bounded control norm by the closed graph argument in the original Remark 2.15, so the divergent bound refutes inclusion as sets.

**Prior scope.** The 2016 Theorem 7.3 already gives the exact geometry (1) and arbitrary prescribed quadratic \(T^\star\); its Appendix A.1 gives the more specific width asymptotic used in §3 above. The 2026 Theorem 2.7 provides general sufficient and necessary weights outside a subquadratic interval, and its endpoint remarks state that they leave the arithmetic example open. The refinements (3)–(7) realize both outcomes within the original width parameters. The direct test in §3 treats the earlier paper's exact choice. The intermediate case of an arbitrary fixed width between the sufficient and necessary subquadratic regimes remains a question about the full vector-valued moment norm. [2016 author deposit, Theorem 7.3 and Appendix A](https://idus.us.es/items/b7ac87a7-9156-4a3b-8d46-117d6459934a).
