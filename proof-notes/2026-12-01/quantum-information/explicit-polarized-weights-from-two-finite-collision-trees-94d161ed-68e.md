# explicit polarized weights from two finite collision trees

[Research question card](../../../problems/quantum-information/explicit-polarized-weights-from-two-finite-collision-trees-94d161ed-68e.md)

## Original problem

For every k in N_+, every mu in (0,2k), and every classical solution q(t)=(q_0(t),...,q_{2k}(t)) with q(0) in S_mu={q in P({0,...,2k}): sum_{n=0}^{2k} n q_n=mu}, consider the fully repulsive mean-field IPP system q'_0=(1-q_0-q_1)q_1, q'_n=q_{n-1} sum_{j=0}^{n-2}q_j+q_{n+1} sum_{j=n+2}^{2k}q_j-q_n(1-q_n) for 0<n<2k, and q'_{2k}=(1-q_{2k-1}-q_{2k})q_{2k-1}. Does there exist a unique gamma=gamma(q(0)) in [0,1] such that q(t) converges as t tends to infinity to gamma delta_0+(1-gamma)delta_{2k}; and, if so, can gamma(q(0)) be expressed explicitly in terms of the initial probability vector q(0)?

Classical solutions on the simplex.

[Section 3.2, Emergence of polarized society for α=0](https://arxiv.org/abs/2408.00148v1)

## Result

**Range.** For every integer $k\ge1$, put $d=2k$ and $p=q(0)$ on the simplex on $\{0,\ldots,d\}$. Every initial law with at least two support points tends to an endpoint mixture. Its mixing weight is the absolutely convergent series (1) in the entries of $p$, with a certified two-sided truncation rule and explicit error bound. A point mass remains itself. Thus the universally quantified endpoint-convergence statement including the interior point masses is false, while the question of the explicit endpoint weights is answered for every initial law for which polarization holds. A finite elementary form is not asserted.

## Proof and verification

Original: Fei Cao and Stephanie Reed, *The iterative persuasion-polarization opinion dynamics and its mean-field analysis*, [arXiv:2408.00148v1 §3.2](https://arxiv.org/html/2408.00148v1#S3.SS2), (3.15), the Remark after Proposition 3.3, and [§4, last question](https://arxiv.org/html/2408.00148v1#S4). The journal version is SIAM J. Appl. Math. 85(4), 1596–1620, [DOI 10.1137/24M1700661](https://doi.org/10.1137/24M1700661). The exact question below is that of the public arXiv version. Publisher metadata was checked, but access to the full PDF of the journal version was unavailable.

**Range.** For every integer \(k\ge1\), put \(d=2k\) and \(p=q(0)\) on the simplex on \(\{0,\ldots,d\}\). Every initial law with at least two support points tends to an endpoint mixture. Its mixing weight is the absolutely convergent series (1) in the entries of \(p\), with a certified two-sided truncation rule and explicit error bound. A point mass remains itself. Thus the universally quantified endpoint-convergence statement including the interior point masses is false, while the question of the explicit endpoint weights is answered for every initial law for which polarization holds. A finite elementary form is not asserted.

## Formula

The changed opinion of an agent at \(a\) facing an agent at \(b\) under fully repulsive dynamics is
\[
C(a,b)=
\begin{cases}
\max(0,a-1)&a<b,\\
a&a=b,\\
\min(d,a+1)&a>b.
\end{cases}
\]
For probability vectors \(u,v\), let \(M(u,v)_i=\sum_{a,b:\ C(a,b)=i}u_a v_b\). Define vectors \(P_0=p\) and, for \(n\ge1\),
\[
P_n=\frac{1}{n}\sum_{j=0}^{n-1} M(P_j,P_{n-1-j}).
\]
These are explicit homogeneous polynomials in \(p\). Equivalently, sum over all plane full binary trees with \(n+1\) leaves, evaluate each leaf independently from \(p\) and each internal vertex by the ordered rule \(C\), and weight a tree by \(\prod_v (l_v-1)^{-1}\), with \(l_v\) the number of descendant leaves at internal vertex \(v\). This product follows by successively fixing the two subtree sizes in the displayed recursion. All coefficients are rational and every \(P_n\) has mass one.

Then the limiting probability at the lower endpoint is
\[
\boxed{\displaystyle
G_0(p)=p_0+
\sum_{n,m\ge 0}
\frac{(P_n)_1\,\sum_{j=2}^{d}(P_m)_j}{(n+m+1)(n+m+2)}.}
\tag{1}
\]
The upper endpoint weight \(G_d(p)\) is given by replacing the index \(1\) by \(d-1\), and \(j=2,\ldots,d\) by \(j=0,\ldots,d-2\), with constant term \(p_d\). In the polarized case the upper weight is \(1-G_0(p)\). Enumerating \(P_0,\ldots,P_N\) requires \(O(d^2(N+1)^2)\) arithmetic operations and gives both truncations to \(n+m\le N\). In reflecting the formula the same coefficients can be used.

## Derivation

Under (3.15) the time-dependent law is the unique solution of \(q'=M(q,q)-q\): every interior loss is \(q_i(1-q_i)\); the two incoming terms are neighbours jumping away from a distinct partner. For the boundary sites the blocked outward motion cancels and the remaining inward flux from \(1\) to \(0\) is \(q_1\sum_{j\ge2}q_j\), with the reflected expression at \(d\).

Set \(x=1-e^{-t}\). The power series \(F(x)=\sum_{n\ge0}P_n x^n\) is absolutely convergent for \(|x|<1\), since \(\|P_n\|_1=1\), and satisfies \(F'(x)=M(F(x),F(x))\) by the recurrence. Therefore \(q(t)=(1-x)F(x)\) solves the stated ODE and has mass one and nonnegative coordinates for all \(t\). Uniqueness follows from local Lipschitz continuity of the polynomial right side. Application to this ODE is the usual Wild series; the endpoint formula uses the additional one-way absorption structure.

The endpoint fluxes are nonnegative. Substitution of the above series into \(q'_0=q_1\sum_{j\ge2}q_j\), followed by \(dt=dx/(1-x)\), gives the integrand \((1-x)\sum_{n,m\ge0}(P_n)_1\sum_{j\ge2}(P_m)_j x^{n+m}\). All terms are nonnegative on \(0<x<1\); the integral up to 1 is at most \(1-p_0\) by the mass constraint and monotonicity. Tonelli's theorem and \(\int_0^1 (1-x)x^r\,dx=1/[(r+1)(r+2)]\) give (1) without interchange of conditionally convergent terms. This also proves absolute convergence and the reflected formula.

## Exhaustion of interior opinions and error bounds

Suppose \(p_i,p_j>0\) for \(i<j\), and let \(h=d-j\). In the polynomial for \(P_h\) there is an ordered left-comb event: the initial opinion is \(j\), its \(h\) successive partners are \(i\), and each comparison increments the focal opinion. It has coefficient \(1/h!\) and reaches \(d\). At \(t_*=\log 2\) the time weight for \(P_h\) is \(2^{-(h+1)}\). Consequently
\[
q_d(t)\ge b=2^{-(h+1)}p_jp_i^h/h!>0\qquad(t\ge t_*).
\]
The reflected argument supplies a positive \(q_0(t_*)\). The argument also covers \(h=0\) by the initial coefficient. If no two support points exist, the rule \(C(a,a)=a\) makes the point mass stationary.

For \(t\ge t_*\), define \(r=b/2\in(0,1/2]\), \(w_0=w_d=0\), \(w_i=1-r^i\) for \(1\le i<d\), and \(V(t)=\sum_i w_i q_i(t)\). Write \(S(t)=\sum_{1\le i<d}q_i(t)\). Use the instantaneous jump rates in the original equation: for an interior state \(i\), its left rate \(\ell_i=\sum_{j>i}q_j(t)\ge b\), and the right rate \(u_i=\sum_{j<i}q_j(t)\le1\). A left jump decreases the weight by \((1-r)r^{i-1}\). A right jump increases it by at most \((1-r)r^i\), also when it ends at the absorbing state \(d\). Thus, with \(\kappa=(1-r)(b-r)r^{d-2}>0\), each interior rate-weight sum is bounded by \(-\kappa\). The endpoints have zero contribution. This yields \(V'\le-\kappa S\le-\kappa V\) and
\[
S(t)\le (1-r)^{-1}e^{-\kappa(t-t_*)}.
\]
Since both endpoints are nondecreasing, their limits sum to one. Positivity of both endpoints for non-point initial data also proves a strictly interior mixing weight.

Let \(G_{0,N},G_{d,N}\) denote the two truncations to \(n+m\le N\). For any non-point initial law the rigorous interval for the lower weight is \([G_{0,N},1-G_{d,N}]\); both endpoints converge monotonically. An a priori bound is available using any \(x\in[1/2,1)\). The omitted series on \([0,x]\) has each combined degree \(s>N\) coefficient bounded by \(s+1\); its integral is bounded by \(\sum_{s>N}x^{s+1}=x^{N+2}/(1-x)\). At \(t=-\log(1-x)\) all further growth of either endpoint is bounded by \(S(t)\). These two terms yield
\[
0\le G_0-G_{0,N},\ G_d-G_{d,N}
\le \frac{[2(1-x)]^\kappa}{1-r}+\frac{x^{N+2}}{1-x}.
\]
For example \(x=1-(N+2)^{-1/2}\) for \(N\ge2\) makes the displayed bound tend to zero. Both error controls use only \(k,p,N\). Any narrower interpretation requesting a finite closed invariant is a separate obligation from obtaining this explicit initial-data series.

For \(k=1\), \(q'_0=q_1q_2\), \(q'_2=q_1q_0\), hence \(q_0^2-q_2^2\) is invariant. Together with the proved exhaustion this recovers the original (3.19) for every non-point initial law and for the endpoint point masses. For a point mass at \(1\), the explicit solution and the endpoint-mixture formula in the source require exclusion of that stationary datum. This boundary check is part of the same question rather than a second claim.

## Prior boundary

[Caputo and Parisi, *Nonlinear recombinations and generalized random transpositions*](https://doi.org/10.5802/ahl.219) §3 (PDF p.23), equations (3.7)–(3.9), is a direct precedent for the finite-time Wild expansion and its binary-tree weights. It does not give the two absorbing opinion weights. The additional return here uses the actual ordered repulsive collision, the two nonnegative endpoint fluxes integrated over all times, and the strict tail estimate with a computable initial-data rate. Cao–Reed §3.2 already supply a rescaled Gini Lyapunov function and the \(k=1\) result. Author publications and CV, arXiv, SIAM metadata/references, Crossref/OpenAlex source versions and author/title plus equivalent Wild/absorption searches over GitHub/Lean and preprint/author domains showed no same-model all-\(k\) endpoint-weight expression. In particular the author's related quantitative dispersion paper studies a different jump generator. The publisher full text remains unavailable in this check; the source located in OpenAlex is the same arXiv v1.
