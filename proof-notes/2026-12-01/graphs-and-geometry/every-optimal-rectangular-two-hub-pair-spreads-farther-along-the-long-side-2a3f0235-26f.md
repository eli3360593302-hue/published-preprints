# Every optimal rectangular two-hub pair spreads farther along the long side

[Research question card](../../../problems/graphs-and-geometry/every-optimal-rectangular-two-hub-pair-spreads-farther-along-the-long-side-2a3f0235-26f.md)

## Original problem

For every a>0 with a≠1, let X and Y be independent uniform points in the width-one, length-a rectangle [0,1]×[0,a]. Locate two hubs p1=(p11,p12) and p2=(p21,p22) in this rectangle to minimize E[min{i=1,2} {||X-pi||_1+||Y-pi||_1}], and, without loss of the northeast ordering used in the two case formulations, impose p21≥p11 and p22≥p12. Define Δ1=p21-p11 and Δ2=p22-p12. Is it true that the global minimum over the Case 1 feasible set Δ1≥Δ2 is smaller than the global minimum over the Case 2 feasible set Δ1<Δ2 for every 0<a<1, whereas the Case 2 minimum is smaller than the Case 1 minimum for every a>1?

[Appendix 10.7, Two Hubs in a Non-Square Rectangle](https://arxiv.org/abs/2501.08439v1)

## Result

Wu–Geunes–Nie, arXiv:2501.08439v1 Appendix 10.7, unconditional conjecture immediately preceding Table 3 (publisher version Appendix G, DOI 10.1080/24725854.2026.2621996). For every nonsquare rectangle with uniform independent endpoints and the original two-hub Manhattan route cost, every minimizing pair is centered across the rectangle center, and its absolute coordinate gap is strictly larger along the longer side. More strongly the best value is strictly less than even the infimum in the contrary gap regime. This answers the original dichotomy, including the noncompact interpretation of the strict case, without needing to express the two values in radicals.

## Proof and verification

**Scope.** Wu–Geunes–Nie, arXiv:2501.08439v1 Appendix 10.7, unconditional conjecture immediately preceding Table 3 (publisher version Appendix G, DOI 10.1080/24725854.2026.2621996). For every nonsquare rectangle with uniform independent endpoints and the original two-hub Manhattan route cost, every minimizing pair is centered across the rectangle center, and its absolute coordinate gap is strictly larger along the longer side. More strongly the best value is strictly less than even the infimum in the contrary gap regime. This answers the original dichotomy, including the noncompact interpretation of the strict case, without needing to express the two values in radicals.

## 1. Medians give bounds before centering

Reflection in each coordinate takes any pair to the northeast ordering. Minima without this ordering have the same value. For a minimizing pair assign random endpoint pairs to one of the less expensive hubs, breaking ties measurably by any fixed rule. Let its assignment probabilities be \(w_1,w_2\). Moving either hub while retaining the assignment would produce an admissible cost upper bound for the moved pair, so each coordinate of each hub is a median of the finite measure of both assigned endpoint coordinates, weighted by half per endpoint. Its total mass is \(w_i\), and it is bounded above as a measure by the uniform coordinate marginal of all endpoints. For side length \(L\), if the two ordered hub coordinates are \(u\le v\), the first median obeys \(u/L\ge w_1/2\) and the second obeys \(1-v/L\ge w_2/2\). These bounds include zero assignment probability. Thus every minimizing pair has coordinate gaps at most half of the respective side lengths. Feasibility and existence follow from the continuous objective on the compact hub-position box.

## 2. Centering for every pair of such gaps

Let \(d\ge e\ge0\) be the two absolute gaps, and let \(L,S\) be the respective side lengths, in the same order as the gaps (not necessarily decreasing). We use \(L\ge2d,S\ge2e\). Put \(q=(m-L/2)/L\) and \(w=(n-S/2)/S\) for the two midpoint offsets, where \(m,n\) are absolute midpoints. For one uniform endpoint coordinate on the first side the difference between its distances to the higher and lower hubs has law
\[
 D+q\nu_d,\qquad
 D=(1-d/L)R_d+(d/L)U_d,\qquad \nu_d=\delta_d-\delta_{-d}.
\]
Here \(R_d\) is uniform on the two endpoints of \([-d,d]\), and \(U_d\) is uniform on the interval, with both laws \(\delta_0\) at zero gap. Indeed the difference is clipped at \(\pm d\), linear of slope -2 across the segment between the hubs, and the masses at \(\pm d\) are \((1-d/L)/2\pm q\). The other coordinate similarly has law \(E+w\nu_e\) with \(E=(1-e/S)R_e+(e/S)U_e\). The four draws are independent.

The expected minimum is the average of the two expected route costs minus half the expected absolute sum of these four differences. The average is
\[
 \frac{L+S}{2}+\frac{d^2}{2L}+\frac{e^2}{2S}+2Lq^2+2Sw^2
\]
by integrating \(|X-u|,|X-v|\) on each side. With independent \(X_1,X_2\) of law \(D\) and \(Y_1,Y_2\) of law \(E\), write \(X=X_1+X_2,\ Y=Y_1+Y_2,\ Z=X_1+Y_1\). Symmetry and expansion of the two squared convolutions give the difference from the centered cost as
\[
 \alpha q^2+\beta w^2-2Cqw+4e q^2w^2,
\]
where
\[
 \alpha=2(L-d)+\mathbb E|Y|,\quad
 \beta=2S-\mathbb E(2e-|X|)_+,\quad
 C=4e-2\mathbb E(|Z|-(d-e))_+.
\]
Indeed, the single-signed-measure coefficients vanish by parity, as do all odd total degree terms. The \(q^2\) gain coefficient in the absolute-sum expectation is \(4d-2\mathbb E|Y|\), since \(\nu_d^{*2}=\delta_{2d}+\delta_{-2d}-2\delta_0\) and \(|Y|\le2e\le2d\). The \(w^2\) coefficient is \(2\mathbb E(2e-|X|)_+\). The mixed coefficient is \(4C\): the \(\nu_d*\nu_e\) convolution gives \(2\mathbb E[(d+e-|Z|)_+-(d-e-|Z|)_+]\), equal to \(C\) since \(|Z|\le d+e\). The quartic coefficient in the absolute-sum expectation is \(-8e\) by evaluating \(4d-2|y|\) against \(\nu_e^{*2}\).

This quadratic part is positive definite. The case \(e=0\) is immediate from \(C=0,\alpha=2(L-d)>0,\beta=2S>0\). For \(e>0\), \(C\ge0\) from its difference-of-positive-parts expression. Also \(\mathbb E|Y|=e[1-(e/S)^2/3]\ge11e/12\), from endpoint/endpoint and endpoint/uniform expectations \(e\), and uniform/uniform expectation \(2e/3\). Thus \(\alpha\ge2d+11e/12\) and \(\beta\ge2e\).

For the cross coefficient, condition on \(X_1\) drawn from the endpoint part: \(\mathbb E[(|X_1+Y_1|-(d-e))_+]=e\) in this part by symmetry of \(Y_1\) and \(|Y_1|\le e\). For \(X_1\) drawn from the uniform part, at fixed \(Y_1=y\in[-e,e]\), the two triangular contributions beyond \(d-e\) integrate to
\(\{(e+y)^2+(e-y)^2\}/(4d)=(e^2+y^2)/(2d)\). As \(\mathbb E Y_1^2=e^2(1-2e/(3S))\ge2e^2/3\), summing the parts yields
\[
 \mathbb E(|Z|-(d-e))_+\ge (1-d/L)e+\frac{5e^2}{6L},
 \qquad 0\le C\le3e-\frac{5e^2}{6d}.
\]
For the final inequality use \(L\ge2d\) and \(2de-5e^2/3>0\). With \(D_*=d/e\ge1\), we have
\[
 C^2/e^2\le(3-5/(6D_*))^2<4D_*+11/6\le \alpha\beta/e^2.
\]
The middle comparison holds at 1 as \(169/36<35/6\). The left-hand side's derivative is \(5/D_*^2-25/(18D_*^3)\), decreasing on \([1,\infty)\) and less than 4 there. Positive definiteness and the nonnegative quartic prove that centering strictly improves any uncentered pair of the stated gaps. In particular all global minimizers are centered.

## 3. Swapping the two centered gaps

For fixed absolute gaps \(d\ge e\), let \(A=1/L,\ B=1/S\) encode the side lengths assigned to these gaps. For centered locations put
\[
 H(A,B)=\mathbb E|X_1+X_2+Y_1+Y_2|.
\]
Here the distributions are as in Section 2, with the other factors of the cost left at their actual lengths. \(H\) is polynomial of separate degrees at most two in \(A,B\). The following are its coefficients (all others zero), valid for all \(d\ge e\ge0\):
\[
\begin{array}{c|ccc}
 &B^0&B^1&B^2\\\hline
 A^0&d+e/2&0&-e^3/6\\
 A^1&-e(d-e)&-2e^3/3&de^3/3\\
 A^2&-(2d^3-3d^2e+2e^3)/6&e^4/3&-e^3(5d^2+2e^2)/30
\end{array}
\]
For a finite verification, let \(g=(d,d,e,e)\), \(a=(A,A,B,B)\), take \(I\subseteq\{1,2,3,4\}\), and \(k=|I|\). Expand each law as a mixture of endpoints and uniform interior. The four-sample distribution is symmetric under overall sign reversal, so the expectation of the absolute value is twice the expectation of the positive part. Integrating the positive part on the \(k\) uniform intervals by repeated antiderivatives, and summing over the endpoint sign choices for the other variables, gives exactly
\[
 H(A,B)=\frac{1}{8}\sum_{I}
 \frac{\prod_{i\in I}a_i\prod_{i\notin I}(1-g_i a_i)}{(k+1)!}
 \sum_{\sigma\in\{-1,1\}^4}
 \left(\prod_{i\in I}\sigma_i\right)
 \left(\sum_{i=1}^4 \sigma_i g_i\right)_+^{k+1}.
\]
The normalization follows because a uniform draw contributes the difference of its endpoint primitives times \(g_i a_i/(2g_i)=a_i/2\); an endpoint draw carries \((1-g_ia_i)/2\) per sign, and the absolute-value factor is 2. Sequential integrations are valid for positive gaps, extended by continuity to zero gaps. For each sign sum the only positive values to retain are among \(2d+2e,2d,2d-2e,2e\), allowing repetitions and zeros. This determines the displayed coefficients by expansion.

Writing \(C_d(A,B)=(L+S)/2+\{d^2 A+e^2 B-H(A,B)\}/2\) for centered cost, swapping lengths at fixed gaps has exact difference
\[
 C_d(A,B)-C_d(B,A)
 =\frac{(A-B)(d-e)}{2}
 \left[d+2e+(A+B)\frac{(d-e)(2d+e)}6+\frac{ABe^3}3\right].
\]
Thus if a minimizing pair had a strictly larger absolute gap \(d>e\) on the shorter side (\(A>B\)), gap interchange gives a strict improvement. It is feasible because both old gaps are \(\le L/2\) and \(S>L\). A zero gap in one direction is allowed in this comparison.

It remains to eliminate exactly tied gaps. Suppose the equal gap is \(d>0\). Keep centers fixed, and perturb the two gaps to \(d+t,d-t\) and \(d-t,d+t\) for sufficiently small \(t>0\), both admissible since \(d\le\min(L,S)/2\). Use the same four mixtures on scaled copies of \([-1,1]\) and their endpoint signs. Each of the sixteen terms in the mixture expansion has a mixing weight smooth in \(t\) about 0, and an expectation of an absolute affine function of \(t\). For fixed normalized draws, the right derivative minus left derivative of that absolute value is \(2|(U_1+U_2)-(V_1+V_2)|\) on the event that the unperturbed sum is zero, and zero elsewhere. Boundedness allows integration by dominated convergence. Smooth weights contribute no derivative jump. The nonnegative derivative jump of the absolute-sum expectation is strictly positive, already on the endpoint-only mixture (positive weight since both normalized gaps are at most 1/2), with \(U_1=U_2=1,\ V_1=V_2=-1\) of probability \(1/16\) there. Thus the centered objective, whose average-cost term is smooth and includes minus half the absolute-sum expectation, has strictly negative jump in derivative, and cannot attain a local minimum at \(t=0\). If both gaps are zero, a centered single location has cost \((L+S)/2\); the centered pair of gap \(L/4\) on one side only is better by \(35L/384\), using the \(e=0\) row formula \(H=d-d^3/(3L^2)\). This excludes equality.

By compactness the infimum over the closure of the losing regime is attained. That closure imposes the opposite weak inequality on absolute gaps, and contains no global minimizing pair by the two comparisons. Its infimum is therefore strictly larger than the global minimum. This proves Case 1 wins for \(a<1\) and Case 2 wins for \(a>1\) with the original strict direction. If the strict feasible case is described by a numerical minimum, the conclusion in fact holds against its infimum whether or not that minimum is attained.

## Original and nearest published scope

- arXiv:2501.08439v1 §10.7, Table 3 compares eight sampled aspects, and Table 4 observes centered numerically optimized pairs. The symmetry and directional ordering were not proved there. The version of record is IIE/IISE Transactions, pp.1435–1462, DOI 10.1080/24725854.2026.2621996, publisher search-rendered text confirming Appendix G and the numerical comparison; full direct publisher access was intermittent/403. The institution publication record https://digitalcommons.uncfsu.edu/college_business_economics/530/ confirms scope and authors.
- Campbell (1990), as discussed in the source §2 and §5.2, treats the one-dimensional continuum and the two-dimensional lattice-restricted comparison. That restriction does not admit both positive coordinate gaps and cannot imply this result. BARON experiments and the source's four-coordinate analytic objective polynomials are prior, as is reflection symmetry. The median bound used for centering and the coefficientwise strict centered interchange certificate are the new proof steps.
- Original/title/author/DOI, preprint and journal searching and native GitHub/Lean code, issue, PR and commit queries by arXiv number and nonsquare-rectangle wording returned mirrors or no full same-range result. The mathematical argument needs none of the reported numerical minima.
