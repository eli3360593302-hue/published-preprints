# when the worst quadratic attains the sharp extrapolation error

[Research question card](../../../problems/open-systems/when-the-worst-quadratic-attains-the-sharp-extrapolation-error-609897b9-81f.md)

## Original problem

For every integer n >= 1, every nu > 0, every x_0 in R^n, and every affinely independent ordered set Theta = {x_1,...,x_{n+1}} in R^n, let f_hat be the affine interpolant of f on Theta and let C^{1,1}_nu(R^n) be the class of continuously differentiable f:R^n->R satisfying ||Df(u)-Df(v)|| <= nu||u-v|| for all u,v in R^n. Let ell_1,...,ell_{n+1} be the affine Lagrange functions for Theta, ordered so that ell_1(x_0) >= ... >= ell_{n+1}(x_0), set ell_0=-1, I_+={i in {0,...,n+1}: ell_i(x_0)>0}, and I_-={i in {0,...,n+1}: ell_i(x_0)<0}. Define G=sum_{i=1}^{n+1} ell_i(x_0)(x_i-x_0)(x_i-x_0)^T, let lambda_1,...,lambda_n be its eigenvalues, and set underline{z}(Theta,x_0)=(nu/2)sum_{k=1}^n|lambda_k|. Let Y have rows (x_i-x_0)^T, let Y_+ and Y_- be the rows indexed by I_+ and I_-\{0}, respectively, let P_- have as columns orthonormal eigenvectors of G for its negative eigenvalues, and define M=diag((ell_i(x_0))_{i in I_+})Y_+P_-(Y_-P_-)^{-1}; define mu_ij as the entry of M in row i and the column indexed by j for i in I_+ and j in I_-\{0}, and define mu_i0=ell_i(x_0)-sum_{j in I_-\{0}}mu_ij. If underline{z}(Theta,x_0) equals z(Theta,x_0):=max_{f in C^{1,1}_nu(R^n)}|f_hat(x_0)-f(x_0)|, must mu_ij >= 0 for every (i,j) in I_+ x I_-?

[Section 8](https://arxiv.org/abs/2307.00358)

## Result

**Conclusion.** $z(\Theta,x_0)=\underline z(\Theta,x_0)$ if and only if every specified $\mu_{ij}\geq0$. Sufficiency is original Theorem 5.1. The new necessity follows by turning the full finite jet optimization dual into a finite absorbing chain with a martingale coordinate, then using uniqueness of barycentric coordinates in the *original* negative spectral simplex.

## Proof and verification

Original: Cao–Wen–Yuan, [arXiv:2307.00358v3 §8](https://arxiv.org/html/2307.00358v3#S8), final discussion after the bivariate result. The same question is at the end of [v1 §7](https://arxiv.org/pdf/2307.00358v1). Scope is every dimension, every affinely independent sample simplex, its original extrapolation point and smoothness bound \(\nu>0\), and the actual multipliers of Theorem 5.1. The [published version](https://doi.org/10.1080/10556788.2026.2678174) was accepted the same date as v3, 19 May 2026. The v3 expressly retains the question. The authors' earlier [2209.12606](https://arxiv.org/abs/2209.12606), the screened author publication page, later RSSM simplicial-search work by Cao–Hu–Wang, and direct title/GitHub/Lean searches offered no equivalent necessity theorem. Taylor–Hendrickx–Glineur's finite interpolation theorem is a proof input, as in the original; it does not state this necessity.

**Conclusion.** \(z(\Theta,x_0)=\underline z(\Theta,x_0)\) if and only if every specified \(\mu_{ij}\geq0\). Sufficiency is original Theorem 5.1. The new necessity follows by turning the full finite jet optimization dual into a finite absorbing chain with a martingale coordinate, then using uniqueness of barycentric coordinates in the *original* negative spectral simplex.

## 1. The exact finite optimization

For brevity let \(\ell_i=\ell_i(x_0)\), with \(\ell_0=-1\), and \(I_+=\{i:\ell_i>0\}\), \(I_-=\{i:\ell_i<0\}\). If \(x_0\) is a sample vertex, the error is zero and the sole multiplier from the only positive index to \(0\) is \(1\). Otherwise all sites are distinct. Only retain \(I=I_+\cup I_-\) in the optimization; dropped sites do not enter the objective and every feasible finite jet below extends on all of \(\mathbb R^n\). Set \(g(x)=f(x)+\nu\|x\|^2/2\), \(u_i=g(x_i)\), \(q_i=\nabla g(x_i)\). The \(f\) class in the original corresponds exactly to all convex \(2\nu\)-smooth \(g\). For the backward implication, the convex \(2\nu\)-smooth gradient is \(1/(2\nu)\)-cocoercive, so
\[
 \|(\nabla g(x)-\nabla g(y))-\nu(x-y)\|^2
 \le \nu^2\|x-y\|^2.
\]
The forward implication follows from the first-order lower quadratic estimate for \(f\), and the triangle inequality for its shifted gradient.

The finite smooth-convex interpolation theorem ([Taylor, Hendrickx, Glineur, Theorem 4 with \(\mu=0\)](https://arxiv.org/abs/1502.05666), equivalent to the original paper's two-sided Eq. (13)) states that allowable jets are *exactly* those satisfying for every ordered pair \(i\ne j\)
\[
 C_{ij}(u,q)=u_i-u_j+q_i\cdot(x_j-x_i)
         +\frac{\|q_j-q_i\|^2}{4\nu}\le0.                 \tag{1}
\]
The absolute-error maximization equals the signed one by \(f\mapsto-f\). Apart from a constant independent of the jets, the signed objective is \(\sum_i\ell_i u_i\). The jets of \(g(x)=\nu\|x\|^2/2\) are strictly feasible: \(C_{ij}=-\nu\|x_i-x_j\|^2/4<0\). Thus finite-dimensional Slater/KKT gives nonnegative multipliers on all ordered constraints at any optimal jet, including the jet of the quadratic when the equality in the conjecture holds.

## 2. Stationarity has a harmonic coordinate

Let \(G=\sum_i\ell_i(x_i-x_0)(x_i-x_0)^{\mathsf T}\), take the paper's \(H^\star=\nu\,\mathrm{sign}(G)\), and let \(P_-\) have orthonormal columns spanning the negative eigenspace. The optimal quadratic from (22)–(23) has shifted jet \(q_i^\star=(\nu I+H^\star)x_i\); one can take its affine part to be zero. Write \(m_i=P_-^{\mathsf T}(x_i-x_0)\) and \(\lambda_{ij}\ge0\) for the KKT multiplier of \(C_{ij}\), setting \(\lambda_{ii}=0\). By stationarity in \(u_i\),
\[
 \mathrm{out}_i-\mathrm{in}_i=\ell_i,\qquad
 \mathrm{out}_i=\sum_j\lambda_{ij},\quad
 \mathrm{in}_i=\sum_j\lambda_{ji}.
 \tag{2}
\]
A derivative in \(q_i\) of an outbound constraint \(C_{ij}\) at that jet is \((x_j-x_i)-(q_j^\star-q_i^\star)/(2\nu)\). An inbound constraint \(C_{ji}\) contributes only \((q_i^\star-q_j^\star)/(2\nu)\). Its projection onto the negative eigenspace vanishes because \(P_-^{\mathsf T}(\nu I+H^\star)=0\). Projecting stationarity in \(q_i\) therefore gives
\[
 \sum_j\lambda_{ij}(m_j-m_i)=0.                          \tag{3}
\]
This uses the sign of the Hessian at the actual quadratic optimum. It makes no assumption that the optimization's KKT certificate is unique or that it only uses positive-to-negative edges.

## 3. Absorption yields the paper's actual coefficients

Let \(s_i=(\ell_i)_+\), \(t_i=(-\ell_i)_+\), and \(a_i=\mathrm{out}_i+t_i=\mathrm{in}_i+s_i\). Ignore sites with \(a_i=0\). At \(i\), send probability \(\lambda_{ij}/a_i\) to \(j\) and absorb at \(i\) with probability \(t_i/a_i\), keeping the coordinate at its value \(m_i\) after absorption. All sites with \(s_i>0\) have \(a_i>0\); any positive-flow edge has endpoints in this reduced finite set. The substochastic live transition matrix \(K_{ij}=\lambda_{ij}/a_i\) satisfies \(a=s+aK\) in row notation, by (2). Hence the total live occupation \(\sum_{r=0}^N sK^r=a-aK^{N+1}\le a\), for every \(N\). Its total mass remains bounded by \(\sum_i a_i<\infty\). Thus absorption occurs almost surely from every positive site, and the stopping site \(Z\) belongs to \(I_-\). Equation (3) makes the coordinate process a bounded martingale. Taking expectation at step \(r\) and using bounded convergence at absorption yields
\[
 m_i=\mathbb E_i[m_Z]\quad(i\in I_+).
\]
Consequently \(\beta_{ij}=\ell_i\Pr_i(Z=j)\ge0\) satisfies \(\sum_{j\in I_-}\beta_{ij}=\ell_i\), \(\sum_{j\in I_-}\beta_{ij}m_j=\ell_i m_i\).

The negative vertices \(m_j\) are affinely independent: \(m_0=0\), and the matrix with the other \(m_j^{\mathsf T}\) as rows is \(Y_-P_-\), invertible by original Lemma 5.3; when \(I_-=\{0\}\) the one-point statement is immediate. The paper's \(\mu_{ij}\) satisfy these same row equations by Lemma 5.5 (27), (29) projected onto \(P_-\). Thus uniqueness of the coefficients yields \(\mu_{ij}=\beta_{ij}\ge0\) for all original pairs. If some original \(\mu_{ij}<0\), the exact QCQP cannot have the quadratic as optimizer, so the sharp error is strictly larger than its quadratic lower bound. This proves the original all-dimensional necessity.
