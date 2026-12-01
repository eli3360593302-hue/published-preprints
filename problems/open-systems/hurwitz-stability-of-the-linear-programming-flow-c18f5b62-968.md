# Hurwitz stability of the linear-programming flow

[Read the full proof](../../proof-notes/2026-12-01/open-systems/hurwitz-stability-of-the-linear-programming-flow-c18f5b62-968.md)

**Independently checked answer**

## Original problem

Let n,m >= 1, c in R^n, A in R^{m x n}, b in R^m, and gamma > 0. For the linear program min_{x in R^n} c^T x subject to Ax <= b, consider the continuous-time augmented primal-dual system on (x,lambda) in R^n x R^m, dot{x} = -c - gamma^{-1} A^T ReLU(Ax + gamma lambda - b) and dot{lambda} = -gamma lambda + ReLU(Ax + gamma lambda - b), where ReLU is applied componentwise as ReLU(v)_i = max{v_i,0}; assume the associated unconstrained formulation admits a unique equilibrium (x⋆,lambda⋆). Is the LP optimizer uniquely equal to x⋆ if and only if the Jacobian D F_LP(x⋆,lambda⋆) of this vector field is Hurwitz, i.e. every eigenvalue has strictly negative real part?

[Section V, Conjecture V.4](https://arxiv.org/abs/2403.07572v2)

## Result

Every m,n≥1, A,b,c real of the source sizes, γ>0, and any finite equilibrium of (41). The ordinary Jacobian exists and is Hurwitz if and only if the full equilibrium pair is unique. At a differentiability point the criterion is that the active-row matrix be square and invertible. This implies the positive answer under the inherited uniqueness-of-pair reading, and gives a smooth counterexample under uniqueness-of-primal alone.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
