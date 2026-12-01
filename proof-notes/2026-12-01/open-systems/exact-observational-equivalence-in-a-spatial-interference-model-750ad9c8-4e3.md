# Exact observational equivalence in a spatial interference model

[Research question card](../../../problems/open-systems/exact-observational-equivalence-in-a-spatial-interference-model-750ad9c8-4e3.md)

## Original problem

Identifiability extends beyond an increasingly fine circular graph to spatial dependence structures where a sufficient number of pairs of locations are situated at distinct distances.

Exact equations (8),(9); Theorem 1 normalization beta_U=1, rho phi_U nonzero; graph semantics, growing graph, degree-weighted CAR and conditional variance as in Sections 5.1–5.3.

[Section 5.3 paragraph immediately after Theorem 1, equations (8),(9), with Appendix D](https://arxiv.org/html/2303.08218v4#S5.SS3)

## Result

Counterexample to identification from abundance of pairs at distinct distances in that model. The explicit pair has identical complete observed laws but different direct effects on every connected regular graph of the same degree. Three-regular growing prisms provide non-ring examples, with linearly many pairs at each of a growing set of different graph and physical distances. The equality also holds on exact rings for every $n$, contrary to the stated identification conclusion of Theorem 1. Both local and neighborhood confounding are nonzero, $\rho$ has the same positive sign in both parameter sets, and the precision and error variances are strictly positive. The mechanism persists on an open set of parameters.

## Proof and verification

**Original question.** Papadogeorgou and Samanta, *Spatial causal inference in the presence of unmeasured confounding and interference*, [arXiv:2303.08218v4 §5.3, Remark (e) after Theorem 1](https://arxiv.org/html/2303.08218v4#S5.SS3), conjecture identification on other spatial dependence structures with sufficiently many location pairs at different distances. This note uses their Assumption 5, Eqs. (8)–(9), the outcome-law interpretation in Appendix D, the normalization \(\beta_U=1\), and \(\rho\phi_U\ne0\).

**Scope.** Counterexample to identification from abundance of pairs at distinct distances in that model. The explicit pair has identical complete observed laws but different direct effects on every connected regular graph of the same degree. Three-regular growing prisms provide non-ring examples, with linearly many pairs at each of a growing set of different graph and physical distances. The equality also holds on exact rings for every \(n\), contrary to the stated identification conclusion of Theorem 1. Both local and neighborhood confounding are nonzero, \(\rho\) has the same positive sign in both parameter sets, and the precision and error variances are strictly positive. The mechanism persists on an open set of parameters.

## 1. Observed law in adjacency modes

Take any simple undirected graph with positive degrees. Use the same adjacency \(A\) for defining the two spatial precision blocks and the neighborhood averages, as permitted in §5.2 and used in Theorem 1. Let \(D\) be the diagonal degree matrix, \(B=D^{-1}A\), and \(S=D^{-1/2}AD^{-1/2}\). The matrix \(S\) is real symmetric and its spectrum lies in \([-1,1]\), since it is similar to the stochastic matrix \(B\). Set measured covariates and both intercepts to zero, as allowed by the source model. Write
\[
\phi=\phi_U,\qquad b=\beta_{\bar U},\qquad q=\tau_U^{-2},\qquad
(\widetilde U,\widetilde Z,\widetilde Y)=(D^{1/2}U,D^{1/2}Z,D^{1/2}Y).
\]
Assumption 5 gives \(G=\tau_U^2(D-\phi A)\), \(H=\tau_Z^2(D-\phi_Z A)\), and \(Q=-\rho\tau_U\tau_ZD\), since \(A_{ii}=0\). Thus the joint precision of \((\widetilde U,\widetilde Z)\) is
\[
\begin{pmatrix}
\tau_U^2(I-\phi S)&-\rho\tau_U\tau_Z I\\
-\rho\tau_U\tau_Z I&\tau_Z^2(I-\phi_Z S)
\end{pmatrix}.
\tag{1}
\]
By Eq. (9) and Appendix D we may take independent centered Gaussian outcome errors of variance \(\sigma_Y^2\) at the realized exposure, independent of \((U,Z)\). This is the conditional observation law obtained by independent \(N(0,\sigma_Y^2)\) errors for the indexed potential outcomes. The transformed outcome therefore satisfies
\[
\widetilde Y=(\beta_Z I+\beta_{\bar Z} S)\widetilde Z+(I+bS)\widetilde U+\widetilde\epsilon,
\qquad \operatorname{Cov}(\widetilde\epsilon)=\sigma_Y^2D .
\]
The Schur complement of the upper block of (1) gives the precision of \(\widetilde Z\), and conditioning on \(\widetilde Z\) gives the mean operator \(M\) and covariance \(V\) of \(\widetilde Y\):
\[
\begin{aligned}
P_Z&=\tau_Z^2\bigl(I-\phi_Z S-\rho^2(I-\phi S)^{-1}\bigr),\\
M&=\beta_Z I+\beta_{\bar Z} S+\rho\tau_Z\sqrt q\,(I+bS)(I-\phi S)^{-1},\\
V&=q(I+bS)^2(I-\phi S)^{-1}+\sigma_Y^2D .
\end{aligned}
\tag{2}
\]
Consequently equality of these three matrices implies equality of the complete observed laws of \((Y,Z)\). The transforms by \(D^{1/2}\) are fixed by the graph and invertible.

## 2. An interior parameter pair on all fixed-degree regular graphs

Suppose \(D=dI\). Both sets of parameters have
\[
\phi_U=1/2,\quad \phi_Z=1/4,\quad \rho=1/4,\quad
\tau_Z=1,\quad\beta_U=1,\quad \beta_{\bar Z}=1/5 .
\]
Use the following different remaining parameters.

| Parameter | Model A | Model B |
|---|---:|---:|
| \(\tau_U\) | \(1\) | \(2\) |
| \(\beta_{\bar U}\) | \(-1/8\) | \(1/4\) |
| \(\sigma_Y^2\) | \(1\) | \(1+3/(4d)\) |
| \(\beta_Z\) | \(0\) | \(1/8\) |

Both versions of (1) are strictly positive. In the mode \(s\in[-1,1]\), the two precision diagonals are positive, and the determinant divided by \(\tau_U^2\tau_Z^2\) is
\[
(1-s/2)(1-s/4)-1/16\ \geq\ 3/8-1/16=5/16 .
\]
Both parameters satisfy \(\phi_Z<\phi_U\), and §5.4 explicitly allows either sign of \(\beta_{\bar U}\).

The precision \(P_Z\) in (2) is independent of \(q,b,\sigma_Y^2,\beta_Z\), so it is the same in both models. For the covariance and mean, respectively, use the identities for every real \(s\):
\[
(1-s/8)^2-\tfrac14(1+s/4)^2=\tfrac34(1-s/2),\qquad
\tfrac14(1-s/8)-\tfrac18(1+s/4)=\tfrac18(1-s/2).
\tag{3}
\]
After division by \(1-s/2>0\), the covariance difference from the latent term is \(3/4\) in every mode, exactly compensated by the \(d\sigma_Y^2\) change. The conditional mean difference from the latent term is \(1/8\) in every mode, exactly compensated by the \(\beta_Z\) change. Equation (2) therefore gives the same observational distribution. The parameters in the two models already share the latent normalization \(\beta_U=1\). By Eq. (9), a unit change in the local exposure at fixed neighborhood exposure has expected causal effect \(\beta_Z\). Its values are \(0\) and \(1/8\), despite equality of every observed joint distribution at every size.

## 3. Distance abundance and robustness

For \(n\ge13\), take \(C_n\square K_2\) as the graph, with degree \(d=3\). In a given layer, for every \(1\le j<n/2\), there are \(n\) distinct unordered pairs of cycle separation \(j\), and their graph distance in the prism is exactly \(j\). There is a planar Euclidean distance-threshold realization. Form concentric regular \(n\)-gons of radii \(R=1/(2t)\) and \(R+1\), with corresponding vertices on the same radial lines and \(t=\sin(\pi/n)<1/4\). Threshold at \(1+2t\), the outer side length. The inner side and radial edges have length 1. The shortest nonadjacent intra-layer distance is the inner second chord, \(2\sqrt{1-t^2}>1+2t\). The shortest nonradial cross-layer squared distance is \(1+4R(R+1)t^2=2+2t>(1+2t)^2\), since \(1-2t-4t^2>0\). This yields exactly the prism. The \(n\) pairs in the inner layer at separation \(j\) have physical distance \(\sin(\pi j/n)/t\), strictly increasing for \(j<n/2\). Rescaling both coordinates and threshold leaves the graph and the equality unchanged. For example, rescaling by \(1/R\) makes the chord lengths decrease at each fixed positive graph distance while maintaining an increasing number of distinct distances.

The ambiguity also holds on an open set with \(\rho>0\) and \(1+2b/\phi>0\). In fact for any regular \(d\), let \(g=1+2b/\phi>0\), and define
\[
q'=qg^2,\quad
b'=-b/g,\quad
\sigma_Y^{\prime2}=\sigma_Y^2+q(1-g^2)/d,\quad
\beta_Z'=\beta_Z+\rho\tau_Z\sqrt q\,(1-g)
\tag{4}
\]
with \(\rho,\tau_Z,\phi,\phi_Z,\beta_{\bar Z}\) fixed. For every mode,
\[
\begin{aligned}
(1+bs)^2-(g-bs)^2&=(1-g^2)(1-\phi s),\\
(1+bs)-(g-bs)&=(1-g)(1-\phi s).
\end{aligned}
\]
These are exactly the two differences in (2), up to the multipliers \(q\) and \(\rho\tau_Z\sqrt q\). Near the parameters in the first column, both original and transformed variances stay positive, the shared positivity condition on (1) stays strict, and \(\beta_Z'\ne\beta_Z\). Thus even when the conjecture is interpreted as generic identification within a fixed regular non-ring family, abundant distinct distances do not suffice.

## 4. Implication for the ring proof

The specialization to \(d=2\) and \(A\) the adjacency of \(C_n\) gives the same equality for every ring size, hence also in the limiting experiment of Theorem 1. In its Appendix D conditional-variance argument, the two models give the same distance-one and distance-two covariance, so the prior-compatible uniqueness claim cannot identify \(b\) and the unknown latent scale simultaneously. In the conditional-mean argument, the four proposed regressors are always linearly dependent on a regular graph: \(S(I-\phi S)^{-1}=[(I-\phi S)^{-1}-I]/\phi\), regardless of exposure variation. Equation (3) provides the direct equality proof independently of the limiting entry formulas.

**Source and overlap.** [v4 §5.2–5.4](https://arxiv.org/html/2303.08218v4#S5.SS3) and [Appendix D](https://arxiv.org/html/2303.08218v4#A4) are the exact model and proof under examination. [Schnell–Papadogeorgou (2020)](https://arxiv.org/abs/1907.12150) addresses a model whose local confounder term lacks the linked unknown neighborhood coefficient used in (3)–(4). [Tang–Li–Li, arXiv:2602.23291v1 §3.1](https://arxiv.org/html/2602.23291v1#S3.SS1) references this interference model but works with a different continuum covariance model. Source, author, identifier, and public repository searches found no same-model observational equivalence or correction. This is one proof package for the explicit beyond-ring conjecture, with an implication for the stated ring theorem.
