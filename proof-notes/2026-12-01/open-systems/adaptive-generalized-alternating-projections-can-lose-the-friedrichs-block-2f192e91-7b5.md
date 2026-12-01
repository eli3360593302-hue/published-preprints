# Adaptive generalized alternating projections can lose the Friedrichs block

[Research question card](../../../problems/open-systems/adaptive-generalized-alternating-projections-can-lose-the-friedrichs-block-2f192e91-7b5.md)

## Original problem

Let U,V be linear subspaces of R^n, let theta_1 <= ... <= theta_p (p=min{dim U,dim V}) be their principal angles, assume s=dim(U cap V)<p, and set theta_F=theta_{s+1}. For P_C the orthogonal projection onto C, write P_C^a=(1-a)I+aP_C. Starting from x^0 in U+V and alpha^0 in (0,2), define, for every k>=0, y^k=P_V^{alpha^k}x^k, x^{k+1}=P_U^{alpha^k}y^k, cos(hat theta^k)=|<x^k-y^k,x^{k+1}-y^k>|/(||x^k-y^k|| ||x^{k+1}-y^k||), with hat theta^k=pi/2 if either denominator factor is zero, and alpha^{k+1}=2/(1+sin(hat theta^k)). Does this adaptive iteration, for every such x^0, asymptotically concentrate in the direct sum of the principal-angle invariant subspaces corresponding to theta_F and satisfy hat theta^k -> theta_F?

[Section 5, Adaptive generalized alternating projections](https://arxiv.org/abs/1703.10547v1)

## Result

Fält–Giselsson, [*Optimal Convergence Rates for Generalized Alternating Projections*, arXiv:1703.10547v1, §5 Algorithm 1 and the paragraph following it](https://arxiv.org/html/1703.10547#S5). The estimate need not converge to the Friedrichs angle from the stated class $x^0\in U+V$, even with a nonzero initial component in the Friedrichs plane and with both half-step residuals nonzero at every iteration.

## Proof and verification

**Scope.** Fält–Giselsson, [*Optimal Convergence Rates for Generalized Alternating Projections*, arXiv:1703.10547v1, §5 Algorithm 1 and the paragraph following it](https://arxiv.org/html/1703.10547#S5). The estimate need not converge to the Friedrichs angle from the stated class $x^0\in U+V$, even with a nonzero initial component in the Friedrichs plane and with both half-step residuals nonzero at every iteration.

The algorithm takes $y^k=P_V^{\alpha^k}x^k$ and $x^{k+1}=P_U^{\alpha^k}y^k$, where $P_C^\alpha=(1-\alpha)I+\alpha P_C$. The estimate $\hat\theta^k$ is the acute angle between the two half-step residuals, and $\alpha^{k+1}=2/(1+\sin\hat\theta^k)$. It suffices to refute the assertion about the angle estimates.

## Two principal planes

In an orthonormal basis $e_1,\ldots,e_4$, let
$$
U=\operatorname{span}\{e_1,e_3\},\qquad
V=\operatorname{span}\{v_a,v_b\},\qquad
v_a=\tfrac{12}{13}e_1+\tfrac5{13}e_2,\quad
v_b=\tfrac45e_3+\tfrac35e_4 .
$$
The principal planes are $\operatorname{span}\{e_1,e_2\}$ and $\operatorname{span}\{e_3,e_4\}$. The principal angles satisfy $\sin\theta_a=5/13<3/5=\sin\theta_b$, and $U\cap V=0$, so $\theta_F=\theta_a$. The two orthogonal projections and all their relaxations preserve each plane.

Write $w_a=(-5e_1+12e_2)/13$. Start at
$$
x^0=w_a+v_b,\qquad \alpha^0=1.
$$
The first half-step gives $y^0=v_b$, and $x^1=(4/5)e_3$. The residuals are $w_a$ and $-(3/5)e_4$, both nonzero and orthogonal. Thus $\hat\theta^0=\pi/2$ and $\alpha^1=1$. The Friedrichs-plane component was nonzero initially and has disappeared exactly after this first cycle.

The second cycle stays in the second plane. In that plane its first residual is nonzero because $x^1$ lies on $U$ and is nonzero, and its second is nonzero because $P_Vx^1$ is a nonzero multiple of $v_b$. The residuals lie on the two normal lines in this plane. Their acute angle is $\theta_b$, so $\hat\theta^1=\theta_b$ and $\alpha^2=5/4$. Also $x^2=(4/5)^3 e_3$.

## All subsequent cycles

In the coordinates $(e_3,e_4)$, the relaxed cycle at $\alpha=5/4$ is
$$
T=P_{U}^{5/4}P_{V}^{5/4}
=\begin{pmatrix}11/20&3/5\\-3/20&-1/20\end{pmatrix}.
$$
Here the projections in the displayed matrix are restricted to the second plane. The matrix $T-I/4$ squares to zero, hence
$$
T^j e_3=4^{-j}\bigl((1+6j/5)e_3-(3j/5)e_4\bigr),\qquad j\ge0.
$$
Each vector on the right has strictly positive first coordinate and nonpositive second coordinate, so it is outside the line $\mathbb R v_b$. The first half-step residual is nonzero. The second coordinate of its relaxed projection onto $V$ is
$$
4^{-j}\left(\tfrac35(1+6j/5)-\tfrac15(3j/5)\right)
=4^{-j}\tfrac35(1+j)>0.
$$
The second residual is therefore also nonzero. The two normal lines again give $\hat\theta=\theta_b$. Induction shows that the actual algorithm keeps $\alpha^k=5/4$ for all $k\ge2$ and uses exactly these powers, multiplied by $(4/5)^3$. Consequently,
$$
\hat\theta^k=\theta_b>\theta_F\qquad(k\ge1),
$$
and the nonzero iterates stay entirely in the other principal plane. The points do converge to $U\cap V$; their angle estimates fail even along this never terminating trajectory.

## Source and scope

The paragraph following Algorithm 1 gives the stated condition $x^0\in U+V$. Its §6 trials use Gaussian starts. This example refutes the stated unrestricted claim and does not decide an almost-everywhere-start variant. The source Proposition 5 estimate $\hat\theta^k\ge\theta_F$ is respected. The authors' [later paper, Remark 6.3](https://doi.org/10.46298/jnsao-2023-7139), establishes an asymptotic angle statement in the separate smooth convex-boundary setting using the limiting boundary normals. The [fixed-rate and circumcentered-method comparison](https://arxiv.org/abs/2606.07888) likewise concerns different iterations. The exact-source, author-successor and targeted counterexample searches did not locate this four-dimensional obstruction to Algorithm 1.
