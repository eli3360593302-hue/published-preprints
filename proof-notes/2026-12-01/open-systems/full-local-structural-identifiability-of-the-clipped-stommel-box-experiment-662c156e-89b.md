# full local structural identifiability of the clipped Stommel-box experiment

[Research question card](../../../problems/open-systems/full-local-structural-identifiability-of-the-clipped-stommel-box-experiment-662c156e-89b.md)

## Original problem

For the nonsmooth Stommel-box system on t in [0,1], dot T = theta_1 + 2 sin(20t) - T - T|T-V| and dot V = theta_2 + sin(20t) - V theta_3 - V|T-V|, with T(0)=1, V(0)=2, and measured output y(t)=max(T(t),0.5), is the parameter-to-output map theta=(theta_1,theta_2,theta_3) -> y(.;theta) locally injective at theta*=(3,1.1,0.3)? Equivalently, does there exist a neighborhood N of theta* in R^3 such that, for every theta,theta' in N, y(t;theta)=y(t;theta') for every t in [0,1] implies theta=theta'? This asks whether the authors' observed full-rank 10-by-3 L-SERC matrices for all primary directions d=+-e_i (i=1,2,3), together with their full-rank twin-probing tests using epsilon_twin=0.01, can be upgraded from natural/partial identifiability evidence to local structural identifiability for this fixed experiment.

[Section V](https://arxiv.org/abs/2403.12930)

## Result

**Answer: yes.** The actual temperature output on $[0,1]$ separates every pair of sufficiently nearby parameter triples at the fixed inputs and fixed initial states. This proves the conjecture made after the numerical probing in [Stechlinski–Eisa–Abdelfattah, §V, Eq. (33), arXiv:2403.12930v1](https://arxiv.org/html/2403.12930v1#S5), and [the 2025 published paper, §VI, Eq. (29), pp. 4182–4183](https://doi.org/10.1109/TAC.2025.3533366) ([author-uploaded public full text](https://www.researchgate.net/publication/388379775_Identifiability_and_Observability_of_Nonsmooth_Systems_via_Taylor-Like_Approximations)). The exact threshold printed in the preprint is $0.5$ and in the published paper $1.5$; both are covered. The [authors' code repository](https://github.com/MDCL-UC/L-SERC-Algorithm) numerically implements L-SERC; its ranks are not assumed. Their 2026 nonsmooth averaging and DAE observability continuations concern other questions. Targeted search and their publication lists did not reveal the exact pairwise-injectivity proof.

## Proof and verification

**Answer: yes.** The actual temperature output on \([0,1]\) separates every pair of sufficiently nearby parameter triples at the fixed inputs and fixed initial states. This proves the conjecture made after the numerical probing in [Stechlinski–Eisa–Abdelfattah, §V, Eq. (33), arXiv:2403.12930v1](https://arxiv.org/html/2403.12930v1#S5), and [the 2025 published paper, §VI, Eq. (29), pp. 4182–4183](https://doi.org/10.1109/TAC.2025.3533366) ([author-uploaded public full text](https://www.researchgate.net/publication/388379775_Identifiability_and_Observability_of_Nonsmooth_Systems_via_Taylor-Like_Approximations)). The exact threshold printed in the preprint is \(0.5\) and in the published paper \(1.5\); both are covered. The [authors' code repository](https://github.com/MDCL-UC/L-SERC-Algorithm) numerically implements L-SERC; its ranks are not assumed. Their 2026 nonsmooth averaging and DAE observability continuations concern other questions. Targeted search and their publication lists did not reveal the exact pairwise-injectivity proof.

## 1. Exact analytic return to initial time

Write the initial branch (where \(T<V\)) as
\[
 T'=\theta_1+2\sin(20t)-T(1+V-T),\qquad
 V'=\theta_2+\sin(20t)-V(\theta_3+V-T).
\]
The initial state is \((T,V)=(1,2)\), the reference parameter \((3,11/10,3/10)\). For the original nonsmooth equation and parameters in a small neighborhood of this triple, the positive orthant is invariant: the derivatives on \(T=0\) and \(V=0\) are strictly positive since \(\theta_1>2,\theta_2>1\). Also \(T'\le \theta_1+2\), \(V'\le\theta_2+1\) there since \(\theta_3>0\). Local Lipschitzness and these finite bounds give existence and uniqueness through time \(1\).

Section 2 verifies rigorously that the reference initial branch has \(V-T>0.16\) throughout \([0,1/2]\) and \(T(1/2)>1.66\). By continuous dependence on the compact interval for this polynomial-in-state ODE, these strict margins persist with \(V>T\) and \(T(1/2)>1.5\) in an open parameter neighborhood. In particular, its analytic solutions on a real interval containing \([0,1/2]\) coincide with the actual system there, and each pair of nearby solutions has an open interval immediately preceding \(1/2\) where the common clipping threshold is strictly below both temperatures. If both observed traces are equal, their analytic temperature states agree there and therefore on all of \([0,1/2]\). This uses the identity theorem on the same initial branch, without assuming smoothness across a switch or across the clip kink.

The initial first equation gives \(\theta_1=T'(0)+2\). Then \(V(t)=(\theta_1+2\sin(20t)-T'(t))/T(t)-1+T(t)\) near zero, where \(T>0\). Thus the salinity states also agree near zero. Subtracting their second equations gives \(\theta_2-\tilde\theta_2=(\theta_3-\tilde\theta_3)V(t)\). The reference \(V'(0)=11/10-2(3/10+1)=-3/2\), hence \(V'(0)\ne0\) uniformly after shrinking the parameter neighborhood. Differentiating the last identity gives \(\theta_3=\tilde\theta_3\), and then \(\theta_2=\tilde\theta_2\). This compares arbitrary pairs in the neighborhood, as needed for full structural identifiability. For the lower preprint threshold \(0.5\), the same proof could start with an observed interval next to zero even without the branch certificate.

## 2. Integer certificate for the published threshold

Run explicit Euler on the initial branch, \(\theta=\theta^\star\), at step \(h=1/20000\). Keep center coordinates on the grid of denominator \(S=10^{10}\), rounding each coordinate down after each update. Use the Taylor polynomial of degree 51 for \(\sin(20t)\), then round it down to the same grid. For \(0\le t\le 1/2\), the Taylor error is below \(10^{-14}\) by the scalar derivative bound and \(10^{52}/52!<10^{-14}\). The per-step infinity-norm error from both roundings is at most \(1/S+2h(1/S+10^{-14})\).

On the box \([0.9,2.2]^2\) for \(0\le t\le 1/2\), the initial-branch vector field has infinity norm at most \(7\), row-sum Jacobian norm at most \(6\), and time derivative infinity norm at most \(40\). For the Jacobian the diagonal entries are \(2T-V-1\) and \(T-2V-0.3\), lying in \([-1.4,2.5]\) and \([-3.8,0.1]\); off-diagonal magnitudes are \(T,V\le2.2\). Thus the one-step Euler truncation error for the actual solution staying in this box is at most \((40+6\cdot7)h^2/2=41h^2\). With \(\delta\) the sum of truncation and rounding error, the mesh errors satisfy \(e_{k+1}\le(1+6h)e_k+\delta\). At \(kh\le1/2\) this gives \(e_k\le\delta(e^3-1)/(6h)<.007\), using \(e^3<21\). At a possible earlier first exit during a partial interval the state differs from the left mesh center by at most \(e_k+7h<.00735\). The integer checks below put every center in \([1,2]^2\), preventing any such exit, so the error calculation holds throughout. The smallest computed mesh gap is \(>0.18\) and the endpoint temperature \(\ge1.67\); subtracting \(2(.00735)\) and \(.007\), respectively, proves the margins used above.

The following uses no floating-point operations and was executed successfully. Its last line gives the integer endpoint coordinates and least gap in units \(1/S\), then the rational upper error.

```python
from math import factorial
from fractions import Fraction

scale = 10**10
mesh = 20000
denominator = factorial(51) * 1000**51
coefficient = [
    (-1)**j * (factorial(51) // factorial(2*j+1)) * 1000**(50-2*j)
    for j in range(26)
]
assert 10**52 * 10**14 < factorial(52)
x, y = scale, 2 * scale
least_gap = y-x
for k in range(mesh//2):
    u = scale * sum(q*k**(2*j+1) for j,q in enumerate(coefficient)) // denominator
    f = 3*scale**2 + 2*u*scale - x*(scale+y-x)
    g = (11*scale**2)//10 + u*scale - y*(3*scale//10+y-x)
    x, y = x + f//(mesh*scale), y + g//(mesh*scale)
    assert scale <= x <= 2 * scale and scale <= y <= 2 * scale
    least_gap = min(least_gap,y-x)
assert least_gap >= 18 * scale // 100
assert x >= 167 * scale // 100
h = Fraction(1,mesh)
delta = 41*h*h + Fraction(1,scale) + 2*h*(Fraction(1,scale)+Fraction(1,10**14))
assert delta * 20/(6*h) < Fraction(7,1000)
print(x,y,least_gap,delta * 20/(6*h))
```
