# The positive-radius ball metric determines the completed ultrametric space

[Research question card](../../../problems/open-systems/the-positive-radius-ball-metric-determines-the-completed-ultrametric-space-c60e7ff4-f81.md)

## Original problem

For every pair of ultrametric spaces (X,d) and (Y,rho), let (X-tilde,d-tilde) and (Y-tilde,rho-tilde) be their metric completions. For c in X and r>0 write Bbar_r(c)={x in X:d(c,x)<=r}, let Bbar_X^0 be the set of all such closed balls of strictly positive radius, and equip it with the Hausdorff metric d_H(A,B)=max{sup_{a in A} inf_{b in B} d(a,b), sup_{b in B} inf_{a in A} d(a,b)}; define Bbar_Y^0 and rho_H analogously. Are (X-tilde,d-tilde) and (Y-tilde,rho-tilde) isometric if and only if (Bbar_X^0,d_H) and (Bbar_Y^0,rho_H) are isometric?

[Section 6](https://arxiv.org/abs/2509.00205)

## Result

For a space $X$, write $\mathcal B(X)$ for the full closed-ball space, including radius zero, and $\mathcal B^+(X)$ for the subspace of subsets representable by a ball of strictly positive radius. In particular, $\{x\}\in\mathcal B^+(X)$ precisely when $x$ is isolated in $X$. As recalled in the source's Proposition 4.4, if $A,B$ are distinct closed balls, then
$$
D(A,B):=d_H(A,B)=\operatorname{diam}(A\cup B).
\tag{1}
$$
For completeness, intersecting balls are nested; if $A\subsetneq B$ and $A=\bar B_r(a)$, at least one point of $B$ is at distance greater than $r$ from $a$. For every $b\in B\setminus A$ the distance $d(b,x)=d(b,a)$ is constant as $x$ ranges over $A$. The supremum of these distances is $\sup_{b\in B}d(b,a)=\operatorname{diam}B$, giving (1). If $A$ and $B$ are disjoint, every cross-distance is the same and exceeds their specified radii, again giving (1). These facts also show that proper inclusion of closed balls strictly increases diameter. Any nonempty ball has every point as a center and can be represented at radius equal to its diameter.

## Proof and verification

Original question: Dovgoshey, [Hausdorff distance between ultrametric balls, arXiv:2509.00205v1](https://arxiv.org/html/2509.00205v1#S6), Conjecture 6.2. Are the completions of two ultrametric spaces isometric if and only if their spaces of closed balls of positive radius, with Hausdorff distance, are isometric?

**Scope.** All ultrametric spaces. The proof permits unbounded and nonseparable spaces, singleton balls represented by positive radii, and closed balls whose diameter is a nonattained supremum. A ball has a center in the space and finite radius.

## 1. Ball metrics and completion

For a space $X$, write $\mathcal B(X)$ for the full closed-ball space, including radius zero, and $\mathcal B^+(X)$ for the subspace of subsets representable by a ball of strictly positive radius. In particular, $\{x\}\in\mathcal B^+(X)$ precisely when $x$ is isolated in $X$. As recalled in the source's Proposition 4.4, if $A,B$ are distinct closed balls, then
$$
D(A,B):=d_H(A,B)=\operatorname{diam}(A\cup B).
\tag{1}
$$
For completeness, intersecting balls are nested; if $A\subsetneq B$ and $A=\bar B_r(a)$, at least one point of $B$ is at distance greater than $r$ from $a$. For every $b\in B\setminus A$ the distance $d(b,x)=d(b,a)$ is constant as $x$ ranges over $A$. The supremum of these distances is $\sup_{b\in B}d(b,a)=\operatorname{diam}B$, giving (1). If $A$ and $B$ are disjoint, every cross-distance is the same and exceeds their specified radii, again giving (1). These facts also show that proper inclusion of closed balls strictly increases diameter. Any nonempty ball has every point as a center and can be represented at radius equal to its diameter.

An isometric dense inclusion $X\subset\widehat X$ into the completion yields closure of sets as an isometric embedding $\mathcal B(X)\to\mathcal B(\widehat X)$. For a positive radius $r$, the ball of radius $r$ with a specified center is both closed and open. Thus $\overline{\bar B^{X}_{r}(x)}=\bar B^{\widehat X}_{r}(x)$, and any positive-radius ball in $\widehat X$ meets $X$ and can be recentered there. For radius zero, closure maps a singleton to the same singleton. Hausdorff distance is unchanged by closure because the infimum distances to a dense subset and its closure agree, and the supremum of the resulting continuous distance function over a set and its closure agrees. In particular the embedding maps $\mathcal B^+(X)$ bijectively onto $\mathcal B^+(\widehat X)$. An isolated singleton in the completion already belongs to $X$ by density.

The positive-radius subspace is dense in the full ball space of every ultrametric space. Indeed, the only points possibly missing are singletons, and $\bar B_{1/n}(x)$ approaches $\{x\}$ in Hausdorff distance at most $1/n$. The source's Theorem 5.10 states that when $\widehat X$ is complete, $\mathcal B(\widehat X)$ is complete. Hence the completion of $\mathcal B^+(X)$ is canonically $\mathcal B(\widehat X)$. This also verifies the closure/density bridge for the full ball space itself. Therefore a completion isometry of the base spaces gives a positive-radius ball isometry, and a positive-radius ball isometry gives an isometry of their completed full ball spaces.

## 2. Base-space cancellation for arbitrary full ball spaces

We now prove that an arbitrary isometry $F:\mathcal B(X)\to\mathcal B(Y)$ can be followed by a ball-space isometry so that its restriction to the singleton balls is an isometry $X\to Y$. Here $X,Y$ need not themselves be complete.

For $A\in\mathcal B(X)$ define $K_A=\{B\in\mathcal B(X):B\subseteq A\}$. If $A$ is nonsingleton, then $K_A$ is a nonsingleton closed ball of $\mathcal B(X)$, centered at $A$ with radius and diameter both equal to $\operatorname{diam} A$. Indeed, (1) gives this description and gives distance $\operatorname{diam} A$ from $A$ to every other member of $K_A$. Conversely, take a nonsingleton closed ball $K$ of $\mathcal B(X)$, center $B_0$, and write $r=\operatorname{diam}_{D} K>0$. It is represented at radius $r$. Choosing any other member and using (1) shows $\operatorname{diam}B_0\le r$. Take $x\in B_0$ and put $A=\bar B_r^X(x)$. For $B\ne B_0$, equation (1) gives $D(B,B_0)\le r$ precisely when all points in $B$ lie within distance $r$ of $x$, since $B_0\subseteq A$ and the ultrametric inequality bounds every pair in the union. The equivalence holds also for $B=B_0$. Thus $K=K_A$. The underlying $A$ is unique, since $K_A$ contains exactly the singleton balls of the points of $A$, as well as larger subballs. It is nonsingleton since $K_A=K$ is. This is a bijection between nonsingleton closed balls of the base and nonsingleton closed balls of the ball space.

For any nonsingleton closed ball $K$ in a ball space, define its intrinsic set
$$
S_K=\{u\in K:\ D(u,v)=\operatorname{diam}_{D}K
       \ \text{for every }v\in K\setminus\{u\}\}.
\tag{2}
$$
For $K=K_A$ the point $A$ belongs to $S_K$. Any two different points of $S_K$ have the same distance to every third point of the entire ball space. For points in $K$ this is (2). For points outside $K$ it follows from the ultrametric inequality and the representation of $K$ at radius $\operatorname{diam}K$. Moreover the sets $S_K$ are pairwise disjoint for different nonsingleton $K$: if the balls intersect one must be properly contained in the other, and a point in the smaller one has another point at distance at most the strictly smaller diameter.

The isometry $F$ sends each $K_A$ to a unique $K_{A'}$. It sends $A$ into $S_{K_{A'}}$, which also contains $A'$. In $\mathcal B(Y)$, for each such $K_{A'}$, exchange $F(A)$ and $A'$ if they differ. These exchanges have disjoint supports and define a single isometry $P$. To check the assertion even for infinitely many exchanges, a pair of points in one exchange class preserves its mutual distance, and for two points in separate classes one can move the first and then the second without changing the distance, by the third-point property above. The composition $P F$ sends all nonsingleton closed balls of $X$ bijectively to those of $Y$, since the assignment $K_A\mapsto F(K_A)$ is bijective on the nonsingleton closed balls. Hence it sends all singleton balls bijectively to singleton balls. Distances between these are just the distances of their underlying points. This gives the claimed base-space isometry.

Apply the cancellation argument to $\mathcal B(\widehat X)\cong\mathcal B(\widehat Y)$ obtained in §1. This proves the other implication of Conjecture 6.2. The empty-space convention, if used, gives an empty ball space exactly for the empty base and is immediate.

## 3. Prior scope

The source proves the Hausdorff distance formula and the completeness equivalence, and explicitly leaves Conjecture 6.2 in §6. Dovgoshey's earlier [finite ultrametric balls paper](https://arxiv.org/abs/1810.03128) uses the finite multipartite decomposition when the largest distance is attained. The point exchanges above work on every nontrivial closed ball of the hyperspace, with no largest-distance or descending-level assumption. The prior check on 1 December 2026 included exact source identifier, conjecture wording, author follow-ups, and GitHub/Lean terms. It found no source establishing both directions for arbitrary spaces; the finite result and the source's completeness theorem are explicit dependencies or antecedents. This proof does not require all individual ball-space isometries to be induced by base isometries; it constructs an explicit correction for an arbitrary one.
