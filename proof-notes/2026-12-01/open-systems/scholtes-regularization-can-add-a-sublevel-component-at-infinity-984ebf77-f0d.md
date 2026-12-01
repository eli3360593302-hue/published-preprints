# Scholtes regularization can add a sublevel component at infinity

[Research question card](../../../problems/open-systems/scholtes-regularization-can-add-a-sublevel-component-at-infinity-984ebf77-f0d.md)

## Original problem

Let n,kappa be positive integers, let f:R^n->R and F_1,F_2:R^n->R^kappa be C^2, and set M={x in R^n : F_{1,j}(x)F_{2,j}(x)=0, F_{1,j}(x)>=0, F_{2,j}(x)>=0 for every j=1,...,kappa}. For t>0 set M_t^S={x in R^n : F_{1,j}(x)F_{2,j}(x)<=t, F_{1,j}(x)>=0, F_{2,j}(x)>=0 for every j=1,...,kappa}. Fix alpha in R and assume that every C-stationary point of the MPCC min{f(x):x in M} in the lower level set {x in M:f(x)<=alpha} is nondegenerate (MPCC-LICQ holds, every pair of biactive multipliers is nonzero, and the Lagrangian Hessian restricted to the MPCC tangent space is nonsingular) and satisfies NDC4 (each multiplier of a non-biactive active complementarity constraint is nonzero). Does there exist t_0>0 such that, for every t in (0,t_0), the lower level sets {x in M:f(x)<=alpha} and {x in M_t^S:f(x)<=alpha} are homotopy equivalent?

[Conclusion](https://arxiv.org/abs/2501.07383)

## Result

The original conclusion raises the global question without specifying a compactness condition on the nearby relaxed sublevels. The local NDC results of the source and the related [2026 same-author work on disjunctive regularizations](https://arxiv.org/html/2605.29757) concern local stationary behavior or a different regularization. Classical compact-layer MPCC Morse theory uses compactness of the relevant level layers. The present example has a compact original sublevel and diagnoses failure of control of the relaxed layers. The exact original and related-author, equivalent-topic, GitHub/Lean searches did not locate this global counterexample in inspectable sources. The conclusion concerns the original range without an additional relaxed compactness condition.

## Proof and verification

Lämmel–Shikhman, *On stability of the Scholtes regularization for mathematical programs with complementarity constraints*, [arXiv:2501.07383, conclusion](https://arxiv.org/html/2501.07383), asks about homotopy equivalence of the corresponding lower level sets. Under the stated NDC1–NDC4 conditions at every original C-stationary point, the general conclusion fails. The original sublevel can be compact and the objective bounded below.

On \(\mathbb R^2\) with coordinates \((s,v)\) use one pair of constraints and level \(\alpha=1\):
\[
F_1(s,v)=s,\qquad F_2(s,v)=\frac1{1+s^2},\qquad
f(s,v)=v^2-\frac{s}{1+s^2}.
\]
These functions are smooth and semialgebraic. The unregularized feasible set is exactly \(M=\{s=0\}\). On it \(f(0,v)=v^2\), so \(M\cap\{f\le1\}\) is a compact interval. The only C-stationary point is \((0,0)\). Its pair is nonbiactive, its only active gradient is \(\nabla F_1=(1,0)\), and its multiplier in the convention \(\nabla f=\lambda\nabla F_1\) is \(-1\). Thus MPCC-LICQ and NDC4 hold, and the biactive multiplier condition is empty. The Hessian of the Lagrangian is \(2\) on the one-dimensional tangent in the \(v\) direction, so NDC3 holds as well.

Put \(h(s)=s/(1+s^2)\). For \(0<t<1/2\), the Scholtes feasible condition is \(s\ge0\), \(h(s)\le t\). Since \(h\) increases from 0 to \(1/2\) on \([0,1]\) and decreases to 0 on \([1,\infty)\), the possible \(s\) are
\[
[0,a_t]\ \cup\ [b_t,\infty),\qquad
a_t=\frac{1-\sqrt{1-4t^2}}{2t}<1<
b_t=\frac{1+\sqrt{1-4t^2}}{2t}.
\]
At each such \(s\), the objective sublevel is \(|v|\le\sqrt{1+h(s)}\) and includes \(v=0\). Vertical contraction of \(v\) is a deformation retraction to the two displayed intervals. The relaxed sublevel has two path components while the original has one. Hence no \(t_0>0\) gives eventual homotopy equivalence. The component with \(s\ge b_t\) has no bounded subsequence as \(t\downarrow0\) and cannot be controlled by local stationary-point stability.

The original conclusion raises the global question without specifying a compactness condition on the nearby relaxed sublevels. The local NDC results of the source and the related [2026 same-author work on disjunctive regularizations](https://arxiv.org/html/2605.29757) concern local stationary behavior or a different regularization. Classical compact-layer MPCC Morse theory uses compactness of the relevant level layers. The present example has a compact original sublevel and diagnoses failure of control of the relaxed layers. The exact original and related-author, equivalent-topic, GitHub/Lean searches did not locate this global counterexample in inspectable sources. The conclusion concerns the original range without an additional relaxed compactness condition.
