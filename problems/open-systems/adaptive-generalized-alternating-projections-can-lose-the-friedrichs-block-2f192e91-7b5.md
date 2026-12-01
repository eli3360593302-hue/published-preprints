# Adaptive generalized alternating projections can lose the Friedrichs block

[Read the full proof](../../proof-notes/2026-12-01/open-systems/adaptive-generalized-alternating-projections-can-lose-the-friedrichs-block-2f192e91-7b5.md)

**Independently checked answer**

## Original problem

Let U,V be linear subspaces of R^n, let theta_1 <= ... <= theta_p (p=min{dim U,dim V}) be their principal angles, assume s=dim(U cap V)<p, and set theta_F=theta_{s+1}. For P_C the orthogonal projection onto C, write P_C^a=(1-a)I+aP_C. Starting from x^0 in U+V and alpha^0 in (0,2), define, for every k>=0, y^k=P_V^{alpha^k}x^k, x^{k+1}=P_U^{alpha^k}y^k, cos(hat theta^k)=|<x^k-y^k,x^{k+1}-y^k>|/(||x^k-y^k|| ||x^{k+1}-y^k||), with hat theta^k=pi/2 if either denominator factor is zero, and alpha^{k+1}=2/(1+sin(hat theta^k)). Does this adaptive iteration, for every such x^0, asymptotically concentrate in the direct sum of the principal-angle invariant subspaces corresponding to theta_F and satisfy hat theta^k -> theta_F?

[Section 5, Adaptive generalized alternating projections](https://arxiv.org/abs/1703.10547v1)

## Result

Fält–Giselsson, [*Optimal Convergence Rates for Generalized Alternating Projections*, arXiv:1703.10547v1, §5 Algorithm 1 and the paragraph following it](https://arxiv.org/html/1703.10547#S5). The estimate need not converge to the Friedrichs angle from the stated class $x^0\in U+V$, even with a nonzero initial component in the Friedrichs plane and with both half-step residuals nonzero at every iteration.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
