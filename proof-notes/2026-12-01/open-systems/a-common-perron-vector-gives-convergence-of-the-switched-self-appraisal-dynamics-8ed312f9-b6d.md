# A common Perron vector gives convergence of the switched self-appraisal dynamics

[Research question card](../../../problems/open-systems/a-common-perron-vector-gives-convergence-of-the-switched-self-appraisal-dynamics-8ed312f9-b6d.md)

## Original problem

Let n >= 3, V={1,...,n}, and Delta_n={x in R^n: x_i >= 0 for every i in V and sum_{i=1}^n x_i=1}. For switching times 0=t_0<t_1<..., let C(t)=C(t_k) for t in [t_k,t_{k+1}), where every C(t_k)=[c_ij(t_k)] is a nonnegative row-stochastic n-by-n matrix with zero diagonal, and let x(t) solve dot{x}(t)=-(I-diag(x(t)))x(t)+C(t_k)^T(I-diag(x(t)))x(t) on t in [t_k,t_{k+1}). Assume that there is an integer B >= 1 such that, for every integer l >= 0, the union of the directed graphs associated with C(t_l),...,C(t_{l+B-1}) is strongly connected, and that there are constants 0 < underline{tau}_D <= bar{tau}_D such that underline{tau}_D <= t_{k+1}-t_k <= bar{tau}_D for every k >= 0. If there exists one vector p such that p^T C(t_k)=p^T for every k >= 0, must every trajectory of this system with initial condition x(0) in Delta_n converge as t tends to infinity?

[Section VI, Discussions](https://arxiv.org/abs/1703.05444v1)

## Result

Xia–Liu–Başar–Sun [arXiv:1703.05444v1, §VI and system (6)](https://arxiv.org/pdf/1703.05444v1#page=8). Every trajectory from the full simplex converges under the stated common-left-eigenvector hypothesis and Assumptions 2 and 3. The theorem also allows measurable switching when a common strictly positive stationary vector is given directly.

## Proof and verification

Author proof by the Sol High co-research seat. Independent review pending.

**Scope.** Xia–Liu–Başar–Sun [arXiv:1703.05444v1, §VI and system (6)](https://arxiv.org/pdf/1703.05444v1#page=8). Every trajectory from the full simplex converges under the stated common-left-eigenvector hypothesis and Assumptions 2 and 3. The theorem also allows measurable switching when a common strictly positive stationary vector is given directly.

## 1. Shared dissipation

Write $u(x)=x(1-x)$ and let $C(t)$ be the source's row-stochastic zero-diagonal interaction matrix. The dynamics in its simplex $\Delta_n$ are
$$
 \dot x_i=\sum_j c_{ji}(t)u(x_j)-u(x_i).
$$
The vector field preserves total mass and points inward when $x_i=0$. This gives global forward solutions in the simplex, including boundary initial data.

The common nonzero left eigenvector from the conjecture is stationary for the average of the first $B$ matrices. That average is irreducible by Assumption 2, so the eigenvector can be normalized to a strictly positive probability vector $p$. Define
$$
 q_{ij}(t)=p_i c_{ij}(t),\quad
 z_i(x)=\frac{u(x_i)}{p_i},\quad
 F(x)=\sum_i\frac{x_i^2/2-x_i^3/3}{p_i}.
$$
The row sum and column sum of $q$ at $i$ are both $p_i$. Thus
$$
 \dot x_i=\sum_j q_{ji}z_j-\sum_j q_{ij}z_i,
 \qquad
 -\frac{d}{dt} F(x(t))=\frac12\sum_{i,j}q_{ij}(t)
              (z_i(x(t))-z_j(x(t)))^2 \quad\text{a.e.}
 \tag{1}
$$
In particular $F(x(t))\downarrow F_\infty$ and the total remaining dissipation after time $t_0$ is $F(x(t_0))-F_\infty$. Let $Z=\max_{i,x\in\Delta_n}z_i(x)<\infty$.

## 2. The local minimum on a fixed mass fibre

Let $x^*$ be a nonvertex accumulation point. Partition its indices into groups $G$ on which $z_i(x^*)$ is constant, with different values on distinct groups. On the affine fibre fixing each group mass to its value at $x^*$, the gradient of $F$ at $x^*$ is zero along the tangent, since the coordinate derivatives equal $z_i(x^*)$.

We check positive definiteness of the Hessian on that tangent except in one special case. Singletons have no tangent directions. In a group with all $x_i^*<1/2$, all diagonal Hessian entries $(1-2x_i^*)/p_i$ are strictly positive. A single entry $x_i^*=1/2$ gives a zero coefficient, but the others are positive and tangent vectors sum to zero within the group. Two zero coefficients are possible only when exactly two coordinates of $x^*$ equal $1/2$ and they are in the same group.

For a group with $x_i^*>1/2$, write $s_0=1-x_i^*\in(0,1/2)$. Since $x^*$ is a nonvertex, the common value $z_G$ is positive for that group. For the other entries of the group, set $a_j=(1-2x_j^*)/p_j>0$ and set $b=(2x_i^*-1)/p_i>0$. Then
$$
 \sum_{j\in G\setminus\{i\}}\frac1{a_j}
 =\frac1{z_G}\sum_{j\in G\setminus\{i\}}
      \frac{x_j^*(1-x_j^*)}{1-2x_j^*}
 \ \le\ \frac1{z_G}\frac{s_0(1-s_0)}{1-2s_0}=\frac1b.
 \tag{2}
$$
Indeed $g(s)=s(1-s)/(1-2s)$ is increasing on $[0,1/2)$, and $g(s)/s=(1-s)/(1-2s)$ is strictly increasing on $(0,1/2)$, so $g$ is strictly superadditive on positive arguments with sum below $1/2$. Group mass gives $\sum_{j\ne i,\,j\in G} x_j^*\le s_0$. Equality in (2) requires exactly one other positive coordinate in $G$, of size $s_0$, with no mass outside the pair. These two coordinates have the same value of $u$ and of $z$, so $p_i=p_j$. If (2) is strict, on the group tangent
$$
 b v_i^2=b\Big(\sum_{j\ne i,\,j\in G} v_j\Big)^2
   \le b\Big(\sum_{j\ne i,\,j\in G}\frac1{a_j}\Big)
             \sum_{j\ne i,\,j\in G}a_jv_j^2,
$$
which proves strict positivity of the Hessian quadratic form there for nonzero $v$. The zero-Hessian case of two coordinates equal to $1/2$ in one group also has $p_i=p_j$.

Consequently $x^*$ is a strict local minimum on the fibre unless its support is a pair $i,j$ with $p_i=p_j$. This conclusion includes groups of zeros. The zero group at a nonvertex can contain only $x_i^*=0$, and its Hessian entries are all positive.

## 3. Trapping a regular accumulation point

Take a ball of sufficiently small radius $\varepsilon$ around a regular $x^*$. Throughout the ball, including its boundary, any two indices in distinct groups have $|z_i-z_j|\ge d>0$, by continuity and the finite number of distinct group values. With only one group, there is no cross-group flow and the subsequent mass estimate holds with zero change. For any time interval staying in the ball, (1) implies
$$
 \int_{t_0}^{t_1}\sum_{i,j:\, G(i)\ne G(j)}q_{ij}(t)\,dt
 \ \le\ \frac{2}{d^2}\bigl(F(x(t_0))-F_\infty\bigr).
 \tag{3}
$$
The absolute change in any group mass is at most $Z$ times this integral, since the internal terms cancel.

On the intersection of the $\varepsilon$-sphere with the exact mass fibre and the simplex, strict local minimality gives a uniform positive gap above $F(x^*)$, whenever that intersection is nonempty. Compactness gives numbers $\eta,\kappa>0$ such that every point of the sphere whose group masses differ from their target values by at most $\eta$ has $F\ge F(x^*)+\kappa$. If there are no points on the exact fibre's sphere, compactness ensures that the approximate set itself is empty for small $\eta$.

Select a sufficiently late time $t_0$ in an accumulating sequence converging to $x^*$. Thus $x(t_0)$ is inside the ball with its group masses within $\eta/2$ of the target, and $F(x(t_0))$ differs from $F_\infty=F(x^*)$ by an arbitrarily small amount. A first exit would be at a boundary point with mass errors at most $\eta$, by (3), but its value of $F$ is at most $F(x(t_0))<F(x^*)+\kappa$. This is impossible. Arbitrarily small balls give convergence to $x^*$.

## 4. Trapping the exceptional two-coordinate edge

Suppose $x^*$ has exactly two positive coordinates $i,j$, with $p_i=p_j=P$. Write $s=x_i+x_j$ and $\delta=x_i-x_j$. Choose $0<\varepsilon<\min(x_i^*,x_j^*)/4$, and then choose $\eta>0$ so small that $z_k$ for $k\notin\{i,j\}$ is at most half the lower bound on $z_i,z_j$ throughout the tube
$$
 \mathcal T=\{x\in\Delta_n:\ \min(x_i,x_j)>\varepsilon,\quad 1-s<\eta\}.
$$
This is possible since $x_i,x_j\in[\varepsilon,1-\varepsilon]$ on its closure, while for $k$ outside the pair one has $x_k\le\eta$. Let $W(t)$ be the sum of the $q_{ab}(t)$ across this pair and its complement, in both directions. On a time interval in the closed tube, (3) applies to $\int W$ with a fixed positive gap $d$.

The mass identity gives $|\dot s|\le ZW$. Balance at $i$ gives $|q_{ji}-q_{ij}|\le W$. Subtracting the two coordinate equations gives
$$
 \dot\delta=-2 q_{ij}(t)(1-s)\delta/P+R(t),\qquad
 |R(t)|\le 3 ZW(t).
 \tag{4}
$$
In fact, the internal terms in this subtraction are $2(q_{ji}z_j-q_{ij}z_i)$. Replacing $q_{ji}$ by $q_{ij}$ costs at most $2ZW$, while the sum of the absolute external terms is bounded by $ZW$. The remaining expression is $2q_{ij}(z_j-z_i)=-2q_{ij}(1-s)\delta/P$.

Choose $t_0$ late along the sequence tending to $x^*$, with $1-s(t_0)<\eta/2$, $\min(x_i(t_0),x_j(t_0))>2\varepsilon$, and total future dissipation small enough that $Z\int W<\min(\eta/2,\varepsilon/2)$ on every interval starting at $t_0$ and remaining in the tube. The coefficient of damping in (4) is nonnegative, so $|\delta(t)|\le|\delta(t_0)|+3 Z\int W$. Therefore
$$
 \min(x_i(t),x_j(t))
 =\tfrac12(s(t)-|\delta(t)|)
 \ \ge\ \min(x_i(t_0),x_j(t_0))-2Z\int W,
$$
and $1-s(t)\le 1-s(t_0)+Z\int W$. Both inequalities preclude a first exit. Hence $\int_{t_0}^\infty W<\infty$, $s(t)$ has a limit, and the accumulating sequence forces that limit to be $1$. All other coordinates tend to zero. In (4), write $\dot\delta=-a(t)\delta+R(t)$. If $\int a<\infty$, then $\dot\delta\in L^1$ and $\delta$ has a limit. If $\int a=\infty$, variation of constants gives $\delta\to0$, splitting the integral of $R\in L^1$ into a term on a fixed finite interval and its arbitrarily small tail. Thus the pair has a limit.

## 5. Completion and precise effect of weak edges

If a nonvertex accumulation point exists, Sections 3–4 prove convergence. Otherwise the omega-limit set is a nonempty connected subset of the finite vertex set and is a singleton. Indeed, the closures of continuous trajectory tails are nested nonempty compact connected subsets of the simplex. Thus every trajectory converges. The proof after obtaining $p>0$ uses only measurable row-stochastic $C(t)$ and the common $p$, and places no uniform positive lower bound on a nonzero $c_{ij}$.

Equation (1) also implies that any edge with infinite cumulative $q_{ij}$ connects coordinates with equal limiting $z_i$. This differs from equality across all edges appearing indefinitely. For example, on four vertices take $p$ uniform, the pair-swap permutation $C_0$ on $(1,2)$ and $(3,4)$, and the cross-pair swap $C_1$ on $(1,3)$ and $(2,4)$. Let $C(t)=(1-\varepsilon_k)C_0+\varepsilon_k C_1$ on $[k,k+1)$ with $\varepsilon_k=2^{-k-5}$. Every graph is strongly connected and satisfies Assumptions 2 and 3. The mass of the first pair changes by at most $\sum_{k\ge0}\varepsilon_k=1/16$ over the whole history, because its mass derivative equals $\varepsilon_k[u(x_3)+u(x_4)-u(x_1)-u(x_2)]$ and the bracket has absolute value at most one. An initial mass $4/5$ for the first pair therefore cannot yield the uniform limit.

## 6. Same-source and reusable step

The source's Assumption 1 combines double stochasticity and a uniform positive edge-weight floor. Its numerical example and conjecture in §VI replace it by a common left eigenvector, retaining Assumptions 2 and 3. The proof here covers their arbitrary small positive weights and permits nonuniform limiting profiles even with a connected support at every time. Same-source author and citation searches identified analyses of the discrete original model, including [1703.04901](https://arxiv.org/abs/1703.04901) and [1705.09756](https://arxiv.org/abs/1705.09756), which use different update equations. No directly matching continuous modified-model convergence proof was located.

The transport step in (3) is reusable for a gradient-storage system with balanced weights. A gap between the observable levels converts remaining dissipation into a total-variation budget for cluster masses up to first exit. The local minimum and the damping argument then return that budget to convergence of the original state, despite arbitrarily weak instantaneous edges.
