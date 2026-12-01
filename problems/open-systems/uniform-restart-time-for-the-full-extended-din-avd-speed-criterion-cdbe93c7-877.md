# Uniform restart time for the full extended DIN–AVD speed criterion

[Read the full proof](../../proof-notes/2026-12-01/open-systems/uniform-restart-time-for-the-full-extended-din-avd-speed-criterion-cdbe93c7-877.md)

**Independently checked answer**

## Original problem

For every fixed α,β>0, μ,L>0 and extended-speed parameter λ∈[0,1] with 2αλ>1, is the restart time T^λ(z)=inf{t>0: v·v′+(λα/t)||v||²≤0} uniformly bounded across all n, C² μ-strongly convex L-smooth potentials and nonstationary lazy initial states z, for the original DIN-AVD ODE with exact Hessian damping?

Same finite-dimensional C² class, β>0 as in Proposition 2, all legal λ≤1 including λ=1; no replacement by β=0 or by genuine objective directional restart.

[§5 Remark 1 and §8 first open question (NOT sharp Q #23383)](https://arxiv.org/abs/2506.11267v3)

## Result

Choose a fixed $h>0$ below the paper's $\tau_2$, e.g. $h=\tau_2/2$, where $H(\tau_2)=1/2$ for its $H(t)=1-\beta Lt/(\alpha+2)-Lt^2/[2(\alpha+3)]$. Put $r=x-x_*, B(t)=\alpha I/t+\beta\nabla^2\phi(x(t))$, $M=\alpha/h+\beta L$. At $t\ge h$, $\beta\mu I\le B(t)\le MI$. For every time, the mechanical energy $E=\phi(x)-\phi(x_*)+\|v\|^2/2$ satisfies $E'=-\langle v,Bv\rangle\le0$ and extends continuously to $E(0)=\phi(z)-\phi(x_*)$. Let

$$
\delta=\min\!\left(\sqrt{\mu}/2,\frac{\beta\mu}{2(1+M^2/(2\mu))}\right),\qquad
\kappa=\frac23\min(\beta\mu,\delta\mu/L),\qquad
W=E+\delta\langle r,v\rangle.
$$

The strong-convexity energy bound gives $|\langle r,v\rangle|\le E/\sqrt\mu$, hence $E/2\le W\le3E/2$. Differentiate for $t\ge h$, use $\langle r,\nabla\phi(x)\rangle\ge\mu\|r\|^2$, and apply $M\|r\|\|v\|\le\mu\|r\|^2/2+M^2\|v\|^2/(2\mu)$. This yields

$$
W'\le-(\beta\mu/2)\|v\|^2-(\delta\mu/2)\|r\|^2\le-\kappa W,
$$

where the last step uses $E\le L\|r\|^2/2+\|v\|^2/2$. Therefore

$$
\|v(t)\|^2\le6E(0)e^{-\kappa(t-h)}
\le(3/\mu)\|\nabla\phi(z)\|^2 e^{-\kappa(t-h)}.
$$

The last step is the original strong-convexity PL bound. No directionwise commutation or differentiability of the Hessian is used.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
