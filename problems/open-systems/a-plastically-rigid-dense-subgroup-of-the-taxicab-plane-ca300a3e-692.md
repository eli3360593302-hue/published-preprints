# A plastically rigid dense subgroup of the taxicab plane

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-plastically-rigid-dense-subgroup-of-the-taxicab-plane-ca300a3e-692.md)

**Independently checked answer**

## Original problem

Theorem 3 guarantees a dense plastic subgroup of (R²,||(x,y)||₂=sqrt(x²+y²)); does there exist an additive subgroup H of R² that is dense in (R²,||(x,y)||₁=|x|+|y|) and is plastic for the restricted ℓ₁ metric, meaning that every bijection f:H→H satisfying ||f(u)-f(v)||₁≤||u-v||₁ for all u,v∈H also satisfies ||f(u)-f(v)||₁=||u-v||₁ for all u,v∈H?

[Section 8](https://arxiv.org/abs/2510.10537)

## Result

Now take a nonexpansive bijection $f:H\to H$. It extends by density and completeness to a nonexpansive $F:E\to E$, which occurs at stage $\alpha$. The diagonalization cannot have added the witness $x,F(x)$, so $|D_\alpha|<\mathfrak c$. Fix the corresponding $A$ at that stage. Every closed fiber of $F$ is countable, since otherwise it contains a Cantor set and hence two disjoint Cantor sets. Both would meet $H$, contrary to injectivity on $H$. Thus $F^{-1}(A)$ has cardinal $<\mathfrak c$. For a fixed $a\in A$ and integer $|n|\ge2$, the equation $F(x)=a+nx$ has at most one solution by nonexpansion. Consequently

$$
B=\{x: F(x)\notin (A+x)\cup(A-x)\}
 \quad\text{satisfies}\quad |B|<\mathfrak c.
$$

Only a finite sum of cardinal bounds $\max(\aleph_0,|A|,|D_\alpha|)<\mathfrak c$ is used.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
