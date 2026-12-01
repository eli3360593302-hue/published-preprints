# Regeneration tails for degree multiples of three, and exact short tests

**Partial progress**

## Original problem

Compare the number R of edges traversed exactly once by a length-n simple random walk on a tree of minimum degree 3 with that on the 3-regular tree. (A.1) asks P(R≥1) at least the regular-tree value. (A.2) proposes the corresponding stronger comparison of regeneration counts, recorded in stochastic-order form.

Fixed finite discrete time n and fixed starting vertices. Simple symmetric walk and locally finite trees; compare the endpoint-dependent count from each entire path.

[László Márton Tóth (2023), Conjecture A.1 in Imre Péter Tóth, Appendix A.1, p. 12, equations (A.1)–(A.2)](https://arxiv.org/abs/2501.05758)

## Result

**Other unconditional comparisons.** Let $D$ be the endpoint distance from the start. On a tree each edge on the endpoint geodesic is used an odd number of times, and every other edge an even number. Consequently $R\le D$ and $n\ge R+3(D-R)$, giving the deterministic bound $R\ge(3D-n)/2$. Coupling radial distances by a common uniform variable at each step yields $D_T(t)\ge D_3(t)$ at all times: at a common positive distance the inward lean of $T$ is $1/\deg(v)\le1/3$, at a common zero both step out, and at unequal distances the even gap of at least two cannot be reversed by steps of length one. This only compares the lower proxy $(3D_T-n)/2$ to $(3D_3-n)/2$; it does not compare it with the actual $R_3$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
