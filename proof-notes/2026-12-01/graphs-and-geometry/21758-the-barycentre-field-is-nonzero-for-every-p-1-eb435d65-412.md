# 21758 — The barycentre field is nonzero for every p≥1

[Research question card](../../../problems/graphs-and-geometry/21758-the-barycentre-field-is-nonzero-for-every-p-1-eb435d65-412.md)

## Original problem

Let d>=2, let mu be a compactly supported Borel probability measure on R^d such that mu(A)=0 for every A subset R^d with H^1(A)<infinity, fix l>0 and p>=1, and minimize J_p(Sigma)=integral_{R^d} dist(x,Sigma)^p dmu(x) over compact connected Sigma subset R^d with H^1(Sigma)<=l. If Sigma is a minimizer, pi_Sigma:R^d->Sigma is a measurable closest-point projection, nu=(pi_Sigma)_#mu, and (rho_sigma,sigma in Sigma) is the disintegration of mu by pi_Sigma, define B_{pi_Sigma}(sigma)=p integral_{pi_Sigma^{-1}{sigma}} |x-pi_Sigma(x)|^{p-2}(x-pi_Sigma(x)) drho_sigma(x). Is B_{pi_Sigma} nontrivial, i.e. does nu({sigma in Sigma:B_{pi_Sigma}(sigma)!=0})>0, for every p>=2 (and, if possible, for every p>=1), extending the result currently proved only for p=2 or p>(3+sqrt(5))/2?

[Remark 1.9](https://arxiv.org/abs/2503.23256v3)

## Result

- The original v3 §1.1.3 Theorem 1.6 and §4.4 cover $p=2$ or $p>(3+\sqrt5)/2$ under (1.3). Its deformation uses homothety plus a detached cross, followed by a mass-scale estimate. Proposition 2.11 provides the first-variation comparison for continuous perturbations; (8) here supplies its exact uniform version for the varying waves.
- The strongest exact matched follow-up located is [O'Brien arXiv:2606.30826v1](https://arxiv.org/html/2606.30826v1), Theorems 1.5–1.6 and §4.1 Corollary 4.8 with §4.2 Theorem 4.9. It establishes the same nontriviality when $p=1$ or $p\ge2$ under the stronger condition $\mu(B_\varepsilon(x))=o(\varepsilon)$ at every $x$. This does not follow from (1.3): the probability with density $1/(2\pi|x|)$ on the planar unit disk is absolutely continuous, annihilates all sets of finite $\mathcal H^1$, and has $\mu(B_\varepsilon(0))=\varepsilon$ for $0<\varepsilon\le1$. In that follow-up the $C^{1,1}$ cost regularity also excludes $1<p<2$. Its Theorem 1.4 applies to a soft-penalized problem, not to every hard-length minimizer. In particular, the simultaneous gap-free exponent interval and original measure clause is an actual added conclusion.
- Hastie–Stuetzle, *Principal Curves*, JASA 84 (1989), doi:10.1080/01621459.1989.10478797, proves stationarity of smooth principal curves. Duchamp–Stuetzle, *Extremal properties of principal curves in the plane*, [Ann. Statist. 24 (1996), doi:10.1214/aos/1032298280](https://projecteuclid.org/journals/annals-of-statistics/volume-24/issue-4/Extremal-properties-of-principal-curves-in-the-plane/10.1214/aos/1032298280.pdf), Theorems 1–2, treats saddle points of smooth planar self-consistent curves with squared-distance and density assumptions, without the present $\mathcal H^1$-budget for arbitrary connected sets. Neither pays the general finite-length, singular-input, all-power return here. The arXiv and journal trails, source-title/number, same-math variants, newer math preprint registries and GitHub/Lean were checked; no same-contract completion identified in inspected material. Bilingual V4 receipt V4_BARYCENTRE_OSCILLATION_21758.json.
- Reusable step (2)–(3): a conditional distribution of nearest-point displacements with any integrable zero vector moment under a strictly positive scalar weight off zero gives a two-sided quadratic estimate against every chord of the same set, with a fibre-specific finite coefficient. A positive-mass bounded-coefficient subset is available measurably. This step requires no regularity of the network or of the input density. The connected-wave return additionally uses finite one-dimensional Hausdorff length for the tangent-area comparison and the connected local wavelength.

## Proof and verification

**Original problem.** L. D. O'Brien, F. Kobayashi and Y.-H. Kim, *Structure of average distance minimizers in general dimensions*, [arXiv:2503.23256v3](https://arxiv.org/html/2503.23256v3), §1.1.3 Remark 1.9, referring to Theorem 1.6, assumptions (1.3), contract (ADP), and Definition 2.9. The authors conjecture the theorem at least for all \(p\ge2\), and propose the stronger \(p\ge1\) range. Let \(d\ge2\), \(l>0\), and let \(\mu\) be a compactly supported Borel probability on \(\mathbb R^d\) vanishing on sets of finite \(\mathcal H^1\). For any minimizer \(\Sigma\) among nonempty compact connected sets of \(\mathcal H^1\)-measure at most \(l\), and any measurable closest projection \(\pi\), the weighted conditional barycentre in their Definition 2.9 is nonzero on a set of positive \(\pi_\#\mu\) mass for every \(p\ge1\). No density assumption at any point of \(\mathbb R^d\) is used.

**Scope.** 对原合同的所有维数、全部合法输入测度和长度预算、所有最优网络及可测最近投影，证得 \(p\ge1\)；含 \(p=1\) 和 \(1<p<2\)。

## 1. A zero barycentre controls chords on both sides

Fix \(p\ge1\). Write \(s=\pi(x)\), \(v=x-s\), and \(\nu=\pi_\#\mu\). Use a disintegration \(d\lambda_s(x)d\nu(s)\) of \(\mu\) over \(\pi\). Since \(\mu(\Sigma)=0\), \(v\ne0\) \(\mu\)-a.e., including on \(\lambda_s\)-almost every point for \(\nu\)-a.e. \(s\). Suppose for contradiction that
\[
\int p|x-s|^{p-2}(x-s)\,d\lambda_s(x)=0
\quad\text{for }\nu\text{-a.e. }s.
\tag{1}
\]
The vector integrand is bounded on the bounded input and set. Assign it zero at \(x=s\) when needed to write a measurable definition.

For almost every such \(s\), let \(A_s=\operatorname{supp}((x\mapsto x-s)_\#\lambda_s)\) and \(W_s=\operatorname{span} A_s\). Each \(v\in A_s\) comes from a point having \(s\) as a closest point. Indeed the conditional measure is carried by the projection fibre, while the set of points having \(s\) as a closest point is closed. Consequently, for \(h=t-s\), \(t\in\Sigma\),
\[
             v\cdot h\le |h|^2/2\qquad(v\in A_s).
\tag{2}
\]
The convex hull of \(A_s\) contains a \(W_s\)-ball about zero of some radius \(\eta_s>0\), with the zero-dimensional case understood trivially. Otherwise finite-dimensional separation inside \(W_s\) gives a nonzero functional \(u\in W_s\) satisfying \(u\cdot v\ge0\) on \(A_s\). By (1), the nonnegative scalar \(p|v|^{p-2}u\cdot v\) has expectation zero and the weight is strictly positive at \(v\ne0\). Thus \(u\cdot v=0\) almost everywhere, and then everywhere on the support by continuity. This contradicts \(u\in W_s\setminus\{0\}\). In particular the argument does not have to integrate the scalar weight alone at \(p<2\).

Apply (2), extended to the convex hull, in the direction of the \(W_s\) projection of \(h\). It gives
\[
  |P_{W_s}h|\le |h|^2/(2\eta_s).
\]
The boundedness of \(A_s\) gives some finite \(M_s\) with
\[
 |(x-s)\cdot(t-s)|\le M_s |t-s|^2
 \quad(t\in\Sigma)
\tag{3}
\]
for \(\lambda_s\)-almost every \(x\). This is a uniform-in-chord and two-sided statement on each such fibre.

Choose constants \(M<\infty\) and \(r>0\), independent of the ensuing deformation, such that a measurable set \(E\) of positive \(\mu\)-mass \(m\) satisfies (3) with \(M_s\) replaced by \(M\), and \(|x-\pi(x)|\ge r\). To see measurability, require the inequality on a countable dense sequence \(t\) in \(\Sigma\); continuity in \(t\) restores it everywhere. Let \(M\) tend to infinity and \(r\) to zero through countable sequences. The resulting sets exhaust a conull set by the preceding conditional argument.

## 2. One wavelength on the original connected set

The minimizer \(\Sigma\) has positive diameter: if it were \(\{s\}\), choose \(x_0\in\operatorname{supp}\mu\setminus\{s\}\). Adjoining a positive segment towards \(x_0\) of length at most \(\min(l,|x_0-s|)\) gives strict improvement on a neighborhood of \(x_0\) of positive mass and never increases any distance.

A compact connected Euclidean set of finite \(\mathcal H^1\) is countably 1-rectifiable and arcwise connected. We use the standard finite-length continuum theorem; see Ambrosio–Tilli, *Topics on Analysis in Metric Spaces*, Theorem 4.4.7, also cited in the source Lemma 2.7. For any \(0<\delta<\operatorname{diam}(\Sigma)/2\), every \(s\in\Sigma\) belongs to a compact connected \(C\subseteq \Sigma\cap\overline B_\delta(s)\) containing a point at distance \(\delta\). Take a path to a point at distance \(>\delta\) and stop at its first hit. For some coordinate \(j\) the image of \(C\) under that coordinate is therefore an interval of length at least \(\delta/\sqrt d\).

For each \(j\) let \(G_j(\delta)\) consist of points \(s\) for which there are such a compact connected \(C\) containing \(s\) inside \(\Sigma\cap\overline B_\delta(s)\) and a \(t\in C\) with \(|t_j-s_j|\ge\delta/\sqrt d\). The \(G_j(\delta)\) are compact, by projecting the closed conditions on the compact space \(\Sigma\times{\cal C}(\Sigma)\times\Sigma\) (Hausdorff topology on the hyperspace of nonempty subcontinua). They cover \(\Sigma\). Also each \(x\in E\) satisfies \(|(x-s)_i|\ge b=r/\sqrt d\) for some coordinate \(i\). Thus for each \(\delta\) there are \(i,j\) for which the set
\[
  E_{ij}=\{x\in E:s=\pi(x)\in G_j(\delta),\ |(x-s)_i|\ge b\}
\]
has mass at least \(m/d^2\).

## 3. Deformation and the exact length budget

Choose a small fixed \(c>0\) with \((2M+1)c^2<b/4\). For arbitrarily small positive amplitude \(a\), put \(\delta=c\sqrt a\) and \(k=2\pi\sqrt d/\delta\). Choose \(i,j\) as above. For phase \(\theta\) define
\[
 f_\theta(t)=\cos(kt_j+\theta),\quad
 F_\theta(t)=t+a f_\theta(t)e_i,\quad
 \alpha=(1+(ak)^2/2)^{-1},\quad
 H_\theta(t)=\alpha F_\theta(t).
\tag{4}
\]
All these functions are globally Lipschitz for a given \(a\). The candidate \(H_\theta(\Sigma)\) is compact connected.

Let \(T\) be a measurable unit tangent on the rectifiable set. The tangential area formula for a Lipschitz map on a countably rectifiable set bounds image length by the integral of the one-dimensional tangential Jacobian; this is an upper bound irrespective of multiplicity. Using \(|T+w|\le1+T\cdot w+|w|^2/2\) and differentiating (4), obtain
\[
 \mathcal H^1(F_\theta(\Sigma))
 \le \big(1+(ak)^2/2\big)\mathcal H^1(\Sigma)+L(\theta),
 \qquad
 L(\theta)=-ak\int_\Sigma\sin(kt_j+\theta)T_jT_i\,d\mathcal H^1(t).
\tag{5}
\]
The integrand is independent of tangent orientation. The subset of the phase circle where \(L\le0\) contains a whole interval \(I\) of length \(\pi\), since \(L\) is a sinusoid (possibly identically zero). For each \(\theta\in I\) the homothety by \(\alpha\) pays exactly the length bound, so \(\mathcal H^1(H_\theta(\Sigma))\le\mathcal H^1(\Sigma)\le l\). Since \((ak)^2=4\pi^2da/c^2\), the displacements \(H_\theta(t)-t\) on \(\Sigma\) are uniformly \(O(a)\) over \(i,j,\theta\) and \(a\), with fixed constants depending only on the original data and \(c\).

For any \(s\), the phase indicator of \(|f_\theta(s)|\le1/2\) is \(\pi\)-periodic and occupies length \(\pi/3\) in every interval of length \(\pi\). Fubini on \(E_{ij}\times I\) therefore gives a phase \(\theta\in I\) for which a measurable subset \(E'_{ij}\subseteq E_{ij}\) of mass at least \(m/(3d^2)\) satisfies \(|f_\theta(\pi(x))|\le1/2\).

## 4. Strict decrease despite first-order cancellation

Fix this phase and write \(H=H_\theta\). For each \(x\in E'_{ij}\), the \(j\)-coordinate image from §2 covers one full wavelength of \(f_\theta\). It supplies a point \(t\in\Sigma\cap\overline B_\delta(s)\) with \(f_\theta(t)=\operatorname{sgn}(v_i)\). No measurable selection of these witnesses is necessary, because the resulting inequality concerns the distance to the common compact set \(H(\Sigma)\). Let \(h=t-s\), \(q=H(t)-H(s)=\alpha[h+a(f_\theta(t)-f_\theta(s))e_i]\). By (3) and the choice of phase,
\[
 v\cdot h\ge -M\delta^2,\qquad
 (f_\theta(t)-f_\theta(s))v_i\ge b/2.
\]
The displacement bound gives \(x-H(s)=v+O(a)\). Since \(\alpha=1+O(a)\), the squared distance gain is uniformly bounded below by
\[
\begin{split}
 |x-H(s)|^2-|x-H(t)|^2
 &=2(x-H(s))\cdot q-|q|^2\\
 &\ge \alpha a b-(2M+1)\delta^2-O(a\delta+a^2)\\
 &\ge ab/2
\end{split}
\tag{6}
\]
for all sufficiently small \(a\). For the second inequality, \(2v\cdot q\ge\alpha a b-2M\delta^2\) and \(|q|^2\le(\delta+2a)^2\). All constants are independent of the chosen phase and coordinate pair. Both distances in (6) stay in a fixed compact subinterval of \((0,\infty)\): the original distance \(|v|\ge r\), while \(|H(s)-s|=O(a)\) and \(|H(t)-s|\le\delta+O(a)\). The derivative of \(u\mapsto u^{p/2}\) has a positive lower bound on the corresponding squared-distance interval. Thus, for some fixed \(b'>0\),
\[
  \operatorname{dist}(x,H(\Sigma))^p
  \le |x-H(\pi(x))|^p-b'a\qquad(x\in E'_{ij}).
\tag{7}
\]
On the rest of the space the same inequality without \(b'a\) follows by using \(H(\pi(x))\) itself.

For any such \(H\), let \(D(s)=H(s)-s\). The comparison map \(H\circ\pi\) incurs only \(o(a)\) integrated change:
\[
 \int |x-H(\pi(x))|^p\,d\mu
   =J_p(\Sigma)-\int p|v|^{p-2}v\cdot D(\pi(x))\,d\mu+o(a)
   =J_p(\Sigma)+o(a).
\tag{8}
\]
For the first equality, \(\sup_\Sigma |D|=O(a)\). At each \(v\ne0\), differentiability of \(|v|^p\) makes the Taylor remainder \(o(a)\) uniformly over this displacement ball. Since \(|v|^p\) is Lipschitz on the relevant bounded region for every \(p\ge1\), the remainder divided by \(a\) is uniformly dominated, and \(\mu(\Sigma)=0\) also handles \(p=1\). The second equality is (1) by disintegration. Integrating (7) using (8) yields
\[
    J_p(H(\Sigma))\le J_p(\Sigma)+o(a)-b'a\,m/(3d^2)<J_p(\Sigma)
\]
for small \(a\) and with the exact budget from (5). This contradiction proves the original conclusion for the arbitrary chosen minimizer, projection, and \(p\ge1\).

## Exact prior and reusable relationship

- The original v3 §1.1.3 Theorem 1.6 and §4.4 cover \(p=2\) or \(p>(3+\sqrt5)/2\) under (1.3). Its deformation uses homothety plus a detached cross, followed by a mass-scale estimate. Proposition 2.11 provides the first-variation comparison for continuous perturbations; (8) here supplies its exact uniform version for the varying waves.
- The strongest exact matched follow-up located is [O'Brien arXiv:2606.30826v1](https://arxiv.org/html/2606.30826v1), Theorems 1.5–1.6 and §4.1 Corollary 4.8 with §4.2 Theorem 4.9. It establishes the same nontriviality when \(p=1\) or \(p\ge2\) under the stronger condition \(\mu(B_\varepsilon(x))=o(\varepsilon)\) at every \(x\). This does not follow from (1.3): the probability with density \(1/(2\pi|x|)\) on the planar unit disk is absolutely continuous, annihilates all sets of finite \(\mathcal H^1\), and has \(\mu(B_\varepsilon(0))=\varepsilon\) for \(0<\varepsilon\le1\). In that follow-up the \(C^{1,1}\) cost regularity also excludes \(1<p<2\). Its Theorem 1.4 applies to a soft-penalized problem, not to every hard-length minimizer. In particular, the simultaneous gap-free exponent interval and original measure clause is an actual added conclusion.
- Hastie–Stuetzle, *Principal Curves*, JASA 84 (1989), doi:10.1080/01621459.1989.10478797, proves stationarity of smooth principal curves. Duchamp–Stuetzle, *Extremal properties of principal curves in the plane*, [Ann. Statist. 24 (1996), doi:10.1214/aos/1032298280](https://projecteuclid.org/journals/annals-of-statistics/volume-24/issue-4/Extremal-properties-of-principal-curves-in-the-plane/10.1214/aos/1032298280.pdf), Theorems 1–2, treats saddle points of smooth planar self-consistent curves with squared-distance and density assumptions, without the present \(\mathcal H^1\)-budget for arbitrary connected sets. Neither pays the general finite-length, singular-input, all-power return here. The arXiv and journal trails, source-title/number, same-math variants, newer math preprint registries and GitHub/Lean were checked; no same-contract completion identified in inspected material. Bilingual V4 receipt V4_BARYCENTRE_OSCILLATION_21758.json.
- Reusable step (2)–(3): a conditional distribution of nearest-point displacements with any integrable zero vector moment under a strictly positive scalar weight off zero gives a two-sided quadratic estimate against every chord of the same set, with a fibre-specific finite coefficient. A positive-mass bounded-coefficient subset is available measurably. This step requires no regularity of the network or of the input density. The connected-wave return additionally uses finite one-dimensional Hausdorff length for the tangent-area comparison and the connected local wavelength.
