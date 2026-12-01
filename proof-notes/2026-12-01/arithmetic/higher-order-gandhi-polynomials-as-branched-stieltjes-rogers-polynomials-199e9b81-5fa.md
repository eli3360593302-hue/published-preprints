# Higher-order Gandhi polynomials as branched Stieltjes–Rogers polynomials

[Research question card](../../../problems/arithmetic/higher-order-gandhi-polynomials-as-branched-stieltjes-rogers-polynomials-199e9b81-5fa.md)

## Original problem

For every integer m>=1 and n>=1, let G_1^m=1 and G_n^m=(y+1)^(m+1)G_(n-1)^m-y^(m+1)G_(n-1)^m for n>=2. Put b_((m+1)k+j)=y+k for 0<=j<m and b_((m+1)k+m)=k+1 for k>=0. With down-step weights alpha_i=product_{j=i-m}^i b_j for i>=m, is the m-Stieltjes–Rogers polynomial S_n^(m)(alpha) identically y^m G_n^m?

All formal y and all original m,n; preserve n=1 and y=0. The m-Dyck paths are the original length (m+1)n nonnegative paths with rise +1 of weight 1 and fall -m originating at height i of weight alpha_i. For n=0 the path sum convention is 1; G_n was defined only from n=1.

[https://arxiv.org/pdf/1807.03271v2#page=138](https://arxiv.org/pdf/1807.03271v2#page=138)

## Result

Pétréolle–Sokal–Zhu Conjecture 16.1 holds for every $m\ge1$ and $n\ge1$, as a polynomial identity in $y$, with the pre-alphas and the consecutive $(m+1)$-tuple products exactly as printed. In particular, $y=1$ gives the corresponding higher-order Genocchi-number $m$-branched S-fraction. The $n=0$ path moment is 1.

## Proof and verification

**Scope.** Pétréolle–Sokal–Zhu Conjecture 16.1 holds for every \(m\ge1\) and \(n\ge1\), as a polynomial identity in \(y\), with the pre-alphas and the consecutive \((m+1)\)-tuple products exactly as printed. In particular, \(y=1\) gives the corresponding higher-order Genocchi-number \(m\)-branched S-fraction. The \(n=0\) path moment is 1.

**Original source.** [Pétréolle–Sokal–Zhu, arXiv:1807.03271v2, §16.1](https://arxiv.org/pdf/1807.03271v2#page=138), and [Memoirs AMS 291(1450)](https://doi.org/10.1090/memo/1450). The authors define \(G_1^{[m]}(y)=1\) and, for \(n\ge2\),
\[
 G_n^{[m]}(y)=(y+1)^{m+1}G_{n-1}^{[m]}(y+1)-y^{m+1}G_{n-1}^{[m]}(y).
\tag{1}
\]
The sequence of pre-alphas has \(m\) copies of \(y+k\) and then \(k+1\) in block \(k\ge0\). Write its entries as \(b_h\), indexed from zero. The printed fall weight at height \(h\ge m\) is
\[
 \alpha_h=\prod_{i=h-m}^{h}b_i.
\tag{2}
\]
The \(m\)-Stieltjes–Rogers polynomial \(S_n^{(m)}(\alpha)\) counts the weighted excursions from height zero to zero in \((m+1)n\) steps, staying nonnegative and using rises \(+1\) of weight 1 and falls \(-m\) of weight \(\alpha_h\) at the departure height. This is the §2.2 definition, so the target is \(S_n^{(m)}(\alpha)=y^mG_n^{[m]}(y)\) for \(n\ge1\).

## The original excursion weights as a product of two bidiagonal matrices

Work first over the rational function field \(K=\mathbb Q(y)\). Put \(g_0=1\), \(g_h=\prod_{i=0}^{h-1} b_i\) for \(h\ge1\). Multiply each old edge weight from height \(h\) to height \(k\) by \(g_k/g_h\). The ratios telescope along every excursion, so the total weight is unchanged. A rise now has weight \(g_{h+1}/g_h=b_h\), and a fall has weight
\[
 \alpha_h g_{h-m}/g_h=b_h .
\tag{3}
\]
Thus both allowed choices have the single weight \(b_h\) of their departure height.

At time residue \(j\) modulo \(m+1\), every reachable height has residue \(j\), since both changes \(+1,-m\) are \(1\) modulo \(m+1\). Write the height as \((m+1)k+j\), where \(k\ge0\) and \(0\le j\le m\).

- For \(0\le j<m\), a rise keeps \(k\) and a fall decreases \(k\) by one. The fall is legal exactly when \(k\ge1\). Each step weighs \(y+k\) by (3).
- At \(j=m\), the fall keeps \(k\) and the rise increases \(k\) by one, both legal for every \(k\ge0\). Each step weighs \(k+1\).

Use row-to-column step matrices. The first \(m\) phases all have the lower bidiagonal matrix \(L\) with \(L_{kk}=y+k\), \(L_{k,k-1}=y+k\) for \(k\ge1\). The last phase has the upper bidiagonal matrix \(U\) with \(U_{kk}=U_{k,k+1}=k+1\). One full period is therefore \(L^mU\), and
\[
 S_n^{(m)}(\alpha)=\bigl((L^m U)^n\bigr)_{00}\qquad(n\ge0).
\tag{4}
\]
Only finitely many heights can occur in paths of any fixed length, so each entry of the relevant powers is a finite sum.

## The Gandhi operator in a falling-factorial basis

Set \(M f(z)=(y+z)f(z)\) and \(\Delta f(z)=f(z+1)-f(z)\). On \(K[z]\), let
\[
 \mathscr R=M^m\circ\Delta\circ M .
\]
Then \(\mathscr R 1=(y+z)^m\), and the recurrence (1) gives
\[
 \mathscr R^n1=(y+z)^m G_n^{[m]}(y+z)\quad(n\ge1).
\tag{5}
\]
Indeed, applying \(\mathscr R\) to the previous right side first multiplies by \(y+z\), then subtracts the unshifted from the shifted polynomial, then multiplies by \((y+z)^m\).

Let \(p_0(z)=1\) and \(p_k(z)=z(z-1)\cdots(z-k+1)\) for \(k\ge1\). Then
\[
 M p_k=(y+k)p_k+p_{k+1},\qquad \Delta p_k=k p_{k-1},
\]
where \(\Delta p_0=0\). Write \(A\) and \(B\) for these row representations of \(M,\Delta\), respectively. In particular \(A_{kk}=y+k\), \(A_{k,k+1}=1\), \(B_{k,k-1}=k\). The row matrix of \(\mathscr R\) is \(AB A^m\), since row vectors act first on \(A\), then \(B\), then \(A^m\). Evaluation at \(z=0\) picks exactly the coefficient of \(p_0\), so (5) yields
\[
 y^mG_n^{[m]}(y)=\bigl((AB A^m)^n\bigr)_{00}\quad(n\ge1).
\tag{6}
\]
Write its transpose as \((A^{\mathsf T})^m(AB)^{\mathsf T}\). The matrix \(AB\) has diagonal \(k+1\) and lower entry \((AB)_{k,k-1}=k(y+k)\). Put \(D_0=1\), \(D_k=\prod_{s=1}^k(y+s)^{-1}\) and let \(D\) be the diagonal matrix with these entries. Conjugation gives
\[
 D^{-1}A^{\mathsf T} D=L,\qquad D^{-1}(AB)^{\mathsf T}D=U.
\tag{7}
\]
For the first relation, its subdiagonal becomes \(D_{k-1}/D_k=y+k\), and the diagonal is unchanged. For the second relation, the superdiagonal becomes \((k+1)(y+k+1)D_{k+1}/D_k=k+1\), again with its diagonal unchanged. All matrix transpositions and products are valid row and column finite operations here. A transpose and diagonal conjugation preserve the \(00\) entry of each power. Therefore (4) and (6) agree.

The proof used \(K\) for convenience in height and basis conjugations. Both sides of the resulting identity are polynomials over \(\mathbb Z\) in \(y\), so equality over \(\mathbb Q(y)\) gives the full formal identity and all values of \(y\), including the possible zeros of the intermediate gauges. This proves Conjecture 16.1.

## Checks and precedent

At \(n=1\), there is a single rise-\(m\)-then-fall excursion, with weight \(\alpha_m=y^m\). At \(n=2\), the system can be at \(k=0\) or \(k=1\) after the first period. A move \(1\to0\) during the first \(m\) phases of the second period may occur in any one of them. Their total weight is \(y^m(y+1)\sum_{i=0}^{m-1}(y+1)^i y^{m-1-i}\), plus the \(0\to0\to0\) weight \(y^{2m}\). The finite geometric identity gives \(S_2^{(m)}=y^m((y+1)^{m+1}-y^{m+1})\).

The supplied integer replay compares exact original weighted step sums with (1) for \(1\le m\le7\), \(1\le n\le9\), and \(y=-4,-1,0,1,2,6\). It is a finite diagnostic, independent of the factorization needed for the all-domain proof.

Equation (16.4) of the source proves \(m=1\). Its Theorem 13.1 and Corollary 13.3 use the same pre-alphas with products of \(m\) successive entries. The distinction from (2) is stated in the paragraph immediately after Conjecture 16.1. [Deb’s thesis, §4.1 p.104](https://discovery.ucl.ac.uk/id/eprint/10179955/1/BishalDeb_PhDThesis_Final.pdf#page=104) still cites Conjecture 16.1 for the higher-order extension, while [Deb–Sokal, arXiv:2212.07232](https://arxiv.org/abs/2212.07232) develop the classical continued fractions for \(D\)-permutations. The checked author records, exact GitHub issue/PR and code/Lean routes did not supply the full original higher-order identity. The present calculation uses the source's standard step convention and returns its particular \((m+1)\)-factor weights.
