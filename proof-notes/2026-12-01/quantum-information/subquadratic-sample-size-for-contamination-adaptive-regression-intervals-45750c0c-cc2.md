# Subquadratic sample size for contamination-adaptive regression intervals

[Research question card](../../../problems/quantum-information/subquadratic-sample-size-for-contamination-adaptive-regression-intervals-45750c0c-cc2.md)

## Original problem

For i.i.d. observations satisfying y_i=X_i^T b+z_i, where b=(beta,theta^T)^T in R^p, beta is a specified regression coefficient, X_i=(x_i,w_i^T)^T is independent of z_i and has symmetric sub-Gaussian one-dimensional projections with nondegenerate truncated second moments, and z_i iid~(1-epsilon)N(0,1)+epsilon Q for an arbitrary contamination distribution Q and an unknown contamination proportion epsilon in [0,1), what is the minimax sample-size requirement, as a function of p and epsilon, for constructing a confidence interval for beta that has coverage at least 1-alpha uniformly over Q and length of order 1/sqrt(n(1-epsilon)^2), for every alpha in (0,1)? In particular, is the sufficient condition p^2/[n(1-epsilon)^4] <= c for the paper's procedure information-theoretically necessary even without computational constraints, or can another procedure achieve this guarantee under a strictly weaker dependence on p and/or epsilon?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 2, Main Results; quote: "In contrast, under Huber’s contamination model (2), the optimal sample complexity for confidence interval construction remains unknown. In particular, it is unclear whether the quadratic dependence on p is information-theoretically necessary, even without computational constraints, or whether it can be improved by alternative procedures. Establishing the exact dependence on p and epsilon, as well as understanding possible gaps between information-theoretic and computational limits, are important"](https://arxiv.org/abs/2511.07605)

## Result

Under the exact original Assumption A and i.i.d. noise $qN(0,1)+(1-q)Q$, $q=1-\epsilon\in(0,1]$, there is one interval procedure using neither $q$ nor $Q$ such that for every fixed $0<\eta<1$, constants $A,C$ depending only on $\eta$ and the design constants give

$$
\Pr\left\{\beta\in I,\ |I|\le \frac{C}{\sqrt n q}\right\}\ge1-\eta
  \qquad \text{if } n\ge A p^{3/2}q^{-3}.
$$

The condition is strictly weaker in dimension and contamination than the one in the paper. This resolves the original quadratic-necessity question. The precise minimax transition exponent remains open here.

## Proof and verification

**Source.** Dong Xie, Chao Gao and John Lafferty, *Confidence Intervals for Linear Models with Arbitrary Noise Contamination*, [arXiv:2511.07605v2 §2 after Theorem 1 and Remarks 1–3](https://arxiv.org/html/2511.07605v2#S2). [Biometrika 113(4), asag058, 2026](https://doi.org/10.1093/biomet/asag058). In the original independent response-noise mixture, the authors ask in particular whether \(p^2/[n(1-\epsilon)^4]\) small is information-theoretically necessary for their joint coverage and width target.

**Scope.** Under the exact original Assumption A and i.i.d. noise \(qN(0,1)+(1-q)Q\), \(q=1-\epsilon\in(0,1]\), there is one interval procedure using neither \(q\) nor \(Q\) such that for every fixed \(0<\eta<1\), constants \(A,C\) depending only on \(\eta\) and the design constants give
\[
  \Pr\left\{\beta\in I,\ |I|\le \frac{C}{\sqrt n q}\right\}\ge1-\eta
  \qquad \text{if } n\ge A p^{3/2}q^{-3}.
\]
The condition is strictly weaker in dimension and contamination than the one in the paper. This resolves the original quadratic-necessity question. The precise minimax transition exponent remains open here.

## 1. A usable pilot at the linear dimension scale

Write \(Y=X^\top b+Z\), \(b=(\beta,\theta)\), \(X=(x,W)\), and \(g(u)=\tanh u\), \(\ell(u)=\log\cosh u\). The law of \(X\) is centrally symmetric by the one-dimensional symmetry in Assumption A and Cramér–Wold. There are design-dependent positive constants \(c,C\) with
\(\lambda_{\min}(\Sigma_X)\ge c,\ \lambda_{\max}(\Sigma_X)\le C\), and all fixed-order moments of a projection bounded by the corresponding power of its coefficient norm. This follows from the truncated second moment lower bound and the sub-Gaussian tails.

For an independent sample of size \(m\), the log-cosh regression pilot \(\widehat b\) satisfies
\[
           \|\widehat b-b\|\le C_\delta \frac{\sqrt{p/m}}q               \tag{1}
\]
with failure probability at most \(\delta\) when \(m\ge A_\delta p/q^2\). Here and below fixed confidence constants may depend on \(\delta\) and the design constants. To prove (1), the gradient at \(b\) has mean zero by \(E X=0\) and independence, and expected squared norm at most \(E\|X\|^2/m\le Cp/m\) by \(|g|\le1\). This gives a gradient bound \(C_\delta\sqrt{p/m}\).

For curvature take a nonnegative bounded Lipschitz function \(\psi\), equal to \(t^2\) for \(|t|\le K_2\) and zero for \(|t|\ge2K_2\), with \(0\le\psi(t)\le t^2\). For each unit vector \(u\), independence gives \(E[\mathbf1_{|Z|\le1}\psi(u^\top X)]\ge c_0q\) by Assumption A. The supremum of the absolute empirical deviations over \(u\) has expectation \(O(\sqrt{p/m})\): symmetrize and apply the Lipschitz contraction inequality to the functions \(\psi(u^\top(\mathbf1_{|Z|\le1}X))\), then use \(E\|\sum_i\varepsilon_i\mathbf1_{|Z_i|\le1}X_i\|\le C\sqrt{mp}\). Markov's inequality at fixed confidence and \(m\ge A_\delta p/q^2\) yield the uniform empirical lower bound \(c_0q/2\). On this event, for \(\|h\|=r\le (2K_2)^{-1}\) each term with \(|Z|\le1\) and \(|(h/r)^\top X|\le2K_2\) has positive loss curvature \(\ell''\ge\operatorname{sech}^2(2)\) along its residual segment. The quadratic remainder of the empirical loss above its tangent is at least \(c_1 qr^2\). Take \(r=A'_\delta\sqrt{p/m}/q\) with the constant large enough to dominate the gradient contribution and \(A_\delta\) large enough that \(r\le (2K_2)^{-1}\). The convex loss then increases on the whole sphere of radius \(r\), so every minimizer lies inside. A minimizer exists on the full-rank design event since \(\ell(u)\ge |u|-\log 2\) and the fitted norm is coercive when \(X_i\) span. This full-rank event follows either from covariance concentration when \(m\ge A_\delta p\), or from the empirical truncated lower bound just proved. The pilot can use a fixed fallback on rank deficiency. No step of computing the pilot uses \(q\).

## 2. The two independent pilot errors

Split the observations deterministically into three disjoint samples with sizes within a fixed factor of \(n\). Use (1) on the first. On the second, of size \(m_a\), regress \(x\) on \(W\) by least squares and call the coefficient \(\hat a\). Put
\[
 a_0=\Sigma_{WW}^{-1}E[Wx],\quad r=x-a_0^\top W,\quad
 e=\hat a-a_0,\quad V=x-\hat a^\top W,\quad
 u=m_a^{-1}\sum W_i r_i,\quad
 \widehat\Sigma=m_a^{-1}\sum W_iW_i^\top.
\]
For \(p=1\) interpret all \(W\) terms as absent; the same argument then just has \(V=x\). Otherwise \(E[Wr]=0\) and \(\|a_0\|\le C\) by the covariance bounds. On the invertibility event \(e=\widehat\Sigma^{-1}u\). For fixed failure probability, \(\|\widehat\Sigma-\Sigma_{WW}\|_{\mathrm{op}}\le C\sqrt{p/n}\) when \(n\ge Cp\) by the usual sub-Gaussian covariance bound (also the original paper's Lemma 10). Moreover \(E\|u\|^2\le Cp/n\) by projection fourth moments and the bound on \(\|a_0\|\). In particular \(\|e\|\le C\sqrt{p/n}\).

Set \(\hat\gamma=\hat\theta+\hat\beta\hat a\), and define the error
\[
 \Delta=\hat\gamma-\theta-\beta\hat a
     =\Delta_0+(\hat\beta-\beta)e,\qquad
 \Delta_0=\hat\theta-\theta+(\hat\beta-\beta)a_0.
\]
Then \(\|\Delta\|\le C\sqrt{p/n}/q\) on the pilot events. More sharply, condition on the first sample so \(\Delta_0\) is fixed independently of the second. The scalar \(\Delta_0^\top u\) has mean zero and variance at most \(C\|\Delta_0\|^2/n\), again by projection fourth moments. Hence
\[
 |e^\top\Sigma_{WW}\Delta_0|
 =|u^\top\Delta_0+e^\top(\Sigma_{WW}-\widehat\Sigma)\Delta_0|
 \le C\|\Delta_0\|(1/\sqrt n+p/n).
\]
Adding the term \(|\hat\beta-\beta|\,e^\top\Sigma_{WW}e\), at any fixed failure probability,
\[
                 |e^\top\Sigma_{WW}\Delta|
      \le C\left(\frac{\sqrt p}{nq}+\frac{p^{3/2}}{n^{3/2}q}\right).       \tag{2}
\]
Independence is used only for the scalar product of the two pilot errors, retaining its actual direction rather than bounding both factors by norms.

## 3. A cubic population bias and an observable interval

In the validation sample of size \(m_v\), compute
\[
 H(t)=m_v^{-1}\sum_i V_i g(V_i t+\hat\gamma^\top W_i-Y_i),\qquad
 \hat s^2=m_v^{-1}\sum_i V_i^2 .
\]
Report the interval \(\{t\in\mathbb R:|H(t)|\le D_\eta\hat s/\sqrt{m_v}\}\), with a fixed arbitrary fallback if the set is empty. This is an interval because each term is nondecreasing and continuous in \(t\). It uses observed data and confidence level only. Rank failures of pilot samples also admit a fixed fallback.

Condition on both pilots. For a fresh observation write
\[
    M(h)=E[V g(hV+\Delta^\top W-Z)],\qquad s^2=E[V^2].
\]
On the pilot success event, \(c\le s^2\le C\) and \(E[V^4]\le C s^4\), by \(\hat a\) bounded and the covariance and sub-Gaussian assumptions. By Taylor expansion with bounded third derivative at \(-Z\), the constant term in \(M(0)\) vanishes as \(E V=0\). The linear term is \(-E[g'(-Z)]\,e^\top\Sigma_{WW}\Delta\), since \(E Wr=0\). The quadratic term vanishes **exactly**: \(E[V(\Delta^\top W)^2]=0\) by central symmetry, and \(Z\) is independent of the design. The remainder is bounded by a constant times \(E|V||\Delta^\top W|^3\le C\|\Delta\|^3\) by the same projection moment bounds. Thus
\[
 |M(0)|\le C\left(\frac{\sqrt p}{nq}+
                  \frac{p^{3/2}}{n^{3/2}q}+
                  \frac{p^{3/2}}{n^{3/2}q^3}\right).                    \tag{3}
\]
When \(n\ge A p^{3/2}/q^3\), one can make (3) at most \(s/\sqrt{m_v}\) by increasing \(A\).

For \(|h|\le h_0\), the derivative \(M'(h)=E[V^2 g'(hV+\Delta^\top W-Z)]\). Restrict to \(|Z|\le1\), \(|hV|\le1/2\), and \(|\Delta^\top W|\le1/2\), where \(g'\ge\operatorname{sech}^2(2)\). The first event has probability at least \(c_2q\) independently of the others. The lost \(V^2\) expectation from the other two events is at most
\[
        4h_0^2E[V^4]+4E[V^2(\Delta^\top W)^2]
         \ \le\ C(h_0^2+\|\Delta\|^2).
\]
Hence \(M'(h)\ge c_3 q\) throughout \([-h_0,h_0]\) for \(h_0,\|\Delta\|\) bounded by small design-dependent constants.

Conditionally on the successful pilots, the deviations \(|H(\beta+h)-M(h)|\) are at most \(U_\eta s/\sqrt{m_v}\) simultaneously at \(h=0,\pm h_0\) with arbitrarily prescribed fixed confidence, since the summand variance is at most \(s^2\). Chebyshev and the fourth moment bound also give \(\hat s\in[s/2,2s]\) at that confidence. Choose \(D_\eta>2(U_\eta+1)\) and \(h_0=B_\eta/(\sqrt{n}q)\) with \(B_\eta\) large enough, using the uniform upper bound on \(s\), that \(c_3qh_0>(2D_\eta+U_\eta+1)s/\sqrt{m_v}\). Increase \(A\) so that \(h_0,\|\Delta\|\) are small enough for the derivative bound. On the joint event, the interval contains \(\beta\), while \(H(\beta-h_0)<-D_\eta\hat s/\sqrt{m_v}\) and \(H(\beta+h_0)>D_\eta\hat s/\sqrt{m_v}\). Monotonicity confines the full interval to that bracket. Choose the failure allowances in the pilot and validation events to sum to at most \(\eta\), proving joint coverage and width, uniformly over arbitrary \(Q\) and regression vector.

## 4. Exact comparison

At fixed \(q>0\), the new theorem gives the same joint guarantee for \(p\) of order \(n^{2/3}\) with a sufficiently small prefactor, whereas the quadratic requirement only permits order \(n^{1/2}\). The stronger dependence on \(q\) was not needed either. The source's §4.2 Taylor expansion bounds the quadratic term by a norm product while estimating both nuisances and testing on the same sample. By splitting the samples, the population quadratic coefficient is well defined at fixed nuisances, and the source's own central symmetry eliminates it. The direction of the linear covariance-product error is retained by conditioning on the independent first pilot.

D'Orsi–Novikov–Steurer [ICML 2021](https://proceedings.mlr.press/v139/d-orsi21a.html) provide Huber-type robust point estimation under oblivious contamination, supporting the pilot strategy. The source discusses Wen et al.'s lower-dimensional clean-noise interval theory and sparse-inference lower bounds, which concern different classes. Other recent works on adaptive response contamination and experiment-level failure impose other contamination contracts or address a different decision. Exact article, author bibliography, recent preprints and GitHub/Lean searches did not locate this sample size improvement. Publisher bibliographic data were available; the precise original open question and Assumption A were read in arXiv v2.
