# 21758 — The barycentre field is nonzero for every p≥1

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/21758-the-barycentre-field-is-nonzero-for-every-p-1-eb435d65-412.md)

**Independently checked answer**

## Original problem

Let d>=2, let mu be a compactly supported Borel probability measure on R^d such that mu(A)=0 for every A subset R^d with H^1(A)<infinity, fix l>0 and p>=1, and minimize J_p(Sigma)=integral_{R^d} dist(x,Sigma)^p dmu(x) over compact connected Sigma subset R^d with H^1(Sigma)<=l. If Sigma is a minimizer, pi_Sigma:R^d->Sigma is a measurable closest-point projection, nu=(pi_Sigma)_#mu, and (rho_sigma,sigma in Sigma) is the disintegration of mu by pi_Sigma, define B_{pi_Sigma}(sigma)=p integral_{pi_Sigma^{-1}{sigma}} |x-pi_Sigma(x)|^{p-2}(x-pi_Sigma(x)) drho_sigma(x). Is B_{pi_Sigma} nontrivial, i.e. does nu({sigma in Sigma:B_{pi_Sigma}(sigma)!=0})>0, for every p>=2 (and, if possible, for every p>=1), extending the result currently proved only for p=2 or p>(3+sqrt(5))/2?

[Remark 1.9](https://arxiv.org/abs/2503.23256v3)

## Result

- The original v3 §1.1.3 Theorem 1.6 and §4.4 cover $p=2$ or $p>(3+\sqrt5)/2$ under (1.3). Its deformation uses homothety plus a detached cross, followed by a mass-scale estimate. Proposition 2.11 provides the first-variation comparison for continuous perturbations; (8) here supplies its exact uniform version for the varying waves.
- The strongest exact matched follow-up located is [O'Brien arXiv:2606.30826v1](https://arxiv.org/html/2606.30826v1), Theorems 1.5–1.6 and §4.1 Corollary 4.8 with §4.2 Theorem 4.9. It establishes the same nontriviality when $p=1$ or $p\ge2$ under the stronger condition $\mu(B_\varepsilon(x))=o(\varepsilon)$ at every $x$. This does not follow from (1.3): the probability with density $1/(2\pi|x|)$ on the planar unit disk is absolutely continuous, annihilates all sets of finite $\mathcal H^1$, and has $\mu(B_\varepsilon(0))=\varepsilon$ for $0<\varepsilon\le1$. In that follow-up the $C^{1,1}$ cost regularity also excludes $1<p<2$. Its Theorem 1.4 applies to a soft-penalized problem, not to every hard-length minimizer. In particular, the simultaneous gap-free exponent interval and original measure clause is an actual added conclusion.
- Hastie–Stuetzle, *Principal Curves*, JASA 84 (1989), doi:10.1080/01621459.1989.10478797, proves stationarity of smooth principal curves. Duchamp–Stuetzle, *Extremal properties of principal curves in the plane*, [Ann. Statist. 24 (1996), doi:10.1214/aos/1032298280](https://projecteuclid.org/journals/annals-of-statistics/volume-24/issue-4/Extremal-properties-of-principal-curves-in-the-plane/10.1214/aos/1032298280.pdf), Theorems 1–2, treats saddle points of smooth planar self-consistent curves with squared-distance and density assumptions, without the present $\mathcal H^1$-budget for arbitrary connected sets. Neither pays the general finite-length, singular-input, all-power return here. The arXiv and journal trails, source-title/number, same-math variants, newer math preprint registries and GitHub/Lean were checked; no same-contract completion identified in inspected material. Bilingual V4 receipt V4_BARYCENTRE_OSCILLATION_21758.json.
- Reusable step (2)–(3): a conditional distribution of nearest-point displacements with any integrable zero vector moment under a strictly positive scalar weight off zero gives a two-sided quadratic estimate against every chord of the same set, with a fibre-specific finite coefficient. A positive-mass bounded-coefficient subset is available measurably. This step requires no regularity of the network or of the input density. The connected-wave return additionally uses finite one-dimensional Hausdorff length for the tangent-area comparison and the connected local wavelength.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
