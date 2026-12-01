# One relax-and-split step recovers an exact real phase-retrieval solution locally

[Research question card](../../../problems/open-systems/one-relax-and-split-step-recovers-an-exact-real-phase-retrieval-solution-locally-9704c599-635.md)

## Original problem

Let A in R^{m x n}, let b=|Ax^*| for a noiseless signal x^*, fix nu>0, set h(w)=sum_{i=1}^m ||w_i|-b_i| and g=0, and consider the relaxed exact phase-retrieval objective p_nu(w)=h(w)+(1/(2nu))||(I-P_A)w||^2, where P_A=A(A^T A)^dagger A^T. Starting from w^0, let Algorithm 1 generate w^{k+1} in prox_{nu h}(P_A w^k), equivalently a minimizer of h(w)+(1/(2nu))||w-P_Aw^k||^2. If w^* is a minimizer of p_nu and is sharp, meaning that there exist delta,alpha>0 such that p_nu(w)-p_nu(w^*)>=alpha||w-w^*|| whenever ||w-w^*||<=delta, does every sequence of these iterates for which ||w^K-w^*||<=delta at some K satisfy, for every k>=K, ||w^{k+1}-w^*||<=min{||w^k-w^*||,(1/(alpha nu))||w^k-w^*||^2}, despite h being nonconvex?

[Section 6.1](https://arxiv.org/abs/1802.02654)

## Result

Take $A=[1]$, $b=1$, $\nu=3$ and $w^\star=1$. Then $p_\nu(w)=\big||w|-1\big|$. With $\alpha=1/2$ it obeys
$$
 p_\nu(w)-p_\nu(1)\ge \tfrac12|w-1|\qquad (|w-1|\le4/3).
$$
On the nonnegative part this holds with equality when the coefficient is replaced by one. On the negative part $-1/3\le w<0$, it is the elementary inequality $1+w\ge(1-w)/2$. Starting at $w^0=-1/4$ gives $\|w^0-w^\star\|=5/4<4/3$. Equations (1)–(2) yield the unique $w^1=-1$, whose error is $2$. This violates even the nonincrease term of the claimed bound, while the quadratic term is $25/24$. The example even has $\delta=4/3<\alpha\nu=3/2$. Thus the local expectation is true, with the explicit admissible local radius above, while the stronger claim for every previously given sharpness radius is false.

## Proof and verification

Answer to the local convergence expectation in Zheng and Aravkin, [arXiv:1802.02654v2 §6.1 after Figure 6](https://arxiv.org/html/1802.02654v2#S6.SS1), and to the stronger given-sharpness-ball version of its bound.

**Scope.** For every real sensing matrix $A$, every exact noiseless vector $b=|Ax^\star|$, every $\nu>0$, and every global minimizer $w^\star$ of the reduced objective, exact Algorithm 1 converges in one step on an explicit open ball about $w^\star$. This establishes the local quadratic convergence expected in the authors' real experiment. The unchanged-radius statement in the problem statement, which imports the given sharpness ball from convex Theorem 13, is false even for a scalar instance with a unique proximal selection at the initial point.

Let $P$ be the orthogonal projector onto $\operatorname{range}(A)$ and set
$$
 h(w)=\sum_i\big||w_i|-b_i\big|,\qquad
 p_\nu(w)=h(w)+\tfrac1{2\nu}\|(I-P)w\|^2.
$$
Equation (22) yields this reduced objective by ordinary least squares. The exact iteration is $w^+\in\operatorname{prox}_{\nu h}(Pw)$. All minimizers $w^\star$ have $Pw^\star=w^\star$ and $|w^\star_i|=b_i$, since $Ax^\star$ attains objective zero and both displayed summands are nonnegative.

## Scalar proximal map and best open ball for a single exact step

For $z\in\mathbb R$ and $b\ge0$ minimize
$$
 \big||v|-b\big|+\frac{(v-z)^2}{2\nu},\qquad v\in\mathbb R.
\tag{1}
$$
At fixed magnitude $r=|v|$, the best sign aligns with $z$ when $rz\ne0$, and both signs give the same value when $z=0$. The magnitude minimizes $|r-b|+(r-|z|)^2/(2\nu)$ on $r\ge0$. Its unique value is
$$
 r=b+\operatorname{sign}(|z|-b)\big(|\,|z|-b\,|-\nu\big)_+ .
\tag{2}
$$
Indeed, the subdifferential condition for the strictly convex magnitude problem on the real line gives (2), which lies in the closed interval between $b$ and $|z|$ and thus already satisfies $r\ge0$.

Write $p_i=\|Pe_i\|$. For rows with $p_i>0$, define
$$
 R_i=
 \begin{cases}
   \min(\nu,b_i)/p_i,& b_i>0,\\
   \nu/p_i,& b_i=0.
 \end{cases}
 \qquad R=\min_{i:p_i>0}R_i,
\tag{3}
$$
with the empty minimum set to $+\infty$. If $\|w-w^\star\|< R$, the input $z_i=(Pw)_i$ differs from $w_i^\star$ by at most $p_i\|w-w^\star\|$. For $b_i>0$ this puts $z_i$ on the right sign and $|\,|z_i|-b_i\,|<\nu$, so (1) has the unique output $w_i^\star$. For $b_i=0$, (2) gives zero because $|z_i|<\nu$. If $p_i=0$, then $z_i=w_i^\star=0$ and output zero as well. Therefore every exact proximal selection is $w^\star$ on the open ball in (3), and $w^\star$ is a fixed point. Any closed ball of smaller radius also has this property. No sharpness hypothesis is needed for this local statement.

The supremal uniform open-ball radius for this one-step assertion is precisely $R$. Perturbing $w^\star$ along $Pe_i/p_i$ changes $z_i$ at speed $p_i$, since $\langle e_i,Pe_i\rangle=p_i^2$. For $b_i>0$ with $\nu<b_i$, increasing $|z_i|$ above $b_i+\nu$ produces magnitude strictly larger than $b_i$ by (2). If $b_i\le\nu$, moving to $z_i=0$ at distance $b_i/p_i$ yields both signs with magnitude $b_i$. For $b_i=0$ a perturbation with $|z_i|>\nu$ gives positive output magnitude. Thus each finite limiting row allows failure in any larger open ball.

## A sharpness ball need not be an attraction ball

Take $A=[1]$, $b=1$, $\nu=3$ and $w^\star=1$. Then $p_\nu(w)=\big||w|-1\big|$. With $\alpha=1/2$ it obeys
$$
 p_\nu(w)-p_\nu(1)\ge \tfrac12|w-1|\qquad (|w-1|\le4/3).
$$
On the nonnegative part this holds with equality when the coefficient is replaced by one. On the negative part $-1/3\le w<0$, it is the elementary inequality $1+w\ge(1-w)/2$. Starting at $w^0=-1/4$ gives $\|w^0-w^\star\|=5/4<4/3$. Equations (1)–(2) yield the unique $w^1=-1$, whose error is $2$. This violates even the nonincrease term of the claimed bound, while the quadratic term is $25/24$. The example even has $\delta=4/3<\alpha\nu=3/2$. Thus the local expectation is true, with the explicit admissible local radius above, while the stronger claim for every previously given sharpness radius is false.

The authors introduce complex phase retrieval in Example 1, but §6.1 gives a real matrix and the original sharp point assumption is for an individual minimizer. In a genuinely complex formulation, any nonzero $w^\star$ lies on a circle of global phase-equivalent minimizers and fails pointwise sharpness. The only exact complex pointwise-sharp case is $w^\star=0$ (then $b=0$, and the radial proximal step gives zero whenever $\|Pw\|_\infty\le \nu$). Rates measured modulo phase use a different sharpness and comparison quantity.

Prior check. The original §3.2.1 gives closed-form scalar proximal solutions for its implementation but leaves the actual nonconvex phase-retrieval convergence as an expectation in §6.1. Its Theorem 13 assumes convex $h$. [Duchi–Ruan, arXiv:1705.02356](https://arxiv.org/abs/1705.02356), establishes strong local guarantees for a different prox-linear iteration and quadratic-measurement objective. Exact-method searches located the original arXiv version and the [published paper metadata](https://doi.org/10.1088/1361-6420/aba417), related phase-retrieval algorithms, and other applications of relax-and-split. The publisher full text was unavailable through the public check, so the scope is pinned to the accessible author preprint.
