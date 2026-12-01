# Local couplings realize any three-component modal critical-time hierarchy

[Research question card](../../../problems/open-systems/local-couplings-realize-any-three-component-modal-critical-time-hierarchy-0cc1aa78-124.md)

## Original problem

Can local bounded multiplication couplings in the source finite upper triangular heat cascades realize several distinct positive modal critical times? The same paragraph asks a stronger prescribed-hierarchy question.

Original interval Dirichlet dynamics and one scalar localized distributed L2 control on the last equation, upper triangular couplings by real bounded multiplication; full block coefficient observation maps and the exact modal critical times (51), not a nonlocal spectral multiplier or substitute direct sums with separate controls.

[arXiv v1 §4 Several directed coupling paths, p.27; modal critical time definition (51), system §3.1 and block map (40)–(43)](https://arxiv.org/pdf/2610.14134v1#page=27)

## Result

In the system of Lhachemi, Prieur and Trélat §3, fix any observation interval $\omega=(a,b)\Subset(0,\pi)$. For every pair $0\le A\le B\le+\infty$, there are three Dirichlet heat equations with bounded local multiplication couplings and one scalar distributed control on the third equation for which the original modal critical times (51) are $(0,A,B)$. The couplings are supported outside $\omega$, and every coefficient observation block satisfies the rank condition (43). In particular this answers the existence question in §4 asking whether *some* local multiplication cascade realizes several distinct positive times. The arbitrary-$N$ prescription and cancellation between several paths to a common uncontrolled component remain open here. [Original §4 question, p. 27](https://arxiv.org/pdf/2610.14134v1#page=27), [definitions (40)–(43) and (51)](https://arxiv.org/pdf/2610.14134v1#page=17).

## Proof and verification

**Scope.** In the system of Lhachemi, Prieur and Trélat §3, fix any observation interval \(\omega=(a,b)\Subset(0,\pi)\). For every pair \(0\le A\le B\le+\infty\), there are three Dirichlet heat equations with bounded local multiplication couplings and one scalar distributed control on the third equation for which the original modal critical times (51) are \((0,A,B)\). The couplings are supported outside \(\omega\), and every coefficient observation block satisfies the rank condition (43). In particular this answers the existence question in §4 asking whether *some* local multiplication cascade realizes several distinct positive times. The arbitrary-\(N\) prescription and cancellation between several paths to a common uncontrolled component remain open here. [Original §4 question, p. 27](https://arxiv.org/pdf/2610.14134v1#page=27), [definitions (40)–(43) and (51)](https://arxiv.org/pdf/2610.14134v1#page=17).

## 1. The full coefficient observation block with two local supports

Take
$$
y_{1,t}=y_1''+\beta_1(x)y_3,\qquad
y_{2,t}=y_2''+\beta_2(x)y_3,\qquad
y_{3,t}=y_3''+\mathbf1_\omega u.
\tag{1}
$$
The real couplings \(\beta_1,\beta_2\) will be supported, respectively, in \((0,a)\) and \((b,\pi)\). Set \(\phi_k(x)=\sqrt{2/\pi}\sin(kx)\), \(\chi_k(x)=\sqrt{2/\pi}\cos(kx)\) and \(I_{i,k}=\int_0^\pi\beta_i\phi_k^2\). Let \(\psi_{i,k}\perp\phi_k\) solve the source's (9) with \(\beta_i\) and \(I_{i,k}\). Subtract a multiple of \(\phi_k\) from \(\psi_{i,k}\) to obtain \(\theta_{i,k}\perp\phi_k\) on \(\omega\), as in (10).

Use the adjoint block basis
$$
\Psi_{1,k}=(\phi_k,0,\theta_{1,k}),\qquad
\Psi_{2,k}=(0,\phi_k,\theta_{2,k}),\qquad
\Psi_{3,k}=(0,0,\phi_k).
$$
Let \(\mathcal A\) be the homogeneous generator in (1). Then \((\mathcal A^*+k^2)\Psi_{i,k}=I_{i,k}\Psi_{3,k}\) for \(i=1,2\), and \((\mathcal A^*+k^2)\Psi_{3,k}=0\). The source's (9)–(12) give \(\|\theta_{i,k}\|_{L^2}\le C/k\) for each \(i\). The resulting change from the product sine basis is \(I+K\), with \(K\) Hilbert–Schmidt, taking the first two components into the third and annihilating the third. Thus \(K^2=0\), and this is an adapted Riesz basis with its dual primal basis, as required in (38)–(41).

Let \(P_k^\perp\) project off \(\phi_k|_\omega\) in \(L^2(\omega)\). The local Wronskian identity in the proof of source Proposition 2.12 gives, for each coupling separately,
$$
\theta_{i,k}|_\omega =
 \frac1k P_k^\perp\left(\tfrac{\pi}{2} I^L_{i,k}\chi_k-\tfrac12 I_{i,k}x\chi_k\right),
\qquad
I^L_{i,k}=\int_0^a\beta_i\phi_k^2 .
\tag{2}
$$
For this normalization, \(\chi_k\phi_k'-\chi_k'\phi_k=2k/\pi\). The Wronskian \(\psi_{i,k}\phi_k'-\psi_{i,k}'\phi_k\) on \(\omega\) is \(I^L_{i,k}-I_{i,k}\int_0^x\phi_k^2\), while the particular solution \(-I_{i,k}x\chi_k/(2k)\) gives the second term alone. This yields the cosine coefficient \(\pi I^L_{i,k}/(2k)\) in (2). Here \((I^L_{1,k},I^L_{2,k})=(I_{1,k},0)\) by the chosen supports. Consequently, with \(b_i=I_{i,k}a_i\) for \(i=1,2\), the source's *full* coefficient map for \(a=(a_1,a_2,a_3)\) is
$$
\mathcal O_k a=
\left(a_3\phi_k|_\omega+
 \tfrac1kP_k^\perp\!\left[\tfrac{\pi}{2}b_1\chi_k-\tfrac12(b_1+b_2)x\chi_k\right],\
 (b_1+b_2)\phi_k|_\omega,\ 0\right).
\tag{3}
$$
In particular, the second coefficient measures the sum while the first separately measures the left coupling. This separation takes place under the same third-component observation.

The Gram matrix of \((P_k^\perp\chi_k,P_k^\perp(x\chi_k))\) is uniformly positive and bounded in \(k\). At each \(k\), this follows from independence of \(\phi_k,\chi_k,x\chi_k\) on \(\omega\), as in Proposition 2.12. Their unprojected \(3\times3\) Gram matrix converges, by elementary oscillatory integrals, to the positive definite block matrix with a \(\phi_k\) entry \(|\omega|/\pi\) and the \((1,x)\) moment Gram matrix divided by \(\pi\). Taking the Schur complement of the \(\phi_k\) entry proves uniformity.

By orthogonality in the first coefficient of (3), \(\Gamma_k=\mathcal O_k^*\mathcal O_k\) has a direct third entry \(\alpha_k=\|\phi_k\|^2_{L^2(\omega)}\asymp1\). Its other two entries form the positive block
$$
D_k\bigl(\alpha_k\mathbf1\mathbf1^T+k^{-2}H_k\bigr)D_k,\qquad
D_k=\operatorname{diag}(I_{1,k},I_{2,k}),\quad \mathbf1=(1,1)^T ,
\tag{4}
$$
where \(H_k\) is the uniformly positive Gram matrix from (3) after the fixed invertible linear map \((b_1,b_2)\mapsto (\pi b_1/2,-(b_1+b_2)/2)\). If each \(I_{i,k}\ne0\), this proves (43). The matrix in parentheses in (4) has larger eigenvalue \(\asymp1\) and smaller eigenvalue \(\asymp k^{-2}\). For the lower bound on the smaller one use positivity of \(H_k\), and for the upper bound test on \(\mathbf1^\perp\).

The larger eigenvalue of (4) is \(\asymp |I_{1,k}|^2+|I_{2,k}|^2\), by the rank-one lower bound and the uniform upper bound in (4). Its determinant is \(\asymp k^{-2}|I_{1,k}I_{2,k}|^2\), so the smaller eigenvalue is \(\asymp k^{-2}\min(|I_{1,k}|^2,|I_{2,k}|^2)\). For the couplings below both moments tend to zero and the third entry is the largest for all sufficiently large \(k\). Thus the source's three ordered singular values satisfy
$$
\mu_{1,k}\asymp 1,\qquad
\mu_{2,k}\asymp \max(|I_{1,k}|,|I_{2,k}|),\qquad
\mu_{3,k}\asymp k^{-1}\min(|I_{1,k}|,|I_{2,k}|).
\tag{5}
$$
This formula concerns the full coefficient form and includes the extra spatial cost for separating the moment sum.

## 2. Two simultaneous arithmetic orders

We construct widths \(d_1,d_2\) in any two prescribed open subintervals of \((0,1)\), with prescribed rates \(r_1,r_2\in(0,\infty]\). The property needed is the pair of individual upper limsups with a *common* witnessing sequence. More precisely, each \(d_i\) is irrational, and
$$
\limsup_{k\to\infty}\frac{-\log|\sin(\pi kd_i)|}{k^2}=r_i,\qquad
\frac{-\log|\sin(\pi q_nd_i)|}{q_n^2}\longrightarrow r_i\quad(i=1,2)
\tag{6}
$$
for a shared sequence of integers \(q_n\to\infty\).

Use \(r_{i,n}=r_i\) when finite and \(r_{i,n}=n\) when infinite, and \(R_n=\max(r_{1,n},r_{2,n})\). Take a sufficiently large power of two \(q_1\). Inductively take \(q_{n+1}\) to be the smallest power of two at least \(16q_ne^{R_nq_n^2}\). For each \(i\), construct nested intervals
$$
J_{i,n}=\left[\frac{p_{i,n}+e^{-r_{i,n}q_n^2}}{q_n},\
                \frac{p_{i,n}+2e^{-r_{i,n}q_n^2}}{q_n}\right]
\tag{7}
$$
with odd \(p_{i,n}\), starting in the prescribed open interval. The odd grid at level \(n+1\) has spacing \(2/q_{n+1}\le |J_{i,n}|/8\), so a new center \(p_{i,n+1}/q_{n+1}\) can be chosen in the middle half of \(J_{i,n}\). Its rightward offset in (7) is at most \(2/q_{n+1}\). This proves nesting, with lengths tending to zero. Write \(d_i\) for the unique point in the intersection. It differs from each \(p_{i,n}/q_n\) by a strictly positive amount at most \(2e^{-r_{i,n}q_n^2}/q_n\). A rational with denominator \(d\) could only do this for infinitely many \(n\) if \(2e^{-r_{i,n}q_n^2}\ge1/d\), by separation of distinct rationals. Thus each \(d_i\) is irrational. The bounds (7) at \(q_n\) and \(2\|x\|\le|\sin(\pi x)|\le\pi\|x\|\) give the limits in (6).

For a finite \(r_i>0\), verify the upper limsup at every other \(k\). If \(q_n\le k<q_{n+1}\) and \(k\le \tfrac14 e^{r_iq_n^2}\), then multiplying the error in (7) by \(k\) moves the rational phase \(kp_{i,n}/q_n\) by at most \(1/(2q_n)\). If \(q_n\nmid k\), the rational distance to integers is at least \(1/q_n\), since \(p_{i,n}\) is odd. If \(q_n\mid k\), the actual distance is the positive error times \(k\), at least \(e^{-r_iq_n^2}\). For all sufficiently large \(n\), both cases imply \(\|kd_i\|\ge e^{-r_iq_n^2}\). On the remaining interval \(\tfrac14 e^{r_iq_n^2}<k<q_{n+1}\), use the next primitive rational instead. The error times \(k\) there is at most \(2e^{-r_iq_{n+1}^2}\), eventually smaller than \(1/(2q_{n+1})\). Thus \(\|kd_i\|\ge1/(2q_{n+1})\). As \(\log(2q_{n+1})=O((n+1)q_n^2)\), the ratio of this logarithmic loss to \(k^2\) tends to zero in the latter range. In the first range the ratio is at most \(r_i+o(1)\). This proves (6), while an infinite rate already follows from the common denominators.

For \(r_i=0\), a quadratic irrational in the prescribed interval has individual limsup zero and achieves it on any diverging sequence. If only the other rate is positive, construct the other width by the same method with both working rates equal to that positive value, then retain just the needed width. These conventions include both zero rates.

## 3. Return to bounded local couplings and physical times

Coupling \(\beta_1\) is the source's two adjacent equal intervals of opposite sign with width \(\pi d_1\), placing their center at \(\ell_1\pi/2\), where \(\ell_1\in(2a/(3\pi),4a/(3\pi))\) is quadratic irrational. Choose \(d_1\in(0,a/(3\pi))\). For \(\beta_2\), use the reflected copy of the same construction with center parameter \(\ell_2\in(2(\pi-b)/(3\pi),4(\pi-b)/(3\pi))\), width \(d_2\in(0,(\pi-b)/(3\pi))\), and reflect \(x\mapsto\pi-x\). This gives the correct supports and keeps \(\phi_k^2\) invariant under reflection.

The exact formula in Example 2.14, inherited from the 2016 Theorem 7.3, is
$$
I_{i,k}=-\frac{2}{k\pi}\sin^2(\pi k d_i)\sin(\pi k\ell_i).
\tag{8}
$$
Thus \(I_{i,k}\ne0\), \(I_{i,k}=O(k^{-1})\), and \(-\log|I_{i,k}|/k^2\) has individual limsup \(2r_i\) with the joint limits \(2r_i\) along \(q_n\). The last sine in (8) has polynomial lower bound since \(\ell_i\) is quadratic irrational.

Use \(r_1=A/2\), \(r_2=B/2\), with infinity interpreted in the extended sense. By (5), the logarithmic order of \(\mu_{2,k}\) is the minimum of the two orders up to \(O(k^{-2})\), and the order of \(\mu_{3,k}\) is the maximum up to \(O(k^{-2}\log k)\). The individual upper limsups and the common sequence (6) give precisely \((0,A,B)\) in (51). The source's Theorem 3.4 makes these the exact critical times of its modal subspaces for the stated single localized control. The theorem concerns time infima and the strict sides of each threshold.

In this example the physical pure first- and pure second-component initial-data subspaces, with the other components initially zero and the *whole state* driven to zero, also have critical times \(A\) and \(B\), respectively. Their dual coordinates in (1) are supported on exactly the corresponding first or second mode in each block. The quadratic comparison \(c k^{-2}\operatorname{diag}(|I_{1,k}|^2,|I_{2,k}|^2,1)\preceq\Gamma_k\preceq C\operatorname{diag}(|I_{1,k}|^2,|I_{2,k}|^2,1)\) from (3)–(4) gives polynomially matched inverse costs. The two sides of original (48), or its fixed-time block estimates, then give controllability strictly above and failure of uniform inclusion strictly below the respective rates.

**Prior and reuse.** The source's terminal §3 examples under prescribed rates use a restricted block model or a nonlocal spectral multiplier. The 2016 Theorem 7.3 and the endpoint construction of #27193 supply (8) for one component. Here (2)–(5) show why two genuine local couplings observed through the same third component have two independent costs. Equations (6)–(7) pay the simultaneous arithmetic condition that two independent single-width limsups would leave unresolved. The construction determines every three-component hierarchy. It leaves open the unrestricted prescription problem for arbitrary numbers of components. [2016 author deposit](https://idus.us.es/items/b7ac87a7-9156-4a3b-8d46-117d6459934a), [2026 nonlocal inverse-design example](https://arxiv.org/pdf/2610.14134v1#page=26).
