# Bidirectional ballot probabilities with arbitrary fixed step biases

[Research question card](../../../problems/enumeration/bidirectional-ballot-probabilities-with-arbitrary-fixed-step-biases-628f1883-4d7.md)

## Original problem

For right-step bias p on the line, determine the probability of a bidirectional ballot walk. Also answer the same source's multidimensional analogue for independent nearest-neighbor steps with arbitrary fixed probabilities assigned to the 2d signed directions.

Original strict prefix and suffix inequalities in 1D. Original coordinate-wise weak minimum and maximum in dimension d, each step changes one coordinate and is independent. All fixed directional biases including zero or one.

[§6 Question 6.5, physical p22; strict bidirectional ballot prefix/suffix definition §1, weak d-confined analogue §5.](https://yufeizhao.com/research/bidirectional_ballot.pdf#page=22)

## Result

Exact formulas for every walk size and $0\le p\le1$, and all fixed nearest-neighbor direction laws in any finite dimension with the weak coordinate convention. The asymptotic equivalents below hold for all fixed biases, with the zero-event degeneracies stated explicitly. The same formulas give a sharp endpoint scale under negative drift.

## Proof and verification

**Original scope.** [Zhao, *Bidirectional Ballot Sequences, Random Walks, and a New Construction of MSTD Sets*, full public August 2009 author preprint, §6 Question 6.5, p.22](https://yufeizhao.com/research/bidirectional_ballot.pdf#page=22) asks for the probability of a bidirectional ballot walk with right-step probability \(p\), and its analogue for \(d\)-confined walks. Section 1 requires strictly positive sums for every nonempty prefix and suffix on the line. Section 5 imposes weak coordinate-wise endpoint extrema for the higher-dimensional analogue. The shorter arXiv/JNT text omits Question 6.5.

**Scope.** Exact formulas for every walk size and \(0\le p\le1\), and all fixed nearest-neighbor direction laws in any finite dimension with the weak coordinate convention. The asymptotic equivalents below hold for all fixed biases, with the zero-event degeneracies stated explicitly. The same formulas give a sharp endpoint scale under negative drift.

## 1. Exact finite probabilities

Let \(U_n(p)\) be the probability of the weak event, beginning at zero, staying nonnegative and ending at the running maximum of the whole path. Let \(B_n(p)\) be the strictly positive prefix-and-suffix probability. For \(n\ge2\) the strict event forces the first and last steps to be up; deleting them and subtracting 1 from the retained heights is a bijection to the weak event of length \(n-2\). Indeed every intermediate height lies between 1 and the final height minus 1, and these inequalities are equivalent to the strict event when the two up-steps are restored. Thus
\[
B_n(p)=p^2 U_{n-2}(p)\quad(n\ge2),\qquad B_0(p)=1,\quad B_1(p)=p.
\tag{1}
\]

Write \(u_{n,h}\) for the fair-step probability of remaining in \([0,h]\) and ending at \(h\). For \(0<p<1\), put \(q=1-p,\ \rho=2\sqrt{pq}\) and \(r=\sqrt{p/q}\). All paths ending at \(h\) have \((n+h)/2\) up-steps, so their biased weight is their fair weight multiplied by \(\rho^n r^h\). It follows that
\[
U_n(p)=\rho^n\sum_{h=0}^n r^h u_{n,h}.
\tag{2}
\]
If \(m=h+2\), the symmetric matrix with entries \(1/2\) at pairs of adjacent states \(0,\ldots,h\) and zero elsewhere has orthonormal sine eigenvectors with eigenvalues \(\cos(j\pi/m)\) for \(1\le j<m\). The product of their first and last entries is \(2(-1)^{j+1}\sin^2(j\pi/m)/m\). Hence
\[
u_{n,h}
=\frac2m\sum_{j=1}^{m-1}(-1)^{j+1}\sin^2(j\pi/m)\cos^n(j\pi/m).
\tag{3}
\]
At \(n=0\) the matrix power is the identity. At \(p=0\), \(U_n(p)=B_n(p)=\boldsymbol1_{n=0}\); at \(p=1\) both are always 1. Equations (1)–(3) also give an exact polynomial in \(p\) and \(q\) by multiplying the integer count \(2^n u_{n,h}\) by \(p^{(n+h)/2}q^{(n-h)/2}\) on the matching parity. Thus no radical or trigonometric evaluation is needed for exact rational computations. Equivalently \(2^n u_{n,h}\) is the endpoint entry of the \(n\)-th power of the ordinary path adjacency matrix.

## 2. Fixed-bias asymptotics

For \(p>1/2\), the probability of remaining weakly nonnegative for ever is \(1-q/p\) by the one-dimensional gambler's-ruin formula. The weak event is the intersection of nonnegative forward and reverse-prefix sums through all \(n\) steps (reverse the steps, preserving their signs). The corresponding tests through \(\lfloor n/2\rfloor\) steps use disjoint steps. The chance either prefix first fails after \(\lfloor n/2\rfloor\) is exponentially small, by the union over longer prefixes and
\(\Pr(S_k\le0)\le(2\sqrt{pq})^k\) from the Chernoff bound at \(\frac12\log(p/q)\). It follows that \(U_n(p)=(1-q/p)^2+O_p(e^{-c_p n})\), and by (1), \(B_n(p)=(2p-1)^2+O_p(e^{-c_p n})\). At \(p=1/2\), \(U_n(p)\sim 1/n\) and \(B_n(p)\sim 1/(4n)\), by Zhao's fair asymptotic. The more precise fixed-dimensional fair expansion is the separate Question 6.3.

For \(0<p<1/2\), set \(\lambda=-\log r=\tfrac12\log(q/p)\) and \(c_\lambda=\tfrac32(\pi^2\lambda^2)^{1/3}\). We prove
\[
\begin{split}
U_n(p)&\sim
  \frac{2\sqrt 2\,\pi^{5/6}}{\sqrt3}\,r^{-2}\lambda^{1/3}\,
  \rho^n n^{-5/6}e^{-c_\lambda n^{1/3}},\\
B_n(p)&\sim
  \frac{\pi^{5/6}}{\sqrt6}\lambda^{1/3}\,
  \rho^n n^{-5/6}e^{-c_\lambda n^{1/3}}.
\end{split}
\tag{4}
\]
In (2) use \(m=h+2\) and write
\(\Phi_n(m)=\lambda m+\pi^2 n/(2m^2)\).
The minimum is at \(M=(\pi^2 n/\lambda)^{1/3}\); its value is \(\frac32\lambda M\) and \(\Phi_n''(M)=3\lambda/M\).

Here is the uniform estimate needed for the lattice saddle. The operator norm bound in (3), or the symmetric matrix representation, gives \(0\le u_{n,h}\le e^{-\pi^2 n/(2m^2)}\) for all \(m\ge2\) and \(n\ge1\). For \(m\notin[M/2,2M]\), \(\Phi_n(m)-\Phi_n(M)\ge c n^{1/3}\) with \(c>0\) depending only on \(\lambda\), by rescaling with \(m/M\). Within that range \(\Phi_n''(m)\ge c'/M\). Thus the contribution outside \(|m-M|\le n^{1/6+\varepsilon}\), for a fixed \(0<\varepsilon<1/18\), is at most \(O(n)e^{-\Phi_n(M)-c'' n^{2\varepsilon}}\) apart from the common factors \(\rho^n r^{-2}\).

In the window, the terms with \(j=1\) and \(j=m-1\) in (3) agree on parity \(m\equiv n\bmod 2\), and off parity the probability is identically zero. Other terms are bounded in absolute total by \(\cos^n(2\pi/m)\) using the operator norm on the complementary eigenspaces. The ratio of that bound to the sum of the two leading terms tends to zero uniformly, since the leading endpoint amplitude is of order \(m^{-3}\) and the eigenvalue ratio loses \(e^{-c n/m^2}\). On the matching parity,
\[
r^h u_{n,h}=(1+o(1))\,r^{-2}\frac{4\pi^2}{M^3}
 e^{-\Phi_n(M)}\exp\!\left(-\frac{3\lambda}{2M}(m-M)^2\right)
\]
uniformly in the window. To check the errors, \(n\log\cos(\pi/m)=-\pi^2 n/(2m^2)+O(n/m^4)\), the sine amplitude tends to \(4\pi^2/M^3\), and the cubic Taylor error in \(\Phi_n\) is \(O(n^{-1/6+3\varepsilon})\).

The Gaussian sum on \(m\equiv n\bmod 2\) is asymptotic to \(\tfrac12\sqrt{2\pi M/(3\lambda)}\), independent of the translate of the parity lattice because its spacing after normalization tends to zero. This gives the first equivalent (4). The second follows by deleting the two endpoint steps, since \(p^2\rho^{-2}r^{-2}=1/4\). The same Riemann sums show that, conditional on either event at \(p<1/2\), an endpoint height \(H_n\) obeys \((H_n-M)/\sqrt{M/(3\lambda)}\Rightarrow\mathcal N(0,1)\); bounded shifts of the height and the length have zero effect on the normalized limit.

## 3. Arbitrary signed-coordinate probabilities

Let \(\alpha_i\ge0\) with \(\sum_i\alpha_i=1\) be the probabilities of choosing each coordinate and \(p_i\) the conditional plus bias. This parameterizes every i.i.d. nearest-neighbor law. With \(A\sim\operatorname{Mult}(n;\alpha_1,\ldots,\alpha_d)\) the exact answer is
\[
P_n=\mathbb E\prod_i U_{A_i}(p_i).
\tag{5}
\]
Each coordinate has independent signs conditional on the coordinate-choice sequence. Its projection has the required weak endpoint extrema if and only if its subsequence of moving steps satisfies the weak event. Thus (5) uses the exact original weak coordinate condition, also when a coordinate is unused.

Ignore coordinates with \(\alpha_i=0\). For \(p_i=0\) exactly zero moves there are possible on the event. Define \(I=\{i:\alpha_i>0,\ p_i>0\}\). Put \(\rho_i=2\sqrt{p_i(1-p_i)}\) if \(p_i<1/2\), and \(1\) otherwise. For \(i\in I\) specify \(K_i,\beta_i,c_i\) by
\[
\begin{array}{c|c|c|c}
 &K_i&\beta_i & c_i\\ \hline
0<p_i<1/2
 &2\sqrt2\,\pi^{5/6}r_i^{-2}\lambda_i^{1/3}/\sqrt3
 &5/6 & c_{\lambda_i}\\
p_i=1/2 &1&1&0\\
p_i>1/2 &(1-(1-p_i)/p_i)^2&0&0 .
\end{array}
\]
Let \(\Lambda=\sum_{i\in I}\alpha_i\rho_i\) and \(w_i=\alpha_i\rho_i/\Lambda\) for \(i\in I\) when \(\Lambda>0\). Then the full equivalent is
\[
P_n\sim\Lambda^n\prod_{i\in I}
       K_i(nw_i)^{-\beta_i}\exp\bigl(-c_i(nw_i)^{1/3}\bigr).
\tag{6}
\]
If \(I\) is empty then \(P_n=0\) for \(n\ge1\); always \(P_0=1\).

For proof of (6), (5) equals \(\Lambda^n\) times the expectation of \(\prod_{i\in I}g_i(A_i)\) under \(\operatorname{Mult}(n;w)\), with \(g_i(k)=U_k(p_i)/\rho_i^k\) and \(g_i(0)=1\). These functions lie in \([0,1]\), by (2) and \(r_i<1\) in the tilted case, and by their probability interpretation otherwise. Write \(D_i=A_i-nw_i\). On \(|D_i|\le n^{3/5}\) simultaneously, the one-dimensional equivalents are uniform as every argument tends to infinity, their power prefactors give the same \(1+o(1)\) ratio at their means, and the cube-root exponents change by \(O(n^{-2/3}\sum_i|D_i|)=o(1)\).

The event that some \(|D_i|>nw_i/2\) has probability \(O(e^{-\kappa n})\), and is negligible even after dividing by the product on the right of (6) without \(\Lambda^n\). On the remaining event, that normalized integrand is bounded by \(C\exp(C n^{-2/3}\sum_i|D_i|)\) for a constant depending only on the fixed law. This follows from the one-dimensional equivalents and the derivative bound for cube roots on proportional intervals. The square of the last exponential has bounded expectation: take the sum over the finitely many choices of signs for the absolute values and use the centered multinomial moment generating function. Its log for \(t_i=\pm 2C n^{-2/3}\) is \(O(n\max_i t_i^2)=O(n^{-1/3})\). Cauchy–Schwarz and concentration then show that the contribution with some \(|D_i|>n^{3/5}\) is \(o(1)\) after normalization. This pays the relative tail comparison even with the negative-drift stretched exponent.

## 4. Source comparison and exact replay

[Hackl–Heuberger–Prodinger–Wagner, Prop. 2.1](https://arxiv.org/pdf/1503.08790) give the fair fixed-height Chebyshev kernel, so the elementary all-finite bias weighting (2) is a direct return from known height coefficients. Zhao Prop. 5.3 gives the uniformly fair interleaving. [Bousquet–Mélou–Ponty, §4](https://dmtcs.episciences.org/articles/438) consider unequal jump magnitudes rather than Bernoulli probabilities on the same \(\pm 1\) jumps; their negative-drift result is at the exponential scale. [Durhuus–Ünel](https://arxiv.org/abs/2112.06570) obtain the related saddle scales and sharp equivalents for a height-weighted return-to-zero tree model. Here the kernel goes from the left endpoint to the right endpoint, both parity modes must be kept, and signed-coordinate allocation is mixed before taking the equivalent. The new return is (4)–(6) and the conditional endpoint law. At the status check no same-scope formula was found by exact source/terminology, TrureTuring, production and GitHub Left to Solve searches.

The companion `zhao_ballot_q65_bias_check.py` checks the strict/weak relation and the biased rational transfer against literal walks for all tested lengths, and compares the multidimensional interleaving to literal walks under unequal and degenerate exact rational laws. A separate deterministic spectral evaluation tracks the limiting prefactor under both parities. The finite and numerical checks are diagnostics; the asymptotic estimates are proved in Sections 2–3.
