# The positive-radius ball metric determines the completed ultrametric space

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-positive-radius-ball-metric-determines-the-completed-ultrametric-space-c60e7ff4-f81.md)

**Independently checked answer**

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

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
