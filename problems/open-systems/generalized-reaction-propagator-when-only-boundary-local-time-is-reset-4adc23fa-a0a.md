# Generalized reaction propagator when only boundary local time is reset

**Independently checked answer**

## Original problem

Compute the generalized position propagator killed by a nonexponential threshold on boundary local time, when independent resetting renews the local-time counter and threshold but preserves the physical position. Determine when the reset invariance in (65) can persist on the source interval.

Original bounded smooth reflecting geometry with a reactive boundary portion. A threshold has arbitrary normalized survival Psi and is drawn fresh each time the counter is reset as in original product (66). Clock is any iid positive waiting time law, Poisson included. Position is untouched.

[Benkhadaj–Grebenkov arXiv:2209.00947v2 §II C Eqs. (66)–(67) and the explicit line 369 question, generalized propagator under local-time-only reset with a nonexponential stopping law. Distinct from §II C Eqs. (68)–(69).](https://arxiv.org/html/2209.00947v2#S2.SS3)

## Result

At fixed $\lambda>0$, let $\gamma u$ be the pair of interval endpoint values and $\partial_nu$ the pair of outward derivatives. Every $u$ in the range of this leg resolvent satisfies
$
 \partial_n u=-\big[{\mathcal L}\Psi(M_\lambda)^{-1}
                       -M_\lambda\big]\,\gamma u,\qquad
 \gamma u=D^{-1}{\mathcal L}\Psi(M_\lambda)P_\lambda^*f .
 \tag{8}
$
This is obtained by applying both traces to (6). The second relation is onto $\mathbb R^2$, since $P_\lambda$ is injective from two boundary values and the Laplace survival is strictly positive at every $m>0$. Therefore the first bracket must be independent of $\lambda$. In fact at every $\lambda$ the same generator-domain function is available for every prescribed pair of boundary values, and its outward derivatives cannot depend on the resolvent parameter used to represent it. The symmetric boundary mode has Dirichlet-to-Neumann eigenvalue $\sqrt{\lambda/D}\tanh((L/2)\sqrt{\lambda/D})$, which varies over $(0,\infty)$. Hence
$
     {\mathcal L}\Psi(m)^{-1}-m=q\qquad\text{for every }m>0
$
with a constant $q\ge0$, using $\Psi\le1$. Laplace uniqueness and right continuity give $\Psi(\ell)=e^{-q\ell}$ for all $\ell\ge0$, forcing $c=1$. Conversely that exponential has pathwise multiplicativity, giving the source Eq. (65). Thus the only nondegenerate neutral threshold laws in either convention are exponential, including the no-reaction infinite threshold for $q=0$. The all-zero threshold is neutral separately, with the zero kernel under the literal convention and the Dirichlet killed kernel under the first-active-wall interpretation. This converse uses equality of the averaged position operators.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
