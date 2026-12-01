# The index-plot fraction under diverging contamination, and efficiency of the LTS refit

[Research question card](../../../problems/open-systems/the-index-plot-fraction-under-diverging-contamination-and-efficiency-of-the-lts-refit-437ce8c4-0cf.md)

## Original problem

For every asymptotic sequence y_i=mu_circ+sigma_circ epsilon_i (i=1,...,n), with mu_circ in R, sigma_circ>0, a deterministic set zeta_n of h good-observation indices, h->infinity, h/n->lambda for 1/2<lambda<=1, i.i.d. normal errors epsilon_i for i in zeta_n, and otherwise unspecified outlier errors satisfying 1/(min_{j in zeta_n^c} epsilon_j^2)->p 0, let lambda_hat_IP be the estimate of lambda produced by the standard index-plot method and set h_hat/n=lambda_hat_IP. Is lambda_hat_IP inconsistent for lambda, and does the LTS location estimator obtained by minimizing the within-subset residual sum of squares over all h_hat-subsets fail to have the oracle property of the infeasible average over zeta_n—equivalently, fail to attain its fully efficient asymptotically standard-normal inference under this LTS model?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.1, Benchmark: Least Trimmed Squares; quote: "A detailed analysis is likely to show that this method is not consistent and therefore will not result in a fully efficient LTS estimator."](https://arxiv.org/abs/2502.09145)

## Result

The index-plot fraction under diverging contamination, and efficiency of the LTS refit.

The $h=h_n$ observations at the given deterministic good indices have independent $N(\mu,\sigma^2)$ errors about $\mu$, $h/n\to\lambda\in(1/2,1]$, and the minimum absolute size (in units of $\sigma$ around $\mu$) of the other observations tends to infinity in probability. No independence or mutual spread assumption is imposed on those other observations. The preliminary location is the exact LTS with $k_n/n\to 1/2$ and its usual raw RMS $\hat s$, or the same with an asymptotically identical denominator. Write $b>0$ for the fixed coefficient in the rule $|Y_i-\widehat\mu_{\rm pilot}|\le b\hat s$; equivalently $b=2.5$ times the chosen normal scale correction, when the scaled residuals are compared to $2.5$. No numerical convention for that correction is needed for the conclusions. Denote the resulting count by $\widehat h$.

## Proof and verification

Klooster and Nielsen, [arXiv:2502.09145v1 §4.1](https://arxiv.org/html/2502.09145#S4.SS1). This proves the claim about the standard index-plot plug-in under the original Gaussian-good/diverging-contaminant LTS model. It applies to any fixed finite positive calibration of the initial raw scale, including the classical scaled-residual index plot of Rousseeuw–Leroy and Berenguer-Rico–Johansen–Nielsen §6.1.

**Scope.** The \(h=h_n\) observations at the given deterministic good indices have independent \(N(\mu,\sigma^2)\) errors about \(\mu\), \(h/n\to\lambda\in(1/2,1]\), and the minimum absolute size (in units of \(\sigma\) around \(\mu\)) of the other observations tends to infinity in probability. No independence or mutual spread assumption is imposed on those other observations. The preliminary location is the exact LTS with \(k_n/n\to 1/2\) and its usual raw RMS \(\hat s\), or the same with an asymptotically identical denominator. Write \(b>0\) for the fixed coefficient in the rule \(|Y_i-\widehat\mu_{\rm pilot}|\le b\hat s\); equivalently \(b=2.5\) times the chosen normal scale correction, when the scaled residuals are compared to \(2.5\). No numerical convention for that correction is needed for the conclusions. Denote the resulting count by \(\widehat h\).

Use \(Z\sim N(0,1)\), \(r_0=1/(2\lambda)\), \(a_0>0\) with \(\mathbb P(|Z|\le a_0)=r_0\), and
\[
s_0^2=\frac{\mathbb E[Z^2 1_{\{|Z|\le a_0\}}]}{r_0},
\qquad A=b s_0,\quad r_1=\mathbb P(|Z|\le A),\quad I=\mathbb E[Z^2 1_{\{|Z|\le A\}}].
\]
Then \(\widehat h/n\to_p\lambda r_1<\lambda\). If the location LTS refit at count \(\widehat h\) is tight around \(\mu\) in original units, it has
\[
\frac{\sqrt h}{\sigma}(\widehat\mu_{\rm refit}-\mu)\Rightarrow N(0,I^{-1})
\quad\hbox{and}\quad
\frac{\sqrt h}{\sigma}(\widehat\mu_{\rm refit}-\overline Y_{\rm good})\Rightarrow N(0,I^{-1}-1),
\]
with \(0<I<1\). If the refit is not tight in original units, it cannot attain the oracle inference. In particular every admissible sequence fails oracle inference or oracle asymptotic equivalence. Tightness automatically holds when the limiting selected proportion \(\lambda r_1\) exceeds \(1-\lambda\), but that inequality is not assumed.

## 1. Preliminary trimming and the index-plot limit

Work in units \(\mu=0,\sigma=1\) by equivariance. A global LTS minimizer using \(k\) observations is the mean of a \(k\)-subset minimizing its centered sum of squares. Conversely its chosen observations are among the \(k\) nearest to its own mean: a strictly closer unchosen observation would lower the cost at that same center, and refitting could only lower it further. These facts follow from minimization of the squared loss over the center for each subset.

The preliminary \(k_n\)-subset necessarily contains at least \(k_n-(n-h)\ge c n\) good observations for large \(n\) and a fixed \(c>0\). Choose \(M\) so that the number of good observations beyond \([-M,M]\) is at most \(c n/2\) with probability tending to one. The candidate cost of any fixed \(k_n\) good observations centered at zero is \(O_p(n)\), by their finite second moment. Thus the minimum cost, which is at least \((c n/2)(|\widehat\mu_{\rm pilot}|-M)_+^2\) on that event, implies \(\widehat\mu_{\rm pilot}=O_p(1)\). This argument holds for arbitrary contaminant placements. Whenever a location refit stays tight and its count divided by \(h\) converges to a value less than one, it selects no contaminated observations with probability tending to one: for every fixed bound on the center there are enough good points in a larger bounded interval and the minimum absolute contaminant tends to infinity. The \(k\)-nearest property then rules out selecting a contaminant. In particular the preliminary fit is the same as the exact good-only LTS fit except on an event of probability tending to zero.

For the good-only fit let \(k/h\to_p r\in(0,1)\), where the count can depend arbitrarily on the sample. The minimizing centers are tight by the preceding cost argument applied to an all-good sample with the retained fraction bounded away from zero. For a candidate center \(c\), the population squared objective per good observation is
\[
G(c,r)=\int_0^r\big[F_{|Z-c|}^{-1}(u)\big]^2\,du .
\]
For each \(a>0\), the centered Gaussian mass of an interval of radius \(a\) strictly exceeds the mass for \(c\ne0\) (differentiation in \(c>0\) gives \(\phi(c+a)-\phi(c-a)<0\), and use symmetry). Thus \(G(c,r)\) is strictly minimized at zero. On any compact set of centers and any compact subinterval of \(0<r<1\), the sample trimmed squared objective converges uniformly to \(G(c,r)\): the empirical CDF of \(|Z-c|\) is uniformly close to its population CDF over all \(c,a\) by the uniform empirical CDF convergence for \(Z\). The population radius quantiles up to any \(r\) in this compact subinterval lie in a common bounded interval. Their CDF derivative in the radius, \(\phi(c+a)+\phi(c-a)\), is bounded below on that interval, uniformly for compact \(c\). Hence the sorted-distance quantiles (including the integral up to the empirical \(k/h\)) and squared objectives converge uniformly. A deterministic compact contrast and tightness give consistency of the center and convergence of the selected residual radius to \(\mathbb P(|Z|\le a)^{-1}(r)\), in quantile notation. In particular the pilot center converges to zero and its raw RMS to \(s_0\).

The full index plot uses the window centered at the pilot with radius \(b\hat s\to_p A\). It contains no contaminated points with probability tending to one, since this window is tight. The good empirical CDF converges uniformly and the normal boundaries have zero mass. Thus \(\widehat h/h\to_p r_1\in(0,1)\), proving the stated strict underestimation. This step does not need the asymptotic fluctuations of the pilot or of its retained count.

## 2. The same-sample random trim cannot recover oracle efficiency

First apply the previous good-only consistency statement to the count \(\widehat h\), independent of no sample variables. Put \(C_h\) equal to the good-only refit at that count, and \(R_h\) its last selected absolute residual. Then \(C_h\to_p0\), \(R_h\to_p A\), and, writing \(P_h\) for the good empirical distribution,
\[
P_h\psi_{C_h,R_h}=0,\qquad \psi_{c,r}(z)=(z-c)1_{\{|z-c|\le r\}} .
\]
There are no radius ties at a sample-subset mean for \(k\ge3\) almost surely: any tie between distinct \(z_i,z_j\) is a nontrivial linear form \(z_i+z_j-2 k^{-1}\sum_{\ell\in S} z_\ell=0\), and take the finite union over subsets and pairs. The exceptional case \(\widehat h<3\) has probability tending to zero. Global good-only minimizing subset costs are also pairwise distinct almost surely for any fixed size \(\ge2\), since the cost difference is a nonzero polynomial in the Gaussian sample for distinct subsets (use the square coefficient of a variable in just one subset). These statements hold equally for the random size by a finite union over sizes.

On a deterministic compact \((c,r)\) neighbourhood of \((0,A)\) the functions \(\psi_{c,r}\) are bounded and constitute a VC-subgraph class: below and above the interval endpoints their value is zero, in the interval their value is \(z-c\). Thus the empirical process is asymptotically equicontinuous in \(L_2(P)\), and \(\psi_{C_h,R_h}\to\psi_{0,A}\) in \(L_2(P)\) in probability by boundedness and Gaussian continuity. It follows that
\[
(P_h-P)\psi_{C_h,R_h}=(P_h-P)\psi_{0,A}+o_p(h^{-1/2}).
\]
This is the only empirical-process assertion needed and requires no rate for \(R_h\to A\), nor independence of the chosen count and the good empirical distribution. The population mean is \(\int_{-r}^r t\,\phi(c+t)\,dt\), which vanishes at \(c=0\) for *all* \(r\) and has center derivative at \((0,A)\) equal to \(-I\). Differentiation is uniform locally, so \(P\psi_{C_h,R_h}=-[I+o_p(1)]C_h\), and the sample equation yields
\[
\sqrt h\,C_h=I^{-1}h^{-1/2}\sum_{i\in{\rm good}} Z_i 1_{\{|Z_i|\le A\}}+o_p(1).
\]
The variance of the summand is \(I\) and its covariance with \(Z_i\) is \(I\). The ordinary independent Gaussian-sample CLT applied to the displayed influence term and to the oracle mean proves both limits.

Finally, if the all-data refit is tight, the bounded-window exclusion argument in section 1 shows that with probability tending to one its selected observations are all good. On that event the exact all-data minimizer must equal the unique good-only minimizer for its size: the good-only solution is a feasible subset in the all-data optimization. Thus the limits transfer for every tight refit. A refit asymptotically equivalent to the oracle, or with asymptotically standard-normal oracle inference, is necessarily tight, so the alternative of no tightness also cannot give oracle behavior. This treats even designs where an isolated far-away cluster can compete with the trimmed size.

## Relation to prior work

Berenguer-Rico, Johansen and Nielsen, JRSS B 85 (2023) 886–912, [DOI 10.1093/jrsssb/qkad028, §6.1](https://doi.org/10.1093/jrsssb/qkad028), give the classical index-plot rule and directly establish its clean-sample false-positive fraction. Classical fixed-trim Gaussian LTS influence calculations are also prior, and the factor \(I\) agrees with them. The exact new comparisons are the original contaminated limit for the index-plot count, the same-sample random-trim expansion with no rate on the count, and the tightness-or-failure return for arbitrary diverging contaminants. The Klooster thesis reprint and the author's research listing were checked alongside the arXiv version, as were the exact title, reported index-plot algorithm, recent moment-condition LTS influence papers, and GitHub/Lean. No earlier proof of the full contaminated index-plot law and original refit conclusion was located.
