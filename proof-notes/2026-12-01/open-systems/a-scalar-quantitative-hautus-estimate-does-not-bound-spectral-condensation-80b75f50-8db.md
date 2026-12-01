# A scalar quantitative Hautus estimate does not bound spectral condensation

[Research question card](../../../problems/open-systems/a-scalar-quantitative-hautus-estimate-does-not-bound-spectral-condensation-80b75f50-8db.md)

## Original problem

Does the quantitative estimate (1.4) control the condensation index c(Lambda) in the general case when retaining the structural rank-one pair assumption (1.9), without requiring its equality to the Bohr index?

Keep source spectrum conditions, Riesz eigenbasis, structural (1.9) and sufficient observation (1.10), but no a priori equality of the two indices. A bounded scalar observation and real positive self-adjoint simple spectrum are admissible. Test every z with Re z>0 as in (1.4).

[arXiv v1 Remark 3.1 first paragraph immediately after proof of Proposition 3.1; final author deposited version also p. 19](https://arxiv.org/pdf/2401.17051v1#page=19)

## Result

This answers the structured question in Remark 3.1 of Ammar Khodja, Benabdallah, González-Burgos and Morancey. Under the source's spectrum hypothesis, an orthonormal eigenbasis, an admissible scalar observation, and both (1.9) and (1.10), there is a family with $T^*=\operatorname{Bohr}(\Lambda)=1$ in every member and $c(\Lambda)$ taking every positive integer value and $+\infty$. For every $T>1$, the constants in (1.4) can be chosen simultaneously for the entire family. At $T=1$ the estimate fails in every member. [Original Remark 3.1](https://arxiv.org/html/2401.17051v1#S3.SS1), [final author deposit, p. 19](https://idus.us.es/bitstreams/92c08cfe-a9fb-41f9-8767-8589f308fd02/download#page=19).

## Proof and verification

**Scope.** This answers the structured question in Remark 3.1 of Ammar Khodja, Benabdallah, González-Burgos and Morancey. Under the source's spectrum hypothesis, an orthonormal eigenbasis, an admissible scalar observation, and both (1.9) and (1.10), there is a family with \(T^*=\operatorname{Bohr}(\Lambda)=1\) in every member and \(c(\Lambda)\) taking every positive integer value and \(+\infty\). For every \(T>1\), the constants in (1.4) can be chosen simultaneously for the entire family. At \(T=1\) the estimate fails in every member. [Original Remark 3.1](https://arxiv.org/html/2401.17051v1#S3.SS1), [final author deposit, p. 19](https://idus.us.es/bitstreams/92c08cfe-a9fb-41f9-8767-8589f308fd02/download#page=19).

## 1. Construction and original hypotheses

Fix \(r\in\{2,3,\ldots\}\cup\{\infty\}\). For \(n\ge 1\), put
$$
q_n=n^3,\qquad \delta_n=e^{-q_n},\qquad
m_n=\min(n,r),\qquad
\lambda_{n,j}=q_n+j\delta_n\quad (0\le j<m_n).
$$
On \(\ell^2\) of these indices, let \(A=A^*\) be the self-adjoint diagonal operator \(A e_{n,j}=-\lambda_{n,j}e_{n,j}\) with its maximal domain. Its semigroup is contractive. The eigenvalues are positive, normally ordered and simple, since their \(n\)-th cluster lies in \([q_n,q_n+1/4)\) and distinct clusters are separated by more than \(6\). The standard basis is complete, and
$$
\sum_{n,j}\lambda_{n,j}^{-1}\le \sum_n n^{-2}<\infty .
$$
These are the source's full spectral hypotheses. Define
$$
B^*v=\sum_{n,j}n^{-2}v_{n,j}.
$$
This observation is bounded, with squared norm \(\sum_n m_n n^{-4}\le\sum_n n^{-3}\), independently of \(r\). Contractivity gives (1.2) with constant at most \(T\|B^*\|^2\). As the range of \(B^*\) is scalar, its restriction to any two-dimensional span of distinct eigenvectors has a kernel, giving (1.9). Every observed eigenvector has size \(n^{-2}\), so \(n^{-2}e^{\varepsilon\lambda_{n,j}}\to\infty\) for all \(\varepsilon>0\), giving (1.10).

## 2. The all-complex-parameter estimate and the pairwise gap

Write \(R=(A^*+z)v\) and \(s=\Re z>0\). For \(s\le1/2\), every \(|z-\lambda_{n,j}|\ge1/2\), so \(\|v\|\le2\|R\|\), and the weighted residual in (1.4) suffices with a uniform constant. The same argument with \(\|v\|\le4\|R\|\) applies whenever the distance of \(z\) to the spectrum is at least \(1/4\), since \(s^2 e^{-2Ts}\) is bounded.

Otherwise, take an eigenvalue \(\lambda_{n,j_0}\) nearest to \(z\), with distance below \(1/4\). The nearest element exists because the real eigenvalues tend to infinity. All eigenvalues outside cluster \(n\) are at distance at least \(1\), so the corresponding component \(v_{\rm out}\) satisfies \(\|v_{\rm out}\|\le\|R\|\). For any \(j\ne j_0\) in cluster \(n\), the triangle inequality and nearest choice give \(|z-\lambda_{n,j}|\ge\delta_n/2\). Hence the other coordinates \(v_{\rm rem}\) in that cluster satisfy \(\|v_{\rm rem}\|\le 2e^{q_n}\|R\|\). The remaining coordinate is recovered from the scalar observation:
$$
|v_{n,j_0}|\le
n^2\bigl(|B^*v|+\|B^*\|\|v_{\rm out}\|\bigr)
  +\sqrt{m_n-1}\,\|v_{\rm rem}\|.
$$
In this case \(|q_n-s|\le1/2\). All polynomial factors in \(n\), together with the factors \(s^2\) and \(s\) from the denominators of (1.4), are absorbed in \(e^{2(T-1)s}\) for \(T>1\), uniformly in \(r\). This proves (1.4) for every \(z\) in its original half-plane.

Take \(n\ge2\), \(v=e_{n,0}-e_{n,1}\) and \(z=q_n\). The observation is zero, the residual norm is \(\delta_n\), and (1.4) requires \(2\le C_Tq_n^{-2}e^{2(T-1)q_n}\). This fails for \(T\le1\), so (1.5) gives \(T^*=1\). The nearest other eigenvalue in every cluster with \(n\ge2\) is at distance \(\delta_n\), whether the chosen element is interior or an endpoint. It follows that \(\operatorname{Bohr}(\Lambda)=1\).

## 3. The full condensation index

The canonical product \(E\) in (1.8) converges normally and its derivative at a root \(\lambda=\lambda_{n,j}\) is given by
$$
|E'(\lambda)|=\frac{2}{\lambda}
\prod_{\substack{0\le u<m_n\\ u\ne j}}
\left|1-\frac{\lambda^2}{\lambda_{n,u}^2}\right|
\prod_{\substack{k\ne n\\0\le u<m_k}}
\left|1-\frac{\lambda^2}{\lambda_{k,u}^2}\right|.
\tag{1}
$$
At a fixed finite \(r\), each internal factor in (1) has logarithm \(-q_n+O_r(\log(n+1))\), since its exact magnitude is \(|j-u|\delta_n(\lambda+\lambda_{n,u})/\lambda_{n,u}^2\). The external factors with \(k\le 2n\) have magnitude between \(C^{-1}(n+1)^{-3}\) and \(C(n+1)^6\). The lower bound uses their intercluster separation and \(|1-\lambda^2/\lambda_{k,u}^2|\ge|\lambda-\lambda_{k,u}|/\lambda_{k,u}\). There are \(O_r(n)\) such factors. For \(k>2n\), \(\lambda^2/\lambda_{k,u}^2\le C(n/k)^6<1/2\), and the sum of absolute logarithms is \(O_r(n)\). Thus, uniformly over \(j\),
$$
\log|E'(\lambda_{n,j})|=-(r-1)q_n+O_r(n\log(n+1)).
$$
Definition 1.1 gives \(c(\Lambda)=r-1\).

For \(r=\infty\), use \(j=0\). Every internal factor with \(1\le u<n\) is at most \(2u e^{-q_n}/q_n\). The factors with \(k>2n\) are at most one. For the external \(k\le 2n\) there are \(O(n^2)\) factors, and the upper bound \(C(n+1)^6\) above still applies. Taking logarithms in (1) gives
$$
\log|E'(q_n)|\le -(n-1)q_n+O(n^2\log(n+1)).
$$
As \(q_n=n^3\), the negative logarithm divided by \(q_n\) tends to \(+\infty\) along these roots. This gives \(c(\Lambda)=+\infty\).

## 4. What the indices measure

The resolvent test recovers at most one unresolved coordinate from the scalar observation, and all other coordinates are controlled by their individual distances to \(z\). Formula (1) multiplies all the small intra-cluster separations. This is why increasing the cluster cardinality changes \(c(\Lambda)\) while the pairwise scale and the entire family of estimates (1.4) at \(T>1\) stay fixed.

The same difference is visible in actual time integration. The finite vector \(w=\sum_{j=0}^{m_n-1}(-1)^j\binom{m_n-1}{j}e_{n,j}\) has \(B^*e^{tA^*}w=n^{-2}e^{-q_nt}(1-e^{-\delta_n t})^{m_n-1}\), while its zeroth coordinate at time \(T\) is \(e^{-q_nT}\). For any fixed \(k\ge1\) with \(k<m_n\), use the analogous vector with entries \(j=0,\ldots,k\). The integrated squared observation is at most
$$
n^{-4}\delta_n^{2k}\int_0^\infty e^{-2q_nt}t^{2k}\,dt
=\frac{n^{-4}\delta_n^{2k}(2k)!}{(2q_n)^{2k+1}}.
$$
This rules out null controllability for \(T\le r-1\) when \(r\) is finite and for every finite \(T\) when \(r=\infty\). For finite \(r\), source Proposition 1.1 and the convergence argument following Remark 3.1 already give null controllability for \(T>r-1\) using (1.10). The additional time-domain calculation interprets the example and is part of the same result.

**Relation to the prior work.** The source's Proposition 3.1 discusses \(c=\operatorname{Bohr}\). Its adjacent two-input construction has \(T^*=0\) without (1.9). Source §3.3.1 uses pairs, and the separate §4.3 example fails the summability assumption (1.6). The source's Definition 1.1 already explains that the full index detects packets of potentially growing cardinality. The additional calculation here is the explicit scalar pair \((A,B)\), with (1.9)–(1.10) and a uniform all-complex-parameter estimate, that separates this packet index from the resolvent threshold. #23693 concerns a different stated question (Remark 1.12) and keeps \(c(\Lambda)\le T^*\) in its counterexample through exponential weakening of the observation. No such weakening is needed here.
