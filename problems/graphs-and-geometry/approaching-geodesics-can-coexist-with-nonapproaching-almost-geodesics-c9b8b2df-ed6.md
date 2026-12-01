# Approaching geodesics can coexist with nonapproaching almost-geodesics

**Independently checked answer**

## Original problem

In a proper geodesic Gromov hyperbolic metric space with approaching geodesics, if γ is a ray and σ a same-parameter bounded-distance almost-geodesic, does dist(σ(t),im γ)→0?

The exact almost-geodesic is eventually 1-Lipschitz with additive lower defect at most ε for all large t1,t2 for every ε>0. The approaching-geodesics property concerns genuine rays. Same-parameter bounded-distance hypothesis is part of Q5.

[Arosio–Fiacchi Q5, Def.4.13, §4; journal DOI 10.1007/s40574-024-00442-7](https://arxiv.org/abs/2501.05876v1)

## Result

**Almost-geodesic and failure of the conclusion.** Let $\sigma$ follow the long edge of every cell in order, at unit speed from $v_0$. Let $s_N=\sum_{j<N}(1+\varepsilon_j)$ be its hitting time at $v_N$. For $t\ge s_N$ the arclength lost under projection from time $s_N$ to time $t$ is at most $\sum_{j\ge N}\varepsilon_j$. More precisely, the function $t-\pi(\sigma(t))$ is nondecreasing and acquires increment exactly $\varepsilon_j$ in cell $j$. For all $t_2\ge t_1\ge s_N$, then,

$$
(t_2-t_1)-\sum_{j\ge N}\varepsilon_j
 \le \pi(\sigma(t_2))-\pi(\sigma(t_1))
 \le d(\sigma(t_2),\sigma(t_1))
 \le t_2-t_1.
$$

The summable tail tends to zero. The upper bound uses the actual intervening subpath. This proves the exact all-late-parameters definition. Also $|t-\pi(\sigma(t))|\le\sum_j\varepsilon_j=1/2$, hence

$$
d(\sigma(t),\gamma(t))\le d(\sigma(t),\gamma(\pi(\sigma(t))))+|t-\pi(\sigma(t))|\le2.
$$

The strict bound holds with $M=3$. At the midpoint of the long edge in cell $j$, any path to the image of $\gamma$ must leave that open edge through a cut vertex at distance $(1+\varepsilon_j)/2$ by arclength. The endpoints lie on $\gamma$, so this is the exact point-to-image distance. These midpoints occur at times tending to infinity and their distances tend to $1/2$. At time $s_j$ the distance is zero. In particular the proposed limit fails.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
