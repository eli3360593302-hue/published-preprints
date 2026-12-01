# No uniform feedback stabilization for the boundary heat-to-wave cascade

[Read the full proof](../../proof-notes/2026-12-01/open-systems/no-uniform-feedback-stabilization-for-the-boundary-heat-to-wave-cascade-5cbe2359-816.md)

**Independently checked answer**

## Original problem

Consider, for t>0 and 0<x<1, the cascade system z_t=z_xx, z_x(t,0)=0, z_x(t,1)=u(t), w_tt=w_xx, w_x(t,0)=z(t,0), and w(t,1)=0, with state (z,w,w_t) in X=L^2(0,1) x H^1_(1)(0,1) x L^2(0,1), where H^1_(1)(0,1)={f in H^1(0,1): f(1)=0}. Is it true that no possibly unbounded state feedback K:D(K) subset X -> C for the boundary control u(t)=K(z(t),w(t),w_t(t)), whose closed-loop system generates a C0-semigroup (T_K(t))_{t>=0} on X, can yield uniform exponential stability; namely, that there do not exist K, c>0, and lambda>0 such that for every Z^0 in X and every t>0, ||T_K(t)Z^0||_X <= c e^{-lambda t}||Z^0||_X?

[Section 1.3, Stabilization](https://arxiv.org/abs/2603.09829v1)

## Result

Davron–Lissy–Marx Eq. (1), over their complex state space, for every feedback allowed by Definition 3.12. The resulting semigroup has norm at least one in the energy norm at every fixed positive time. No admissibility of the closed-loop feedback or of its output is required.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
