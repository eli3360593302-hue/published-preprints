# Tomkins inequalities on a sigma-lattice

[Research question card](../../../problems/quantum-information/tomkins-inequalities-on-a-sigma-lattice-377fc6be-682.md)

## Original problem

For a σ-lattice A and α∈(0,1), does the scoring-function conditional quantile q_α(Y|A) (built from minimisers A_η of E[1_C(1_{Y<η}−α)]) coincide with the quantile of the isotonic conditional law (the Tomkins-type characterization known for σ-algebras)?

[Section 6.3, Remark 7](https://arxiv.org/abs/2307.09032)

## Result

For every probability space, sigma-lattice $\mathcal A$, real $Y$, and $0<\alpha<1$, the lower ICL quantile satisfies the isotonic Tomkins inequalities. They fail to characterize score-optimal quantiles. For every such $\alpha$, a finite two-level lattice gives a strictly suboptimal isotonic forecast satisfying both Tomkins inequalities exactly, even though the ICL quantile at each level is unique. For integrable $Y$ the same forward implication holds for all minimizers of expected pinball loss. This resolves both the forward implication and the coincidence reading of Remark 7.

## Proof and verification

**Original scope.** Sebastian Arnold and Johanna Ziegel, *Isotonic conditional laws*, [arXiv:2307.09032v2 §6.3, Remark 7](https://arxiv.org/html/2307.09032v2#S6.SS3), with Definition 2.1 and (4)–(5). [Published paper, Bernoulli 31 (2025) 1140–1159, DOI 10.3150/24-BEJ1764](https://doi.org/10.3150/24-BEJ1764). Remark 7 distinguishes Tomkins's conditional-probability inequalities from the authors' score-based construction and asks if the approaches coincide for a sigma-lattice. the problem statement conflates the already-proved score/ICL agreement in the cited proposition with this open question. Here the conditional probabilities in the Tomkins inequalities are the Definition 2.1 isotonic expectations of the two event indicators at the same random forecast $X$.

**Scope.** For every probability space, sigma-lattice $\mathcal A$, real $Y$, and $0<\alpha<1$, the lower ICL quantile satisfies the isotonic Tomkins inequalities. They fail to characterize score-optimal quantiles. For every such $\alpha$, a finite two-level lattice gives a strictly suboptimal isotonic forecast satisfying both Tomkins inequalities exactly, even though the ICL quantile at each level is unique. For integrable $Y$ the same forward implication holds for all minimizers of expected pinball loss. This resolves both the forward implication and the coincidence reading of Remark 7.

## 1. From threshold optimality to the random-threshold Tomkins conditions

Set $c=1-\alpha$. For each real $t$, let $U_t=\mathbf1_{\{Y>t\}}$ and $g_t=\mathbb E(U_t\mid\mathcal A)$. Directly from the two clauses of Definition 2.1, for $A\in\mathcal A$,
$$
 \mathbb E[(U_t-c)\mathbf1_A]
 \le\mathbb E[(g_t-c)\mathbf1_A]
 \le\mathbb E[(g_t-c)\mathbf1_{\{g_t>c\}}]
 =\mathbb E[(U_t-c)\mathbf1_{\{g_t>c\}}].
$$
Let $X$ be the lower $\alpha$-quantile of the ICL. For each $t$, its upper level $\{X>t\}$ is $\{g_t>c\}$ almost surely by the CDF-quantile identity and the definition of ICL. Thus it maximizes the displayed threshold objective for each fixed $t$.

Write the pinball loss as $\rho_\alpha(x,y)=\alpha(y-x)_++(1-\alpha)(x-y)_+$. For any two $\mathcal A$-measurable real forecasts $X,X'$ with $\mathbb E|X'-X|<\infty$, the exact change is
$$
 \mathbb E[\rho_\alpha(X',Y)-\rho_\alpha(X,Y)]
  =\int_{\mathbb R}\mathbb E\!\left[
    (\mathbf1_{\{X'>t\}}-\mathbf1_{\{X>t\}})(c-U_t)\right]dt.             \tag{1}
$$
Indeed the loss is piecewise linear in the forecast with slope $c-\mathbf1_{\{y>t\}}$ at $t\ne y$. The absolute integrated indicator difference is $|X'-X|$, so Fubini applies to the signed difference under the stated hypothesis even for nonintegrable $Y$. By the threshold optimality of $X$, the right side is nonnegative.

For $A\in\mathcal A$, $X+\epsilon\mathbf1_A$ is $\mathcal A$-measurable. Its upper level at $t$ is $\{X>t\}\cup(A\cap\{X>t-\epsilon\})$. For $L=A^c$ the lower perturbation $X-\epsilon\mathbf1_L$ is also $\mathcal A$-measurable, since its upper level is $\{X>t+\epsilon\}\cup(A\cap\{X>t\})$. Apply (1) to both and take the one-sided derivatives at zero, justified by the uniform difference-quotient bound 1. The resulting two inequalities are
$$
 \mathbb E[(\mathbf1_{\{Y>X\}}-c)\mathbf1_A]\le0
       \quad(A\in\mathcal A),\qquad
 \mathbb E[(\mathbf1_{\{Y\ge X\}}-c)\mathbf1_L]\ge0
       \quad(L=A^c,\ A\in\mathcal A).                                  \tag{2}
$$
The same derivative argument works for any forecast minimizing finite expected pinball loss.

Let $g=\mathbb E(\mathbf1_{\{Y>X\}}\mid\mathcal A)$. Test the first inequality in (2) on $\{g>c\}\in\mathcal A$. Equality (2) of the source's Definition 2.1 on $\sigma(g)$ shows that $\mathbb E[(g-c)\mathbf1_{\{g>c\}}]\le0$, so $g\le c$ almost surely. Likewise let $h=\mathbb E(\mathbf1_{\{Y\ge X\}}\mid\mathcal A)$. The set $\{h<c\}$ is the complement of an $\mathcal A$-set, since $\{h\ge c\}=\bigcap_{n\ge1}\{h>c-1/n\}$. The second inequality and equality on $\sigma(h)$ give $h\ge c$. These are the Tomkins inequalities at level $\alpha$ using isotonic probabilities.

## 2. Strict reverse failure with a unique ICL quantile

Use an ordered feature $D=1,2$ with $\Pr(D=1)=c$, $\Pr(D=2)=\alpha$, and $\mathcal A=\{\varnothing,\{D=2\},\Omega\}$. Conditionally on $D=1$, let $Y$ be equally likely $1/2$ or $1$. Conditionally on $D=2$, let $Y$ be equally likely $0$ or $1/2$. This is a four-atom law with strictly positive atom probabilities. Put $X(1)=1/4$, $X(2)=3/4$. Both event indicators $\mathbf1_{\{Y>X\}},\mathbf1_{\{Y\ge X\}}$ are exactly $\mathbf1_{\{D=1\}}$, whose conditional expectation given $\mathcal A$ is the constant $c$: the condition on the proper upper set in Definition 2.1 is $0\le c\alpha$, and the global means agree. Thus both Tomkins bounds hold with equality.

For every $t$, the raw survival probability conditional on $D=1$ is at least that conditional on $D=2$. The isotonic projection is therefore the constant pooled survival probability, as may be checked directly in Definition 2.1 using the single proper upper set. The ICL law at both $D$-levels has masses $\alpha/2,1/2,c/2$ at $0,1/2,1$. Its unique $\alpha$-quantile is $1/2$: the CDF there jumps strictly over $\alpha$. Moving from the constant forecast $1/2$ to $X$ increases risk by
$$
       c\cdot(\alpha/4)+\alpha\cdot(c/4)=\alpha c/2>0.
$$
The first term moves the first-level prediction a quarter below all its responses and the second moves the second-level prediction a quarter above all its responses. This excludes the score-based interpretation as well as equality to the ICL quantile. The example works for every $0<\alpha<1$, including exactly the median in the source.

## 3. Prior scope

Tomkins, [Ann. Probab. 3 (1975), 375–379](https://doi.org/10.1214/aop/1176996411), characterizes ordinary conditional medians using a sigma-algebra. Arnold–Ziegel prove equivalence of their score-based choice and the ICL quantile and establish calibration after conditioning on the sigma-algebra generated by the forecast, a different operation from the two lattice probabilities in Remark 7. Jordan–Mühlemann–Ziegel, [Ann. Inst. Stat. Math. 74 (2022) 489–514](https://doi.org/10.1007/s10463-021-00808-0), characterize finite isotonic threshold loss minimizers and are prior for the score side. The 2026 Survival-IDR work, the authors' publication lists, and the Henzi isodistrreg and 2026 IDR-calibration repositories concern other calibration or estimator contracts. Searches by source ID, Tomkins, random event indicators, author pages, preprints and GitHub/Lean did not find a result on the strict inclusion in Remark 7. The simple direction above uses Brunk's original two defining inequalities and one-sided variation; the strict direction uses the same two indicators for an off-optimum forecast.
