# A constant Shor relaxation gap for random Gaussian-spectrum QCQPs

[Research question card](../../../problems/open-systems/a-constant-shor-relaxation-gap-for-random-gaussian-spectrum-qcqps-e11d434b-65c.md)

## Original problem

For each n, consider the QCQP min_{x in R^n} x^T Cx+2c^T x subject to x^T A_i x+2a_i^T x \le b_i for i=1,...,m, augmented, for an arbitrary finite rho>0, by x^T x \le rho^2. Let its Shor relaxation be min C bullet X+2c^T x subject to A_i bullet X+2a_i^T x \le b_i (i=1,...,m), x^T x \le rho^2 relaxed as I bullet X \le rho^2, and Y(x,X):=[[1,x^T],[x,X]] \succeq 0; let r^* be the smallest rank of an optimal Y(x,X). Suppose C and each A_i are generated with eigenvalues independently distributed as standard Gaussian random variables, and c,a_1,...,a_m,b are independently chosen so that the QCQP feasible set is nonempty and the Shor relaxation has a nonempty interior feasible set. If m \le n^q for a fixed positive integer q, is it true that Prob(r^*=1) \to 1 as n \to infinity?

[Section 4, Random General QCQPs](https://arxiv.org/abs/1802.02688v2)

## Result

Burer–Ye, [arXiv:1802.02688v2, §4 final conjecture after Theorem 3](https://arxiv.org/html/1802.02688v2#S4). When the objective matrix is drawn with the same independent standard Gaussian eigenvalue law as the constraint matrices, the stated feasibility and independence conditions on the linear data do not guarantee rank-one exactness with high probability. The construction works for every fixed finite positive radius and with a linear number of constraints. Independent Haar eigenvectors and independent absolutely continuous linear data can be used.

## Proof and verification

**Scope.** Burer–Ye, [arXiv:1802.02688v2, §4 final conjecture after Theorem 3](https://arxiv.org/html/1802.02688v2#S4). When the objective matrix is drawn with the same independent standard Gaussian eigenvalue law as the constraint matrices, the stated feasibility and independence conditions on the linear data do not guarantee rank-one exactness with high probability. The construction works for every fixed finite positive radius and with a linear number of constraints. Independent Haar eigenvectors and independent absolutely continuous linear data can be used.

## Admissible random instances

For $n\ge3$, draw $C$ and each of the $2n$ constraint matrices $A_{j,\pm}$ independently, all in the same fashion, with $n$ independent standard Gaussian eigenvalues. Their eigenvectors can, for example, come from independent Haar orthogonal matrices. Fix any $\rho\in(0,\infty)$ and append $x^{\mathsf T}x\le\rho^2$ as in the source.

Use $a_{j,\pm}=\pm n^2e_j+u_{j,\pm}$, with the $u_{j,\pm}$ independently uniform in the Euclidean unit ball. Let $c$ be independently uniform in the same ball and let the components $b_{j,\pm}$ be independently uniform on $[1,2]$. These data are jointly independent of the matrices. The $2n$ original constraints, or $2n+1$ if the appended ball is counted, are at most $n^2$. The source imposes independence and admissible feasibility and does not require that the distributions of different linear coefficients be identical or uniformly bounded in $n$.

For every draw, $x=0$ strictly satisfies every primal inequality. The appended ball supplies Assumption 2 of the source by selecting its multiplier and setting the other multipliers to zero. The Shor relaxation is strictly feasible: take $x=0$ and $X=\epsilon I_n$ for a sufficiently small $\epsilon>0$. The lifted block $\operatorname{diag}(1,X)$ is positive definite, the trace bound is strict, and each $A_{j,\pm}\bullet X<b_{j,\pm}$ by taking $\epsilon$ small enough.

## A high-probability event

For $L_n=\sqrt{\log n}$, let $E_n$ be the event that all eigenvalues of all the matrices have absolute value at most $4L_n$, and $C$ has a smallest eigenvalue at most $-L_n$. The first requirement fails with probability at most $2(2n+1)n\,e^{-8\log n}$ by a Gaussian tail bound and a union bound. For $Z\sim N(0,1)$ and $L\ge1$, integrating its density from $L$ to $L+1/L$ gives
$$
\mathbb P(Z\le-L)\ge \frac{e^{-3/2}}{\sqrt{2\pi}\,L}\,e^{-L^2/2}.
$$
Independence of the $n$ eigenvalues of $C$ now gives that its smallest eigenvalue is below $-L_n$ with probability tending to one, since $n\,\mathbb P(Z\le-L_n)\to\infty$. Hence $\mathbb P(E_n)\to1$. No eigenvector estimate enters the proof.

## Separation of the original and lifted objectives

On $E_n$, take any feasible primal $x$. In coordinate $j$, select the constraint whose sign agrees with $x_j$. Since the ball bounds $\|x\|_2$ by $\rho$, that constraint implies
$$
2n^2|x_j|
\le b_{j,\pm}+|x^{\mathsf T} A_{j,\pm}x|+2|u_{j,\pm}^{\mathsf T}x|
\le 2+4L_n\rho^2+2\rho.
$$
Consequently, having defined $\delta_n=(2+4L_n\rho^2+2\rho)/(2n^{3/2})$, the primal objective is bounded below uniformly on the feasible set:
$$
x^{\mathsf T}Cx+2c^{\mathsf T}x
\ge-4L_n\delta_n^2-2\delta_n=-o(1).
$$

Let $v$ be a unit eigenvector for the smallest eigenvalue of $C$. In the SDP use the strictly different feasible representation $x=0$, $X=\tau_n vv^{\mathsf T}$, with $\tau_n=1/(8L_n)$. The block $\operatorname{diag}(1,X)$ is positive semidefinite; $\operatorname{tr}X=\tau_n\le\rho^2$ for all sufficiently large $n$. Every random constraint has $A_{j,\pm}\bullet X\le4L_n\tau_n=1/2<b_{j,\pm}$. The SDP objective at this point is
$$
C\bullet X=\tau_n\lambda_{\min}(C)\le -1/8 .
$$
Thus on $E_n$ for all sufficiently large $n$, the SDP optimum is strictly below the QCQP optimum by a gap bounded below by a positive constant. The SDP optimum is attained on its compact feasible set. A rank-one positive semidefinite lifted block with top-left entry one satisfies $X=xx^{\mathsf T}$, so an optimal rank-one block would give a genuine feasible primal point with the same objective value. The strict gap excludes every such optimum. In particular $\mathbb P(r^*=1)\to0$ in this family.

## Prior scope

The source Theorem 3 had $C\succeq0$. The [2021 author correction](https://doi.org/10.1007/s10107-021-01684-5) identifies a flaw in its proof and proves a replacement result for diagonal instances with fixed $m$ and a geometric angle condition on the linear data. The present original conjecture is the distinct question at the end of §4 with random Gaussian spectrum also for $C$. Neither the correction nor the targeted recent-source searches provided this same-scope negative conclusion. Here the signed large linear terms force genuine first moments to be small through the original constraints, whereas the Shor lift at zero first moment retains an unrestricted positive second moment of the indicated size in an objective-negative direction.
