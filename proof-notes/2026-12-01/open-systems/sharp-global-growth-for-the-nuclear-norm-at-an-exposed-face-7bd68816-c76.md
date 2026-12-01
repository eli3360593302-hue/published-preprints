# Sharp global growth for the nuclear norm at an exposed face

[Research question card](../../../problems/open-systems/sharp-global-growth-for-the-nuclear-norm-at-an-exposed-face-7bd68816-c76.md)

## Original problem

Let n1,n2 be positive integers with n1 <= n2, let ||Z||_* be the sum of the singular values of Z in R^{n1 x n2}, and fix (Xbar,Ybar) in gph partial||.||_*. Define gamma=gamma(Ybar) to be the largest singular value of Ybar strictly below 1, with gamma=0 if Ybar has no singular value strictly below 1; thus gamma<1. The proved global bound is ||X||_*-||Xbar||_*-<Ybar,X-Xbar> >= (1-gamma)/(5||X||_*) dist(X;(partial||.||_*)^{-1}(Ybar))^2 for every X in R^{n1 x n2}\{0}. Does the sharper global inequality ||X||_*-||Xbar||_*-<Ybar,X-Xbar> >= (1-gamma)/(2||X||_*) dist(X;(partial||.||_*)^{-1}(Ybar))^2 hold for every X in R^{n1 x n2}\{0}?

[Section (conjecture)](https://arxiv.org/abs/2402.05215)

## Result

, Tran T. A. Nghia, [arXiv:2402.05215v2](https://arxiv.org/html/2402.05215v2#S4), Remark 4.3, [SIAM J. Optim. 35 (2025), 927–958](https://doi.org/10.1137/24M1637532). For every real $n_1\times n_2$ matrix $X\ne0$ and every $(\bar X,Y)\in\operatorname{gph}\partial\|\cdot\|_*$, the proposed denominator $2\|X\|_*$ holds. The numerical factor $1/2$ is optimal, even for each fixed subdominant singular value $\gamma\in[0,1)$ in the $2\times 2$ class.

## Proof and verification

**Scope.** Tran T. A. Nghia, [arXiv:2402.05215v2](https://arxiv.org/html/2402.05215v2#S4), Remark 4.3, [SIAM J. Optim. 35 (2025), 927–958](https://doi.org/10.1137/24M1637532). For every real $n_1\times n_2$ matrix $X\ne0$ and every $(\bar X,Y)\in\operatorname{gph}\partial\|\cdot\|_*$, the proposed denominator $2\|X\|_*$ holds. The numerical factor $1/2$ is optimal, even for each fixed subdominant singular value $\gamma\in[0,1)$ in the $2\times 2$ class.

By subgradient equality, the left-hand side is $\Delta(X)=\|X\|_*-\langle Y,X\rangle$. Rotate to a full SVD basis for $Y$. The leading unit-singular-value block is $I_p$, the remaining rectangular block $W$ has operator norm $\gamma$, and the inverse subdifferential $K=(\partial\|\cdot\|_*)^{-1}(Y)$ is the embedded $p\times p$ positive semidefinite cone, as in Lemma 4.1, formula (4.4). Equivalently each normalized rank-one term of an SVD that attains equality $\langle Y,X\rangle=\|X\|_*$ must have its left and right vectors entirely in the unit blocks and identical there. This also handles $p=0$, with $K=\{0\}$, and $p=n_1$, with $\gamma=0$ and any right null columns outside the leading block.

## Rank-one atom

For $A=ab^\top$ with $\|a\|=\|b\|=1$, write $a=(u,a')$ and $b=(v,b')$ at the block split. Put $P=\|u\|\,\|v\|$, $c=u\cdot v$, and $\lambda=(P+c)/2$. The projection onto $K$ keeps only the PSD projection of the leading block. Indeed outside that block and in its skew-symmetric part all contributions are orthogonal in Frobenius norm; the projection of its symmetric part is its positive spectral part. The symmetric matrix $(uv^\top+vu^\top)/2$ has at most one positive eigenvalue and its positive part has squared norm $\lambda^2$. To see the formula on a two-dimensional span, the eigenvalues are $(c+P)/2$ and $(c-P)/2$ by trace and determinant. If the vectors are dependent or one is zero, the same positive-part formula follows directly. For the empty leading block take $\lambda=0$. It follows by the orthogonal positive-negative decomposition that
\[
 \operatorname{dist}_F(A,K)^2=1-\lambda^2.
\]
The other block obeys $a'^\top W b'\le\gamma\sqrt{1-\|u\|^2}\sqrt{1-\|v\|^2}\le\gamma(1-P)$ by Cauchy–Schwarz for the two unit vectors of nonnegative lengths. Since $0\le\lambda\le P\le1$ and $c\le\lambda$,
\[
 \langle Y,A\rangle=c+a'^\top Wb'
 \le \lambda+\gamma(1-\lambda).
\]
Hence $\Delta(A)=1-\langle Y,A\rangle\ge(1-\gamma)(1-\lambda)\ge \tfrac12(1-\gamma)\operatorname{dist}_F(A,K)^2$.

## Convex combination and exact scalar envelope

Let $S=\|X\|_*>0$ and express $X/S$ using the SVD as a convex combination $\sum_i w_i A_i$ of normalized rank-one atoms, with $w_i$ the singular values divided by $S$. The deficit is affine on this representation: $\Delta(X)/S=\sum_i w_i\Delta(A_i)$ because the SVD preserves nuclear mass. The squared distance to the closed convex cone $K$ is convex (take the convex sum of the individual projections and apply norm Jensen), and scales quadratically under positive scalings. Thus
\[
 \Delta(X)\ge \frac{1-\gamma}{2S}\operatorname{dist}_F(X,K)^2.
\]
More precisely, put $d=\Delta(X)/((1-\gamma)S)$. The atom comparison gives $\sum_i w_i\lambda_i\ge\max(0,1-d)$. The squared-distance Jensen bound and scalar Jensen for $\lambda_i^2$ give
\[
 \operatorname{dist}_F(X,K)^2/S^2
 \le 1-\sum_i w_i\lambda_i^2
 \le 1-\max(0,1-d)^2.
\]
For every $d=\tau\in[0,1]$ and every fixed $\gamma\in[0,1)$ this latter envelope is attained by $Y=\mathrm{diag}(1,\gamma)$, $\bar X=e_1e_1^\top$, and $X=aa^\top$ with $a=(\sqrt{1-\tau},\sqrt{\tau})$. In fact $\|X\|_*=1$, $\Delta(X)=(1-\gamma)\tau$ and $\operatorname{dist}_F(X,K)^2=2\tau-\tau^2$. As $\tau\downarrow0$, $\Delta(X)S/[(1-\gamma)\operatorname{dist}_F(X,K)^2]=1/(2-\tau)\downarrow1/2$. This proves uniform optimality and pays all matrix sizes.

## Source scope

The arXiv-v2 §4 Remark 4.3 states the conjecture after (4.9) and reports $2\times2$ and some restricted higher-dimensional positive cases. The published SIAM metadata and author bibliography were checked; the full quantified conjecture is quoted by its verified arXiv locator. [Fadili–Nghia–Phan](https://arxiv.org/abs/2308.09224) address local strong-minimum conditions and inverse-subdifferential geometry; [Cui–Hoheisel–Nghia–Sun](https://arxiv.org/abs/2409.13118) address regularized-solution stability. They do not give the stated global exact constant in the checked versions. Exact source, author, expected constant, rank-one exposure, and GitHub/Lean searches found no stated general proof in accessible sources. The known normal-cone identification is reused, while the rank-one projection and mass-preserving Jensen argument prove the global bound.
