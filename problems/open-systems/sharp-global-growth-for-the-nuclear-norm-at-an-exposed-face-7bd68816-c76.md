# Sharp global growth for the nuclear norm at an exposed face

[Read the full proof](../../proof-notes/2026-12-01/open-systems/sharp-global-growth-for-the-nuclear-norm-at-an-exposed-face-7bd68816-c76.md)

**Independently checked answer**

## Original problem

Let n1,n2 be positive integers with n1 <= n2, let ||Z||_* be the sum of the singular values of Z in R^{n1 x n2}, and fix (Xbar,Ybar) in gph partial||.||_*. Define gamma=gamma(Ybar) to be the largest singular value of Ybar strictly below 1, with gamma=0 if Ybar has no singular value strictly below 1; thus gamma<1. The proved global bound is ||X||_*-||Xbar||_*-<Ybar,X-Xbar> >= (1-gamma)/(5||X||_*) dist(X;(partial||.||_*)^{-1}(Ybar))^2 for every X in R^{n1 x n2}\{0}. Does the sharper global inequality ||X||_*-||Xbar||_*-<Ybar,X-Xbar> >= (1-gamma)/(2||X||_*) dist(X;(partial||.||_*)^{-1}(Ybar))^2 hold for every X in R^{n1 x n2}\{0}?

[Section (conjecture)](https://arxiv.org/abs/2402.05215)

## Result

, Tran T. A. Nghia, [arXiv:2402.05215v2](https://arxiv.org/html/2402.05215v2#S4), Remark 4.3, [SIAM J. Optim. 35 (2025), 927–958](https://doi.org/10.1137/24M1637532). For every real $n_1\times n_2$ matrix $X\ne0$ and every $(\bar X,Y)\in\operatorname{gph}\partial\|\cdot\|_*$, the proposed denominator $2\|X\|_*$ holds. The numerical factor $1/2$ is optimal, even for each fixed subdominant singular value $\gamma\in[0,1)$ in the $2\times 2$ class.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
