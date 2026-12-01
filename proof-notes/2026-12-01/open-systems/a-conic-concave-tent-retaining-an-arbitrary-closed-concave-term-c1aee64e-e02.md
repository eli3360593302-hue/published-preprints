# A conic concave tent retaining an arbitrary closed concave term

[Research question card](../../../problems/open-systems/a-conic-concave-tent-retaining-an-arbitrary-closed-concave-term-c1aee64e-e02.md)

## Original problem

Let n,q >= 1, let h:R^n->R be closed, proper, and concave, let U subset R^q be nonempty, compact, and convex, let A in S^n, B in R^{q x n}, C in S^q, a in R^n, and c in R^q, and define f(x)=h(x)+x^T A x+2a^T x+max_{u in U}{2u^T Bx+u^T Cu+2c^T u}. For a set S, write GG(S)=cl conv{[1;y][1;y]^T:y in S}. Suppose X={x in R^n: L(xx^T,x)=b}, where L:S^n x R^n->R^m is linear, b in R^m, {X in S^n_+:L(X,0)=0}={0}, and let Ccal be closed and convex with S^{n+q+1}_+ superset Ccal superset GG(U x X). When h=0, the paper's conic tent is g(x)=sup{A bullet X+2a^T x+2B^T bullet Psi+C bullet Ubar+2c^T u : [[1,u^T,x^T],[u,Ubar,Psi^T],[x,Psi,X]] in Ccal, [[1,u^T],[u,Ubar]] in GG(U), L(X,x)=b}; it is proved to be the concave envelope of f over X when X is closed and Ccal=GG(U x X), and to satisfy g(x)<=g_c(x,lambda) for every x in R^n and every lambda in T, where g_c(x,lambda)=f(x)-lambda^T(L(xx^T,x)-b) and T={lambda in R^m:g_c(.,lambda) is concave}. Does there exist a suitably modified conic definition of a concave tent g_h for the full objective with arbitrary h as above such that, respectively, g_h is the concave envelope of f over X when X is closed and Ccal=GG(U x X), and g_h(x)<=g_c(x,lambda) for all x in R^n and all lambda in T?

[Section 6](https://arxiv.org/abs/2409.18451)

## Result

For every admissible compact convex $\mathcal U$, every original quadratic constraint map with the no-recession condition (10), every permitted $\mathcal C$, and every closed proper concave $h$, a single finite-dimensional conic lift gives both the exact concave envelope at the exact moment cone and comparison on all of $\mathbb R^n$ against every concave quadratic update. Extended values $h=-\infty$ are allowed. Properness of the resulting tent is assured if $\mathcal X$ contains a point where $h$ is finite.

## Proof and verification

Affirmative answer to Gabl, [arXiv:2409.18451v2 §6 Remark before §6.1](https://arxiv.org/html/2409.18451v2#S6), asking to extend Theorems 13 and 15 beyond $h=0$ after modifying the definition of the tent.

**Scope.** For every admissible compact convex $\mathcal U$, every original quadratic constraint map with the no-recession condition (10), every permitted $\mathcal C$, and every closed proper concave $h$, a single finite-dimensional conic lift gives both the exact concave envelope at the exact moment cone and comparison on all of $\mathbb R^n$ against every concave quadratic update. Extended values $h=-\infty$ are allowed. Properness of the resulting tent is assured if $\mathcal X$ contains a point where $h$ is finite.

Use $L$ for the linear equality map of the source and $d$ for its right side. As in Theorem 15 let
$$
 \mathcal X=\{z:L(zz^\top,z)=d\},\qquad
 \{S\succeq0:L(S,0)=0\}=\{0\}.
$$
(The construction only needs $L(zz^\top,z)=d$ on $\mathcal X$, as in Theorem 8 (9), for its exact-cone result.) For $u\in\mathcal U$ and $z\in\mathbb R^n$ write $M(u,z)=(1,u,z)(1,u,z)^\top$. Write $Q(M)$ for the linear function of its moments equal at such a matrix to all terms in the objective except $h$, before maximizing over $u$. Thus $f(z)=h(z)+\max_{u\in\mathcal U}Q(M(u,z))$. Set
$$
 \begin{split}
 E_{\mathcal C}&=\{(u,z):u\in\mathcal U,\ M(u,z)\in\mathcal C\},\\
 \mathscr H_{\mathcal C,h}&=
 \overline{\operatorname{conv}}
 \{(M(u,z),v):(u,z)\in E_{\mathcal C},\ v\in\mathbb R,\ v\le h(z)\}.
 \end{split}
\tag{1}
$$
Define $G_h(x)$ as the supremum of $Q(M)+v$ over $(M,v)\in\mathscr H_{\mathcal C,h}$ with $M_{z,0}=x$ and $L(M_{zz},x)=d$, using $-\infty$ for an empty fiber. Here $M_{zz}$ and $M_{z,0}$ are respectively the $z$-by-$z$ block and the $z$-part of the column of index $0$. This is a linear conic optimization problem over the closed conic hull of the generators in (1), with $M_{00}=1$. Its mass-one slice coincides with the displayed closed convex hull: approximating conic sums whose masses converge to one can be divided by their masses to produce convex combinations with the same limit. The parameter $\mathcal C$ still gives a monotone family of relaxations. No tractability of this nonlinear-generated cone is assumed.

## Concavity, closure and agreement on the original set

Convex mixing in (1) yields concavity of $G_h$. At mass one, Jensen on the atoms followed by upper semicontinuity gives $v\le h(x)$. Also $M\succeq0$ and the $u$ marginal belongs to $\mathcal G(\mathcal U)$ by closure and convexity. The admissible matrices are uniformly bounded. Otherwise $S=M_{zz}\succeq0$ must be unbounded since the $u$ block and $M_{00}$ are bounded, and off-diagonal entries of a PSD matrix are bounded by geometric means of diagonal entries. Divide along such a sequence by $\|S\|_F$, taking a subsequence. The estimate $\|x\|^2\le\operatorname{tr}S$ ensures $x/\|S\|_F\to0$, so the normalized $S$ would limit to a nonzero PSD matrix in the kernel of $L(\,\cdot\,,0)$. This contradicts (10). The same argument shows $\mathcal X$ is bounded, hence compact when closed.

For a convergent sequence of hypograph points $(x_j,t_j)$ with $t_j$ finite, choose matrices and hypograph heights with $Q(M_j)+v_j\ge t_j-1/j$. The matrices are bounded, and the heights are bounded above by $h(x_j)$ and below by boundedness of the linear $Q$ and $t_j$. Pass to a convergent subsequence of $(M_j,v_j)$ in (1) to establish closedness of the projected hypograph. In particular, no positive infinite tent value is possible; on any bounded input set a proper upper semicontinuous $h$ is bounded above as long as the set's closure is compact. When a finite supremum occurs it is attained by the same boundedness/closure argument.

If $x\in\mathcal X$, then $S-xx^\top\succeq0$ by the Schur complement and $L(S-xx^\top,0)=0$, hence $S=xx^\top$. The full centered PSD moment matrix has zero $z$ covariance, so the $z$–$u$ covariance is zero as well. For example, every vector supported on the zero covariance block has zero quadratic form and therefore lies in the kernel of that centered PSD matrix. Thus $Q(M)$ is an average of $Q(M(u,x))$ over a distribution on $\mathcal U$ realizing the $u$ marginal moments. This distribution exists by compactness of $\mathcal U$ and the marginal condition. With $v\le h(x)$ this gives $G_h(x)\le f(x)$. If $h(x)$ is finite, the reverse inequality uses the generator with $z=x$ and a maximizing $u$. If $h(x)=-\infty$, the upper inequality already gives equality. This proves the tent property.

## The exact moment cone gives the concave envelope

When $\mathcal C=\mathcal G(\mathcal U\times\mathcal X)$ and $\mathcal X$ is closed, the rank-one atoms in $\mathcal C$ are exactly the matrices $M(u,z)$ with $(u,z)\in\mathcal U\times\mathcal X$. Indeed, by compactness and finite-dimensional Carathéodory, every matrix in $\mathcal C$ has a finite normalized convex decomposition there. A rank-one PSD sum forces all nonzero summands to lie in the same range, and the fixed first coordinate one then makes all atoms coincide. Thus $E_{\mathcal C}=\mathcal U\times\mathcal X$ and the moment equality is automatic.

The ordinary concave envelope of $f$ on $\mathcal X$ is the supremum of averages of $f$ at finite weighted families in $\mathcal X$ with mean $x$, and is $-\infty$ outside their convex hull. This supremum is concave by mixing and is bounded above by each concave majorant by Jensen. Each such average with finite value is realized in the construction by choosing a maximizing $u$ for each atom. Conversely, the linear image $(x,Q(M)+v)$ of any feasible point in (1) belongs to the closure of the convex hull of the hypograph of $f$ restricted to $\mathcal X$. This convex hull is already closed. To see it, write each converging hypograph mixture with at most $n+2$ atoms by Carathéodory, and pass to limits of their weights and source points, using compactness. Scores are uniformly bounded above by upper semicontinuity on $\mathcal X$. For each atom with positive limiting weight, its score is bounded below by convergence of the total score and the uniform upper bound on the other scores. Its limit is at most $f$ of the limiting source point. Atoms with weight converging to zero contribute at most zero in the upper limit because of the upper bound on scores. The total limiting height is therefore at most the score of the positive-weight limiting mixture. Since the hypograph hull is downward closed at each feasible mean, the limiting point belongs to it. The same conclusion holds if the hull is empty. This proves exact equality with the concave envelope for the closed extended-valued $h$ permitted in the source.

## Every concave quadratic update bounds the same tent

For any multiplier $\lambda$ as in Theorem 15 put
$$
 c_\lambda(z)=f(z)-\lambda^\top[L(zz^\top,z)-d]
$$
and suppose $c_\lambda$ is concave. For each atom in (1),
$$
 Q(M(u,z))+v-\lambda^\top[L(zz^\top,z)-d]\le c_\lambda(z).
$$
For every finite mixture, Jensen gives the same bound with the common mean $\bar z$ on the right and the actual mixed moment matrix on the left. This is valid irrespective of whether that finite mixture already satisfies the moment equality. In the limit defining a feasible $(M,v)$, the linear residual tends to zero, and upper semicontinuity of $c_\lambda$ gives $Q(M)+v\le c_\lambda(x)$. Taking the supremum proves $G_h(x)\le c_\lambda(x)$ for every $x$ and every admissible $\lambda$.

The relaxation can genuinely vary with $\mathcal C$. For $\mathcal X=\{-1,1\}$, $L(S,x)=S$, $d=1$, $\mathcal U=\{0\}$, $Q=0$ and $h(z)=-|z|$, the exact cone gives $G_h(0)=-1$. Under $\mathcal C=\mathbb S_+$ a distribution of mass $1/(2R^2)$ at each of $\pm R$ and remaining mass at zero gives mean zero, required second moment one, and height $-1/R$. The relaxed value at zero is exactly zero by the upper bound from $h(0)$. Thus closing the nonlinear lift also accounts for escaping atoms in a real relaxation without corrupting exactness.

Prior check. The source §6 explicitly defers the two comparisons for general $h$. Its cited [Gabl–Bomze, Theorem 6](https://arxiv.org/abs/2409.20355), treats all-quadratic value functions. Gabl's Theorem 8 already gives the simpler tent $h(x)+g_0(x)$ but that formula does not attain the nonlinear exact envelope in general: the preceding $\{-1,1\}$ example gives $h(0)+g_0(0)=0$ rather than $-1$. Lifting the value of $h$ at the same atom as the quadratic data provides the required joint comparison, using classical convex hull and Jensen steps. Exact source and successor searches did not locate the simultaneous general-$h$ result.
