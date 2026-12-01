# Nonlinear traps in finite-duration resetting between two targets

**Independently checked answer**

## Original problem

Extend the finite-time two-competing-target work–time calculation to nonlinear confining return potentials and identify exactly when the linear model's return-diffusivity invariance survives under the same source protocol.

One-dimensional exploration diffusivity D, fixed 0<x_R<L with both endpoints absorbing only during exploration, exponential exploration reset rate r, instantaneous trap switch, a finite noisy diffusion return until x_R with no target detection anywhere in return. Return trap is a common radial increasing V(|x−x_R|) on the full line, differentiable for positive distance, confining enough for finite return means at every diffusivity in question.

[Chen–Tang–Li arXiv:2611.23790v1 §VII final paragraph (lines 308–315), following the linear work–cumulative-return identity §VI (and original model §II and work §V).](https://arxiv.org/html/2611.23790v1#S7)

## Result

**Result.** The same search can be solved exactly through a killed exploration Green function and a scalar half-line return function. The mean and complete distribution of the switching work are independent of $d$ for every such trap. For a nonaffine convex trap the mean total return time is strictly *decreasing* in $d$ for every $r>0$, and for a nonaffine concave trap it is strictly *increasing*. Both comparisons hold at the same work distribution with $D,L,x_*,r,V$ fixed. Fixing just one exploration geometry $(D,L,x_*)$, the mean global first-passage time is independent of $d>0$ for every $r>0$ **if and only if** $V(x)=a x$ with $a>0$. At one fixed $d,D,r>0$, the linear source's exact proportionality between mean work and mean return time holds with a common coefficient over all centered interval widths **if and only if** the trap is linear.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
