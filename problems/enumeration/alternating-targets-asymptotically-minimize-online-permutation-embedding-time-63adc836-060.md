# Alternating targets asymptotically minimize online permutation-embedding time

**Independently checked answer**

## Original problem

Prove or disprove c_-=c_alt, the asymptotic minimization of the expected online embedding time by the alternating increasing pattern, over all target permutations of each length.

Original irreversible stopped iid Uniform[0,1] host, all targets of length k, minimized expected completion time β. Same Bellman kernel as in Theorem 1.1. Conjecture 1.10(1) alternating leading value is known; 1.10(3) separate finite exact branch is not required here.

[§1.3 Conjecture 1.10(2) equation (7); §5.1 exact minimization recurrence (46).](https://arxiv.org/html/2608.19050v1#S1.SS3)

## Result

Let $\beta(\pi)$ denote the original minimum expected online embedding time, and $\beta_k^-=\min_{\pi\in\Pi_k}\beta(\pi)$. Let $v_*>0$ satisfy $\sinh(2v_*)-2v_*=1$, and put $\alpha=\cosh(v_*)/2$. For every target of each length $k\ge45$,

$$
\sqrt{\beta(\pi)}\ \ge\ \alpha(k+1).
 \tag{1}
$$

The alternating family's limiting square-root slope is $\alpha$, so $c_-=c_{\mathrm{alt}}=\alpha^2$, proving the original asymptotic minimizer conjecture. The separate clause 1.10(3) asks for an exact finite minimizer.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
