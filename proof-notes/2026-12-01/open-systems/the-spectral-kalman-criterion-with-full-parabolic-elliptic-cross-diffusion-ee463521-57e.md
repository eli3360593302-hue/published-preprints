# The spectral Kalman criterion with full parabolic–elliptic cross diffusion

[Research question card](../../../problems/open-systems/the-spectral-kalman-criterion-with-full-parabolic-elliptic-cross-diffusion-ee463521-57e.md)

## Original problem

Extend the exact null-controllability criterion for (4.1) from diffusion block diag(Dtilde,1) to a general diagonalizable 3 by 3 spatial diffusion matrix, allowing diffusion between the two parabolic variables and the elliptic variable.

Original strongly elliptic constant real diffusion, homogeneous Dirichlet boundary, bounded connected smooth domain, arbitrary nonempty open internal actuator and fixed nonzero B. One elliptic row and two parabolic initial fields in L². In normalization d33=1 preserve the original condition A33 not in the Dirichlet spectrum. If the third diffusion entry varies, express the equivalent normalized condition d33 λ-A33 nonzero for all Dirichlet λ and say what happens if literal unscaled condition permits a pole.

[ESAIM COCV 22 (2016) 1017–1039, §4 Eq. (4.1) and immediately after, p.1033; compare Definition 1.1, condition (1.3), original Theorem 2.1](https://www.numdam.org/item/10.1051/cocv/2016031.pdf#page=17)

## Result

This answers the question following equation (4.1) in Fernández-Cara, Limaco and de Menezes. The spatial diffusion matrix may be any real strongly elliptic $3\times3$ matrix, including all diagonalizable matrices in this class. There are two differential rows, one algebraic elliptic row, homogeneous Dirichlet data, and a single original scalar control in any nonempty open subset of the bounded connected regular domain. Under the natural normalized elliptic-resolvent hypothesis, null controllability of both parabolic components at every positive time is equivalent to an explicit two-column Kalman condition at the Dirichlet eigenvalues. The input may also act in the elliptic row. [Original Eq. (4.1) and open question, p. 1033](https://www.numdam.org/item/10.1051/cocv/2016031.pdf#page=17), [original (1.3), Definition 1.1 and Theorem 2.1](https://www.numdam.org/item/10.1051/cocv/2016031.pdf#page=2).

## Proof and verification

**Scope.** This answers the question following equation (4.1) in Fernández-Cara, Limaco and de Menezes. The spatial diffusion matrix may be any real strongly elliptic \(3\times3\) matrix, including all diagonalizable matrices in this class. There are two differential rows, one algebraic elliptic row, homogeneous Dirichlet data, and a single original scalar control in any nonempty open subset of the bounded connected regular domain. Under the natural normalized elliptic-resolvent hypothesis, null controllability of both parabolic components at every positive time is equivalent to an explicit two-column Kalman condition at the Dirichlet eigenvalues. The input may also act in the elliptic row. [Original Eq. (4.1) and open question, p. 1033](https://www.numdam.org/item/10.1051/cocv/2016031.pdf#page=17), [original (1.3), Definition 1.1 and Theorem 2.1](https://www.numdam.org/item/10.1051/cocv/2016031.pdf#page=2).

## 1. Exact mode and actuator after eliminating the elliptic variable

Let \(L=-\Delta_D\), with eigenvalues \(\lambda_j>0\) and an orthonormal real eigenbasis \(e_j\). Write \(Y=(Z,W)\) for the two parabolic components and the elliptic component. The equation is
$$
\operatorname{diag}(1,1,0)\partial_tY+DLY=AY+B\,{\bf1}_\omega u.
$$
Indices \(p,e\) below indicate the parabolic pair and the elliptic row, respectively. Assume \(x^TDx\ge\alpha|x|^2\) for real \(x\), so \(d=D_{ee}>0\). The elliptic resolvent assumption is \(A_{ee}/d\notin\sigma(L)\). This is exactly the original (1.3) in the source normalization \(d=1\), and otherwise follows from the same condition on the equation after dividing the third row by \(d\).

For a spectral value \(\lambda\), put \(K(\lambda)=A-\lambda D\), \(r(\lambda)=d\lambda-A_{ee}\), and define
$$
F(\lambda)=K_{pp}(\lambda)+K_{pe}(\lambda)\frac{K_{ep}(\lambda)}{r(\lambda)},\qquad
b(\lambda)=B_p+K_{pe}(\lambda)\frac{B_e}{r(\lambda)}.
\tag{1}
$$
With \(u_j=\langle{\bf1}_\omega u,e_j\rangle\), the original coefficient equations are equivalent to
$$
\dot Z_j=F(\lambda_j)Z_j+b(\lambda_j)u_j,\qquad
W_j=\frac{K_{ep}(\lambda_j)Z_j+B_eu_j}{r(\lambda_j)} .
\tag{2}
$$
The actual distributed input space is \(L^2(\omega)\). In particular its map to the parabolic state is the spectral multiplier \(b(L)\) applied to the zero extension of \(u\); arbitrary independent values of \(u_j\) are not assumed. Its adjoint maps a parabolic vector \(G\) to the restriction to \(\omega\) of \(\sum_j b(\lambda_j)^T G_j e_j\).

The Schur diffusion
$$
S=D_{pp}-D_{pe}D_{ep}/d
$$
is strongly elliptic. Indeed for \(x=(z,-D_{ep}z/d)\) one has \(Dx=(Sz,0)\) and \(z^TSz=x^TDx\ge\alpha|z|^2\). Formula (1) shows \(F(\lambda_j)=-\lambda_j S+R(\lambda_j)\), with \(\sup_j\|R(\lambda_j)\|<\infty\), and \(\sup_j\|b(\lambda_j)\|<\infty\). These bounds use the large-\(\lambda\) asymptotics and the finite number of low eigenvalues away from the resolvent pole. Therefore the exponentials of the matrices \(F(\lambda_j)\), and their transposes, satisfy
$$
\|e^{sF(\lambda_j)}\|,\ \|e^{sF(\lambda_j)^T}\|
\le e^{(C_0-\alpha\lambda_j)s}.
\tag{3}
$$
They assemble into the strongly continuous evolution of \(Z\) on \(L^2(\Omega;\mathbb R^2)\) with the bounded original input map. The reconstruction in (2) is bounded on \(L^2\). More explicitly, \(K_{ep}(L)/r(L)=-D_{ep}/d+O((1+L)^{-1})\) as a spectral multiplier, and \(1/r(L)\) maps \(L^2\) into \(D(L)\). The principal coercive heat evolution gives \(Z\in L^2(0,T;H_0^1)\) for the stated data, by summing the mode energy inequalities behind (3). Consequently \(W\in L^2(0,T;H_0^1)\), and (2) gives a Dirichlet weak solution of the three equations and its uniqueness. With off-diagonal diffusion one should use this coupled weak formulation for general \(L^2\) initial data. In general \(W\) contains a nonsmoothing multiple of \(Z\).

## 2. Necessity and a polynomial finite-mode estimate

The condition is
$$
\det[\,b(\lambda),\ F(\lambda)b(\lambda)\,]\ne0
\quad\text{for every }\lambda\in\sigma(L).
\tag{4}
$$
If it fails, the two-dimensional Kalman test gives at least one nonzero left-invariant unseen direction in that mode. In detail the orthogonal complement of the reachable subspace \(\operatorname{span}\{b,Fb\}\) is invariant under \(F^T\), by Cayley–Hamilton, and the adjoint output of a vector in it vanishes for all times. Multiplication by any one eigenfunction at that \(\lambda\) gives an unobservable PDE state. Its evolved datum remains nonzero by invertibility of the finite matrix exponential. Thus the original null-control task fails at every positive time.

Assume (4). The determinant in (4) is a nonzero rational function of \(\lambda\), with no zero or pole on the Dirichlet spectrum. A nonzero rational function is bounded below in modulus by a reciprocal power of \(\lambda\) at large real \(\lambda\). Including the finitely many low spectral values and using the polynomial upper bound on the entries in (1) gives constants \(c,m>0\) such that
$$
|b(\lambda)^T v|^2+|b(\lambda)^T F(\lambda)^T v|^2
\ge c(1+\lambda)^{-m}|v|^2
\quad(\lambda\in\sigma(L)).
\tag{5}
$$
This uses \(\sigma_{\min}(M)\ge|\det M|/\|M\|\) for a square \(2\times2\) matrix \(M\), here with rows \(b^T,b^TF^T\). Assumptions on a gap between evolution eigenvalues are unnecessary.

For the finite spectral band \(\lambda\le\Lambda\), use a time \(s_0=(1+\Lambda)^{-1}\) and write \(f(\tau)=b^T e^{\tau s_0F^T}v\) on \([0,1]\). It solves the scalar second-order ODE given by the characteristic polynomial of \(s_0F\), with initial pair \((b^Tv,s_0 b^TF^Tv)\). The two characteristic coefficients stay in a fixed compact rectangle, since \(\|F(\lambda)\|\le C(1+\lambda)\). Over this rectangle the \(L^2(0,1)\) Gram matrix for the two scalar solutions with initial pairs \((1,0),(0,1)\) is continuous and positive definite. A linear combination with zero \(L^2\) norm is the identically zero solution and has zero initial pair. The smallest Gram eigenvalue thus has a strictly positive minimum. Rescaling time and using (5) yields
$$
\int_0^{s_0}|b(\lambda)^T e^{sF(\lambda)^T}v|^2\,ds
\ge c s_0\big(|b(\lambda)^Tv|^2+s_0^2|b(\lambda)^TF(\lambda)^Tv|^2\big)
\ge c(1+\Lambda)^{-m-3}|v|^2 .
\tag{6}
$$

Apply the scalar Dirichlet spectral inequality to the adjoint's **scalar output** at each time. Its full-domain squared norm is exactly the sum of the squared scalar mode outputs, by orthogonality, and restriction to \(\omega\) loses at most \(C e^{C\sqrt{\Lambda}}\). By (6) and (3), the finite-dimensional projection of the actual control system onto \(\lambda\le\Lambda\) can be brought to zero in time \(s_0\) by a control of norm
$$
\|u\|_{L^2((0,s_0)\times\omega)}\le e^{C_1\sqrt{\Lambda}}\|Z(0)\| ,
\tag{7}
$$
for \(\Lambda\) sufficiently large. Here the polynomial power from (6) is absorbed in the exponential. This is finite-dimensional observability duality for that projected system, still using the same \(L^2(\omega)\) actuator. [Scalar spectral inequality, author's statement](https://www.uphf.fr/evenements/sites/www.univ-valenciennes.fr.evenements/files/stability-systems-conference-2016/robbiano.pdf#page=2).

## 3. Return to the full horizon and the original variables

For any \(T>0\), let \(\Lambda_j=4^j\Lambda_0\), and let \(\delta_j=K/\sqrt{\Lambda_j}\). Choose \(\Lambda_0\) large so \(\sum_{j\ge0}2\delta_j<T/2\), \(\delta_j\le1\), and \(s_{0,j}=(1+\Lambda_j)^{-1}\le\delta_j\). In each active window of duration \(\delta_j\), use (7) during its initial \(s_{0,j}\) and zero input afterwards. The low modes vanish through the rest of that block. Let \(Z_j\) denote the state at the start. Duhamel's formula and the uniform bounds on the input and the semigroup give a bound \(e^{C_2\sqrt{\Lambda_j}}\|Z_j\|\) on the norm at the end of the active window, with \(C_2\) independent of \(j,K,\Lambda_0\). For the following passive window of length \(\delta_j\), (3) applies with \(\lambda>\Lambda_j\); the remaining frequencies decay by at least the factor \(e^{(C_0-\alpha\Lambda_j)\delta_j}\). Choose \(K\) so large that the combined effect is bounded by \(e^{-\beta\sqrt{\Lambda_j}}\), for a fixed \(\beta>C_1+1\), increasing \(\Lambda_0\) if necessary.

It follows that \(\|Z_j\|\le e^{-\beta\sum_{i<j}\sqrt{\Lambda_i}}\|Z_0\|\). Since \(\sum_{i<j}\sqrt{\Lambda_i}=\sqrt{\Lambda_j}-\sqrt{\Lambda_0}\), the \(L^2\) norms of the controls on the active windows are summable by (7). The actual concatenated single control is in \(L^2((0,T)\times\omega)\). Strong continuity of \(Z\) and the bound on \(\|Z_j\|\) give zero at the accumulation time. The control is zero after that time. Equation (2) then also gives \(W=0\) for the entire final interval, even when \(B_e\ne0\). Thus the original terminal condition is met and all three components have a zero value at the prescribed \(T\).

If desired, \(\Lambda_0\) can be chosen of order \(T^{-2}\) for small \(T\), with \(K\) fixed. The same estimates then give a control norm \(C e^{C/T}\|Z_0\|\). The proof permits repeated eigenvalues and nonsymmetric diffusion, and diagonalizability of \(D\) was not used.

## 4. The elliptic pole under an unnormalized reading

Condition (1.3) in the source says \(A_{ee}\notin\sigma(L)\) because the original elliptic diffusion coefficient is one. If its unscaled wording is retained while allowing \(d\ne1\), the new class may include \(r(\lambda)=0\). At such a mode the elliptic equation becomes the constraint \(K_{ep}(\lambda)Z_j+B_eu_j=0\) independent of \(W_j\). If \(K_{ep}\ne0\), zero input and an initial pair violating that constraint give no continuous parabolic solution. If \(K_{ep}=0\ne B_e\), there is a localized input with \(u_j\not\equiv0\), since the eigenfunction cannot vanish on an open set. If both are zero, \(W_j\) is an arbitrary function and the corresponding parabolic ODE has a solution for each such choice, giving nonuniqueness even for zero input. Hence the original well-posedness contract for every prescribed initial pair and input fails at every such pole. The condition \(A_{ee}/d\notin\sigma(L)\) restores that contract, followed by the exact criterion (4).

For example on \((0,1)\) one may take \(D=\operatorname{diag}(1,1,1/2)\), \(A_{ee}=\pi^2/2\), \(A_{ep}=(1,0)\), \(D_{ep}=0\) and \(B=e_1\). The literal unscaled exclusion \(A_{ee}\notin\sigma(L)\) holds but the elliptic equation forces the first Dirichlet coefficient of the first parabolic field to be zero. An initial first eigenfunction has no solution for any control. This separates the two formulations even for diagonal positive diffusion.

**Prior scope and reuse.** The original Theorem 2.1 treats identity diffusion and the source §4 describes a block-diagonal extension. Lissy–Zuazua's wholly parabolic estimates, the 2023 work on non-diagonalizable diffusion, and Chen–Le Balc'h (2026) give polynomial finite-mode costs for wholly parabolic affine symbols with a constant observation matrix. Here (1) retains the true one-control map after the singular mass constraint and makes both the drift and the observation rational in the frequency. The rational determinant in (5) preserves polynomial uniformity; the original Dirichlet state and input are recovered in §§1 and 3. The remaining proof uses the standard scalar spectral inequality and low-mode control/passive-decay iteration. [Original text, p. 1033](https://www.numdam.org/item/10.1051/cocv/2016031.pdf#page=17), [wholly parabolic comparison](https://doi.org/10.3934/dcdss.2023086), [Chen–Le Balc'h, Proposition 3.4 and Theorem 1.1](https://arxiv.org/html/2610.31876v1), [standard iteration](https://doi.org/10.3934/dcdsb.2010.14.1465).
