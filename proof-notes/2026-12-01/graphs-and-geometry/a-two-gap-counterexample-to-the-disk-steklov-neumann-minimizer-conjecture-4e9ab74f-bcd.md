# A two-gap counterexample to the disk Steklov–Neumann minimizer conjecture

[Research question card](../../../problems/graphs-and-geometry/a-two-gap-counterexample-to-the-disk-steklov-neumann-minimizer-conjecture-4e9ab74f-bcd.md)

## Original problem

Let D = {x in R^2 : |x| < 1} with boundary S^1, and fix k >= 1 and alpha in (0,1]. For a measurable Gamma_S subset S^1 with |Gamma_S| = 2 pi alpha and Gamma_N = S^1 \ Gamma_S, let sigma_k(Gamma_S) be the k-th positive eigenvalue, counted with multiplicity, of Delta u = 0 in D, partial_n u = sigma u on Gamma_S, and partial_n u = 0 on Gamma_N. Let A_alpha = {rho in L^infty(S^1) : 0 <= rho <= 1 a.e. and integral_{S^1} rho ds = 2 pi alpha}, and let lambda_k(rho) be the k-th positive eigenvalue of Delta u = 0 in D and partial_n u = lambda rho u on S^1. Define sigma_{k,alpha}^▽ = inf_{Gamma_S subset S^1, |Gamma_S|=2 pi alpha} sigma_k(Gamma_S) and lambda_{k,alpha}^▽ = inf_{rho in A_alpha} lambda_k(rho). If I_alpha^{k+1} is the union of the k+1 arcs [pi(2l-alpha)/(k+1), pi(2l+alpha)/(k+1)] of S^1 for l = 1,...,k+1, prove that sigma_k(I_alpha^{k+1}) = sigma_{k,alpha}^▽ = lambda_{k,alpha}^▽.

[Section 5.1, Minimizers for the disk](https://arxiv.org/abs/2509.15975v2)

## Result

The conjecture is false for $k=2$. Fix $0<\delta\le e^{-4000}$ and $\alpha=1-\delta/(2\pi)$. Let $G_2$ consist of two Neumann arcs of length $\delta/2$ centered at angles 0 and $\pi/2$. Let $G_3$ consist of three Neumann arcs of length $\delta/3$ at equally spaced angles. The latter is the complement of the proposed three-arc Steklov set, up to rotation. Set $\rho_m=\mathbf 1_{\mathbb S^1\setminus G_m}$, $m=2,3$. Then

$$
\lambda_2(\rho_2)<\lambda_2(\rho_3).
$$

Thus the witness violates the proposed optimum within its original discrete admissible class, and therefore within the relaxed class. Arc endpoints are immaterial to the weak eigenproblem. The specific value $\delta=e^{-4000}$ is a certified witness.

## Proof and verification

## Original conjecture and strict witness

Kao–Osting–Tan–Viator, [*Extremal Steklov–Neumann Eigenvalues*, arXiv:2509.15975v2, Definition 1.5, Conjecture 1.6(1) and §5.1](https://arxiv.org/html/2509.15975v2), conjecture that \(k+1\) equal, evenly spaced Steklov arcs on the unit circle minimize the \(k\)-th positive eigenvalue of the corresponding weighted Steklov problem. Here discrete partitions use the indicator as density, and both the discrete and relaxed problems fix the total Steklov length \(2\pi\alpha\).

The conjecture is false for \(k=2\). Fix \(0<\delta\le e^{-4000}\) and \(\alpha=1-\delta/(2\pi)\). Let \(G_2\) consist of two Neumann arcs of length \(\delta/2\) centered at angles 0 and \(\pi/2\). Let \(G_3\) consist of three Neumann arcs of length \(\delta/3\) at equally spaced angles. The latter is the complement of the proposed three-arc Steklov set, up to rotation. Set \(\rho_m=\mathbf 1_{\mathbb S^1\setminus G_m}\), \(m=2,3\). Then
\[
                         \lambda_2(\rho_2)<\lambda_2(\rho_3).
\]
Thus the witness violates the proposed optimum within its original discrete admissible class, and therefore within the relaxed class. Arc endpoints are immaterial to the weak eigenproblem. The specific value \(\delta=e^{-4000}\) is a certified witness.

## Exact reciprocal operator

Use real \(L^2(\mathbb S^1,d\theta)\), its mean-zero subspace \(H_0\), and \(L=|D_\theta|^{-1}\) on \(H_0\), extended as zero on constants. Let \(P\) denote orthogonal projection onto \(E=\operatorname{span}\{e_1,e_2\}\), with \(e_1(\theta)=\cos\theta/\sqrt{\pi}\), \(e_2(\theta)=\sin\theta/\sqrt{\pi}\). Let \(Q=I-P\) on \(H_0\). The top eigenvalue of \(L\) is 1 with multiplicity two, and its restriction to \(QH_0\) has norm \(1/2\).

For either configuration write \(g=\mathbf 1_G\), \(\rho=1-g\) and \(M=2\pi-\delta>0\). A positive eigenvalue of \(|D_\theta|u=\lambda\rho u\) satisfies \(\int \rho u=0\), obtained by testing against the constant function. Write \(u=w-\int(\rho w)/M\) with \(w\in H_0\). After conjugating by \(L^{1/2}\) on the mean-zero space, the compact positive semidefinite operator on \(H_0\) for \(\mu=1/\lambda\) is
\[
T=L^{1/2}(M_\rho-\rho\otimes\rho/M)L^{1/2}
  =L-A-B,\qquad
A=L^{1/2}M_gL^{1/2},\quad B=h\otimes h/M,\quad h=L^{1/2}g .
\tag{1}
\]
Here \(v\otimes v\) maps \(w\) to \(\langle v,w\rangle v\), and \(M_\rho,M_g\) are multiplication. Explicitly, an eigenvector \(f\) of \(T\) with \(\mu>0\) gives \(w=L^{1/2}f\in H^{1/2}\), and reversing the algebra produces the weak equation for \(u\) with the stated constant component. Conversely the trace \(u\) of a harmonic Steklov–Neumann eigenfunction lives in \(H^{1/2}\), and \(L^{-1/2}w\in H_0\) yields the reciprocal eigenvector. All weak traces on the disk have a unique harmonic extension. The operator in brackets in (1) encodes a nonnegative weighted variance, so the positive eigenvalues of \(T\), in decreasing order, correspond to the positive \(\lambda_j\) in increasing order with their multiplicities.

## Bounds and the two-eigenvalue reduction

Put \(a=\log(1/\delta)\ge4000\). The convolution kernel (for integration in \(d\theta\)) of \(L\) is
\[
 K_0(t)=-\frac1\pi\log(2|\sin(t/2)|).
\]
Indeed the cosine series is \(\sum_{n\ge1}\cos(nt)/n=-\log(2|\sin(t/2)|)\), which follows from the Taylor series for \(-\log(1-z)\) and radial approximation, or by its Fourier coefficients in \(L^2\). For \(d(t,0)\in(0,\pi]\), \(|K_0(t)|\le 1+\log_+(1/d(t,0))\), using \(2d/\pi\le2|\sin(t/2)|\le d\) and \(2|\sin(t/2)|\le2\). For any measurable \(G\) of length \(\delta\), the layer-cake bound \(|G\cap\{d(t,\cdot)<r\}|\le\min(\delta,2r)\) gives
\[
 \sup_t \int_G |K_0(t-s)|ds
 \le \delta(2+\log(2/\delta))\le \delta(a+3) \eqqcolon b.
\]
The Schur kernel norm bound for \(M_g L M_g\), and \(\|X^*X\|=\|XX^*\|\) with \(X=M_g L^{1/2}\), show \(\|A\|\le b\). Also \(\|h\|^2=\langle g,Lg\rangle\le\delta b\), so \(\|B\|\le\delta b\) because \(M>1\). Write \(F=-A-B\), and \(f=\|F\|\le4\delta a\). For \(a\ge4000\), \(\delta=e^{-a}\) and \(e^a\ge a^8/8!\) give \(f\le1/8\) and \(1048\delta a^3<1\).

By the min–max principle the two largest eigenvalues \(\mu_1,\mu_2\) of \(T\) lie in \([1-f,1+f]\), whereas the remaining spectrum lies in \([0,1/2+f]\). For either \(\mu\) in this two-dimensional cluster, an eigenvector has nonzero \(P\)-part, and the Schur complement of the eigenvalue equation gives a nonzero vector of eigenvalue \(\mu\) for the effective matrix on \(E\)
\[
 I_E + PFP + PFQ(\mu I_{QH_0}-QTQ)^{-1}QFP.
\tag{2}
\]
Let \(S=Q(1-L|_{QH_0})^{-1}Q\) with zero action on \(E\). The two inverses have norms at most 4 and 2, respectively. The resolvent identity bounds their difference by \(16f\) on \(QH_0\), because \(|\mu-1|\le f\) and \(\|QFQ\|\le f\). Thus replacing the last term in (2) by \(PF S F P\) costs at most \(16f^3\). Replacing \(PF S F P\) by \(PASA P\) costs at most \(2(2\delta+\delta^2)b^2\le24\delta^3 a^2\). Together these two errors are bounded by \(1048\delta^3 a^3<\delta^2\). Moreover,
\[
 \|PBP\|=\|Ph\|^2/M\le \delta^2,
\]
since \(\|\int_G(e_1(t),e_2(t))\,dt\|_2\le\delta/\sqrt\pi\) and \(L^{1/2}\) is the identity on \(E\).

For both configurations \(PAP=\delta I_E/(2\pi)\) exactly. In fact, the matrix of \(PAP\) is \(\int_G e(t)e(t)^{\mathsf T}dt\) with \(e=(e_1,e_2)\). The traceless part integrates the second harmonic; for equal arcs it is proportional to \(\sum_j\exp(2\mathrm i c_j)=0\) at the indicated centers \(c_j\). The trace is \(\delta/\pi\). It remains to compare the second-order term in (2).

## The logarithmic self-interactions

The matrix of \(PASA P\) in the two real unit modes is
\[
 \int_{G\times G}e(t)K(t-s)e(s)^{\mathsf T}\,dt\,ds,
 \quad
 K(\theta)=\frac1\pi\sum_{n\ge2}\frac{\cos(n\theta)}{n-1}.
\tag{3}
\]
Indeed the multiplier of \(L^{1/2}SL^{1/2}\) on modes \(|n|\ge2\) is \(1/(|n|-1)\), and vanishes on the constant and first-harmonic modes. Since \(\sum_{n\ge2}(1/(n-1)-1/n)=1\), the difference \(K-K_0\) is bounded by \(2/\pi<1\). For \(d(t,s)\ge1\) this gives \(|K(t-s)|\le2\); for \(0<d(t,s)\le1\) it gives
\[
 \left|K(t-s)-\frac1\pi\log\frac1{d(t,s)}\right|\le2.
\]

Different gaps in either configuration have mutual distance at least 1 when \(\delta\le e^{-4000}\), so their total contribution in operator norm is at most \(2\delta^2\) (use \(\|e(t)\|\le1\)). Within a single gap of length \(\ell=\delta/m\) centered at \(c\), the residual bounded kernel contributes at most \(2\ell^2\). The map \(e\) is 1-Lipschitz in angle, so replacing \(e(t)e(s)^{\mathsf T}\) by \(e(c)e(c)^{\mathsf T}\) changes the logarithmic integral by at most
\(\ell^3(\log(1/\ell)+3/2)\le (5/2)\ell^2\), where
\[
 \int_0^\ell\int_0^\ell\log\frac1{|t-s|}\,dt\,ds
     =\ell^2\left(\log\frac1\ell+\frac32\right).
\]
Replacing \(\log(1/\ell)+3/2\) by \(a\) in the constant-mode expression costs at most \(3\ell^2\) because \(m\le3\). If \(v(c)=(\cos c,\sin c)^{\mathsf T}\), these estimates imply, with matrix norm,
\[
 \left\|PASA P-\frac{\delta^2 a}{\pi^2m^2}\sum_{j=1}^m
                     v(c_j)v(c_j)^{\mathsf T}\right\|
    \le10\delta^2 .
\tag{4}
\]
The center sum is \(m I_E/2\), for both the two orthogonal vectors and the three equispaced vectors.

Combining (2)–(4), for **each** of the two largest eigenvalues for either configuration,
\[
 \left|\mu_j(\rho_m)-\left(1-\frac{\delta}{2\pi}
          +\frac{\delta^2 a}{2m\pi^2}\right)\right|
 \le12\delta^2,\quad j=1,2,\quad m=2,3 .
\]
There is no unassigned branch here: the leading effective matrix is scalar, so the displayed enclosure applies to either cluster eigenvalue separately. Therefore
\[
 \mu_2(\rho_2)-\mu_2(\rho_3)
       \ge \left(\frac{a}{12\pi^2}-24\right)\delta^2>0
\]
at \(a\ge4000\) (use \(\pi^2<10\)). Taking reciprocals reverses this strict order and proves the witness.

## Closest precedents and source scope

- The exact original assertion is Conjecture 1.6(1) in arXiv v2, and the boundary formula is Definition 1.5. [Theorem 1.7(3) and §3.2](https://arxiv.org/html/2509.15975v2#S3.SS2) describe the linearized problem at \(\alpha=1\), as made explicit immediately after Theorem 1.7. The two displayed competitors have the identical **exact** first-order matrix; the strict comparison uses the next \(\delta^2\log(1/\delta)\) term. The author's first-order conclusion in this respect does not decide the counterexample. The [VoR, SIAM J. Control Optim. 64 (2026), 2139–2162](https://epubs.siam.org/doi/10.1137/25M180069X), and [Osting's publication page](https://braxtonosting.org/pub.html) were identified. The SIAM PDF route returned the landing page/abstract, which still describes numerical and asymptotic evidence in favor of the conjecture. The exact openly readable statement used here is arXiv v2.
- Ammari–Imeri–Nigam, [*Optimization of Steklov–Neumann eigenvalues*, arXiv:1907.11147 §3 and Theorem 4.2](https://arxiv.org/pdf/1907.11147), take a small Neumann insertion and derive eigenvalue perturbations and a leading Green-function variation for a single interval. This does not supply the strict competition between two orthogonal and three equispaced gaps, with a tied two-dimensional reciprocal eigenspace. Mixed Steklov results for small **Steklov** windows or high-frequency asymptotics change the regime. [Lamberti et al.'s weighted Steklov optimization paper](https://doi.org/10.1007/s00245-026-10438-8) has strictly positive density lower bound and characterizes optimizers rather than this second-eigenvalue comparison for indicator densities.
- Author site and recent works (including arXiv:2610.25787, on free-boundary minimal tori), exact and structural code/Lean, issue/PR/commit search, and the AIM spectral catalogue did not identify this strict comparison. The lane 04 bilingual V4 query returned different model or index scope entries and no proof component is used. The counterexample is analytic with an explicit interval, and does not depend on finite precision eigenvalue calculations.
