# The DCA p4 sublinear bounds are not sharp even at two steps

[Research question card](../../../problems/open-systems/the-dca-p4-sublinear-bounds-are-not-sharp-even-at-two-steps-c08ad291-dd8.md)

## Original problem

Let d>=1, let F=f_1-f_2 be lower bounded on R^d, and let f_i belong to F_{mu_i,L_i} for i=1,2, where L_i in (0,infinity], mu_i<L_i, and F_{mu,L} consists of proper lower-semicontinuous functions f such that f-(mu/2)||.||^2 and (L/2)||.||^2-f are convex (with only the first condition when L=infinity). Assume at least one of f_1,f_2 is smooth, mu_1+mu_2>0 or mu_1=mu_2=0, and that N>=1 DCA iterations are well defined: choose g_2^k in partial f_2(x^k) and x^{k+1} in argmin_w{f_1(w)-<g_2^k,w>}, so that some g_1^{k+1} in partial f_1(x^{k+1}) equals g_2^k. For every admissible parameter quadruple in one of the following domains: p_1: L_1>=L_2>mu_1>=0 and [mu_2>=0, or mu_1>-mu_2>0 with mu_1^{-1}+mu_2^{-1}+L_2^{-1}<=L_1^{-1}(2+L_2/mu_2)]; p_2: L_2>=L_1>mu_2>=0 and [mu_1>=0, or mu_2>-mu_1>0 with mu_1^{-1}+mu_2^{-1}+L_1^{-1}<=L_2^{-1}(2+L_1/mu_1)]; p_3: mu_1>-mu_2>0, L_2>mu_1, L_1>mu_2, and L_1^{-1}(2+L_2/mu_2)<=mu_1^{-1}+mu_2^{-1}+L_2^{-1}<=0; or p_4: mu_2>-mu_1>0, L_2>mu_1, L_1>mu_2, and L_2^{-1}(2+L_1/mu_1)<=mu_1^{-1}+mu_2^{-1}+L_1^{-1}<=0, are the corresponding constants p_i=sigma_i+sigma_i^+ sharp for every N in the DCA rate (1/2)min_{0<=k<=N}||g_1^k-g_2^k||^2 <= [F(x^0)-F(x^N)]/[p_i N] (and, when L_1>mu_2, in the strengthened denominator p_i N+1/(L_1-mu_2) with F(x^N) replaced by F^*=inf F)? Here for p_1, sigma_1=L_2^{-1}(L_2-mu_1)/(L_1-mu_1) and sigma_1^+=L_2^{-1}[1+(L_2^{-1}-L_1^{-1})/(mu_1^{-1}-L_1^{-1})]; for p_2, sigma_2=L_1^{-1}[1+(L_1^{-1}-L_2^{-1})/(mu_2^{-1}-L_2^{-1})] and sigma_2^+=L_1^{-1}(L_1-mu_2)/(L_2-mu_2); for p_3, sigma_3=L_1^{-1}(mu_1^{-1}+mu_2^{-1}+L_2^{-1})/(mu_1^{-1}+mu_2^{-1}+L_2^{-1}-L_1^{-1}) and sigma_3^+=1/(L_2+mu_2); and for p_4, sigma_4=1/(L_1+mu_1) and sigma_4^+=L_2^{-1}(mu_1^{-1}+mu_2^{-1}+L_1^{-1})/(mu_1^{-1}+mu_2^{-1}+L_1^{-1}-L_2^{-1}).

[Section III](https://arxiv.org/abs/2403.16864)

## Result

**Original.** , Rotaru–Patrinos–Glineur arXiv:2403.16864v1 Conjecture III.2, Theorem III.2 Eqs. (2),(3), Table I and literal DCA argmin in §II. For regimes $p_1,\ldots,p_4$ the source conjectures tightness at every horizon. This is false for $p_4$ with two steps, both for the trajectory-decrease form and for the strengthened initial-optimal-gap form. We give strict universal improvements at a fixed admissible parameter tuple, with all source assumptions and nonzero admissible examples.

## Proof and verification

**Original.** Rotaru–Patrinos–Glineur arXiv:2403.16864v1 Conjecture III.2, Theorem III.2 Eqs. (2),(3), Table I and literal DCA argmin in §II. For regimes \(p_1,\ldots,p_4\) the source conjectures tightness at every horizon. This is false for \(p_4\) with two steps, both for the trajectory-decrease form and for the strengthened initial-optimal-gap form. We give strict universal improvements at a fixed admissible parameter tuple, with all source assumptions and nonzero admissible examples.

Choose \((\mu_1,\mu_2,L_1,L_2)=(-1,3/2,4,5)\). The table's \(S=1/\mu_1+1/\mu_2+1/L_1=-1/12\) is strictly between \((2+L_1/\mu_1)/L_2=-2/5\) and zero; \(\mu_2>-\mu_1>0,\ L_2>\mu_1,\ L_1>\mu_2\). Thus this is genuine interior \(p_4\), not a shared boundary. The Table I coefficients are \(\sigma_4=1/3,\ \sigma_4^+=1/17\), and \(p_4=20/51\). Let \(m_N=\min_{0\le k\le N}\|g_1^k-g_2^k\|^2\).

## Pay the first and later steps separately

With \(G^0=\nabla f_1(x^0)-g_2^0\), the initial bound of #23661 v4660 applies at this tuple because its proof only uses \(L_1=4\), \(\mu_2=3/2\), \(|\mu_1|\le 4\), and the original actual global minimizer. Indeed the value of \(f_1-\langle g_2^0,\cdot\rangle\) at the exact update is at most its value at \(x^0-G^0/4\). Upper curvature pays \(\|G^0\|^2/8\) in its decrease. Lower curvature of \(f_2\) pays \((3/4)\|x^0-x^1\|^2\) in the remaining Bregman term. Since \(\nabla f_1\) is 4-Lipschitz and \(\nabla f_1(x^1)=g_2^0\), the sum is at least \((11/32)m_N/2\).

For each later step return the convex-envelope tail from #23538 v4668, which is valid here in the disjoint \(p_4\) range. For completeness, \(q=f_1^{**}\) is finite, and \(q-f_2\) is bounded below since \(f_2+\inf F\) is a convex minorant. Translating a near-optimal finite convex combination for \(q(x)\) by \(\pm v\) shows \(q(x+v)+q(x-v)-2q(x)\le4\|v\|^2\). The continuous midpoint condition makes \(q\in\mathcal F_{0,4}\). The original global argmin at every \(x^{k+1}\) supplies an affine supporting minorant proving \(q(x^{k+1})=f_1(x^{k+1})\) and \(\nabla q(x^{k+1})=\nabla f_1(x^{k+1})=g_2^k\). It also proves it is a global update with \(q\). Thus all subsequent objective decreases and both endpoint residuals are precisely the same for the convex-first pair \((q,f_2)\).

The source's own Theorem III.1 now applies in convex \(p_2\) with parameters \((0,3/2,4,5)\). Its coefficient sum is
\[
\frac{4+3/2+(4-3/2)^2/(5-3/2)}{4^2}=\frac{51}{112}.
\]
Each tail step therefore pays at least \((51/112)m_N/2\). In particular the actual two-step decrease satisfies
\[
F(x^0)-F(x^2)\ \ge\ \frac{m_2}{2}\left(\frac{11}{32}+\frac{51}{112}\right)
=\frac{m_2}{2}\frac{179}{224}.
\]
The original coefficient is \(2p_4=40/51\), strictly smaller by \(169/11424>0\). Relative to the optimal value, \(F\) is differentiable with upper curvature \(4-3/2=5/2\). Applying that quadratic upper bound at \(x^2\) in its negative gradient direction gives \(F(x^2)-F^\star\ge(2/5)m_2/2\). This is exactly the last term of the original strengthened denominator, so the same positive gap remains in Eq. (3). The comparison is uniform over the original class at the indicated tuple. The gap also persists at every \(N\ge2\) since the corrected tail slope \(51/112\) exceeds \(p_4=20/51\).

For example \(f_1(x)=2x^2\) and \(f_2(x)=3x^2/4\) are in the classes, coercive difference, and starting at any nonzero \(x^0\) gives \(x^{k+1}=3x^k/8\) with positive minimum residual at each finite horizon. The improved bound on nontrivial instances therefore refutes the sharpness assertion in both forms.

**Identity and prior scope.** The original source applies the symmetric algebra to derive valid upper guarantees from stationarity, but the conjecture is about the globally solved subproblem. Theorem III.1 in convex \(p_2\) is inherited; the precise return to original decreases/residuals and separate initial term give the strict comparison. arXiv:2506.01791v2, the AISTATS proceedings and the later [Evidence Press paper on the DCA gradient-mapping conjecture](https://doi.org/10.5281/zenodo.24525074) concern displacement/gradient mapping or convex-first domains, as does the nearest neighboring regime in Rotaru's 2026 thesis. Nothing found in exact-title, author, GitHub, and successor search proved this \(p_4\) global-subproblem residual improvement. #23661 answers the distinct one-step \(p_6\) conjecture and #23538 the distinct large-horizon \(p_5/p_6\) conjecture. This result returns their load-bearing steps to the actual finite-horizon \(p_4\) domain and does not claim individual conclusions for \(p_1,p_2,p_3\).
