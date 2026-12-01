# Peak distributions in shuffles of identical permutation cycles

[Research question card](../../../problems/enumeration/peak-distributions-in-shuffles-of-identical-permutation-cycles-b0187206-62a.md)

## Original problem

Give the exact ordinary peak-number distribution of shuffles-by-cycle of two identical order-isomorphic copies of every n-cycle sigma, in the sense of a closed explicit analogue of Theorem 1.12.

pi in S_{2n} whose two cycles standardize to sigma, uncolored unordered cycles, ordinary interior one-line peaks. Do not substitute all conjugacy class type (n,n) or the ordinary one-line shuffle of two cycles. Arbitrary n and sigma. General k is extra only.

[§5 Final remarks penultimate paragraph explicitly asks for ordinary peak-number counterpart to Theorem 1.12; §1 Def.1.1 & 1.8 and Thms 1.11/1.12 give underlying class.](https://arxiv.org/html/2611.15723v1#S5)

## Result

Peak distributions in shuffles of identical permutation cycles.

Let $\sigma\in S_n$ be an $n$-cycle and let $r=\operatorname{pk}(\sigma)$ be the number of ordinary interior peaks in its one-line form. For $k\geq1$, put $N=nk$ and let

$$
P_{n,r,k}(y)=\sum_{\pi\in\shuffle_c(\sigma^k)}y^{\operatorname{pk}(\pi)}.
$$

This only depends on $n,r,k$. Introduce

$$
A_m=[t^m]\frac{2\cdot4^r\,t^{r+1}(1+t)^{n-1-2r}}{(1-t)^{n+1}},\qquad
H_k(A)=[u^k]\left(\frac{1+u}{1-u}\right)^{A/2}.
$$

All $A_m$ are nonnegative even integers. With $z(t)=4t/(1+t)^2$, the exact specialization is

$$
\frac{(1+t)^{N+1}}{2(1-t)^{N+1}}\,z(t)P_{n,r,k}(z(t))
=\sum_{m\geq0} t^m H_k(A_m).
\tag{1}
$$

In particular, for $1\leq d\leq \lfloor (N+1)/2\rfloor$,

$$
[y^{d-1}]P_{n,r,k}(y)=\frac{2}{4^d}
[t^d]\,(1-t)^{N+2}(1+t)^{2d-N-2}
\sum_{m=0}^d H_k(A_m)t^m.
\tag{2}
$$

Other coefficients are zero. These are finite binomial formulas since for $A=2a>0$,

$$
H_k(2a)=\sum_{j=0}^{\min(a,k)}\binom aj\binom{a+k-j-1}{k-j},
$$

and $H_k(0)=0$ when $k>0$. In the original two-cycle case $H_2(A)=A^2/2$. Equivalently, the peak counting polynomial for two identical cycles is exactly one-half the peak counting polynomial for ordinary shuffles of their two disjoint one-line copies. For example, the identical two-cycle law for $\sigma=21$ is $1+2y$, the three-cycle law at $r=0$ is $1+6y+3y^2$, and at $r=1$ it is $4y+6y^2$.

## Proof and verification

**Original question.** Ron M. Adin, Sergi Elizalde, Ira M. Gessel and Yuval Roichman, *Shuffles of permutations in cycle form*, [arXiv:2611.15723v1 §5](https://arxiv.org/html/2611.15723v1#S5), asks for an analogue of Theorem 1.12 for other descent-determined statistics, explicitly naming the number of peaks. The host for Theorem 1.12 comprises the permutations with exactly two cycles standardizing to the same given cycle \(\sigma\). The result below treats that peak question and all multiplicities \(k\).

## 1. Closed answer

Let \(\sigma\in S_n\) be an \(n\)-cycle and let \(r=\operatorname{pk}(\sigma)\) be the number of ordinary interior peaks in its one-line form. For \(k\geq1\), put \(N=nk\) and let
\[
P_{n,r,k}(y)=\sum_{\pi\in\shuffle_c(\sigma^k)}y^{\operatorname{pk}(\pi)}.
\]
This only depends on \(n,r,k\). Introduce
\[
A_m=[t^m]\frac{2\cdot4^r\,t^{r+1}(1+t)^{n-1-2r}}{(1-t)^{n+1}},\qquad
H_k(A)=[u^k]\left(\frac{1+u}{1-u}\right)^{A/2}.
\]
All \(A_m\) are nonnegative even integers. With \(z(t)=4t/(1+t)^2\), the exact specialization is
\[
\frac{(1+t)^{N+1}}{2(1-t)^{N+1}}\,z(t)P_{n,r,k}(z(t))
=\sum_{m\geq0} t^m H_k(A_m).
\tag{1}
\]
In particular, for \(1\leq d\leq \lfloor (N+1)/2\rfloor\),
\[
[y^{d-1}]P_{n,r,k}(y)=\frac{2}{4^d}
[t^d]\,(1-t)^{N+2}(1+t)^{2d-N-2}
\sum_{m=0}^d H_k(A_m)t^m.
\tag{2}
\]
Other coefficients are zero. These are finite binomial formulas since for \(A=2a>0\),
\[
H_k(2a)=\sum_{j=0}^{\min(a,k)}\binom aj\binom{a+k-j-1}{k-j},
\]
and \(H_k(0)=0\) when \(k>0\). In the original two-cycle case \(H_2(A)=A^2/2\). Equivalently, the peak counting polynomial for two identical cycles is exactly one-half the peak counting polynomial for ordinary shuffles of their two disjoint one-line copies. For example, the identical two-cycle law for \(\sigma=21\) is \(1+2y\), the three-cycle law at \(r=0\) is \(1+6y+3y^2\), and at \(r=1\) it is \(4y+6y^2\).

## 2. The enriched character and even Adams operations

Use the monomial and fundamental bases of \(\mathrm{QSym}\), with
\(F_{n,D}=\sum_{S\supseteq D}M_{\operatorname{comp}(S)}\).
For a composition \(\alpha\), the coproduct of \(M_\alpha\) is the sum over all cuts of its successive parts, including empty parts on either side of the cut. Let \(*\) be convolution of scalar-valued functionals for this coproduct and let \(\epsilon\) be the counit. Define two functionals by
\[
\zeta_+(M_\alpha)=\begin{cases}1&\ell(\alpha)\leq1,\\0&\text{otherwise},\end{cases}
\qquad
\zeta_-(M_\alpha)=(-1)^{|\alpha|-\ell(\alpha)}.
\]
The first is evaluation at a one-letter unit alphabet, so it is a character. Deconcatenation gives \(\zeta_+^{-1}(M_\alpha)=(-1)^{\ell(\alpha)}\), since for nonempty \(\alpha\) the final piece that survives \(\zeta_+\) has either zero or one part and the terms cancel. Consequently \(\zeta_-\) is the convolution inverse composed with the degree-sign automorphism, so it also is a character. On \(F_{n,D}\), the first takes value one exactly for \(D=\varnothing\), the second exactly for \(D=[n-1]\). The second assertion follows by summing \((-1)^{n-1-|S|}\) over \(S\supseteq D\). Thus these characters describe one positive or one negative label in the enriched chain convention.

For \(m\geq0\), set \(\phi_m=(\zeta_-*\zeta_+)^{*m}\) with zeroth power \(\epsilon\). This is a character. By splitting the chain of positions into consecutive intervals assigned to its successive signed labels, \(\phi_m(F_{n,\operatorname{Des}\tau})\) equals the number of weakly increasing signed assignments of a permutation \(\tau\) to
\[
-1<+1<-2<+2<\cdots<-m<+m,
\]
with equality at a positive label allowed only on an ascent and equality at a negative label allowed only on a descent. Across two distinct signed labels any relation on the adjacent entries of \(\tau\) is permitted. This description follows directly from the coproduct of the fundamental basis by chain cuts, or by expanding the monomial formula above.

Let \(\psi_j\) scale exponents by \(j\), so \(p_j[F]=\psi_j(F)\) in the relevant symmetric-on-quasisymmetric plethysm. In the monomial basis it sends \(M_\alpha\) to \(M_{j\alpha}\). It is a coalgebra map for deconcatenation and preserves \(\zeta_+\). For odd \(j\), it preserves \(\zeta_-\). For even \(j\), \(\zeta_-\circ\psi_j(M_\alpha)=(-1)^{\ell(\alpha)}=\zeta_+^{-1}(M_\alpha)\). Hence
\[
\phi_m\circ\psi_j=
\begin{cases}
\phi_m,&j\ \text{odd},\\
\epsilon,&j\ \text{even}.
\end{cases}
\tag{3}
\]
No symmetry of an individual fundamental function has been used.

For \(B=F_{n,\operatorname{Des}\sigma}\), [the source's Theorem 1.11](https://arxiv.org/html/2611.15723v1#S1.Thmtheorem11) gives the exact descent-series \(h_k[B]\) of \(\shuffle_c(\sigma^k)\). The complete homogeneous identity is
\(\sum_{k\geq0}h_k[B]u^k=\exp(\sum_{j\geq1}\psi_j(B)u^j/j)\).
Applying the character and using \(n>0\) in (3) gives
\[
\sum_{k\geq0}\phi_m(h_k[B])u^k
=\exp\left(\phi_m(B)\sum_{j\ \mathrm{odd}}\frac{u^j}{j}\right)
=\left(\frac{1+u}{1-u}\right)^{\phi_m(B)/2}.
\tag{4}
\]
For \(n=1\), the class is the singleton identity of length \(k\). The same equations hold either directly from enriched assignments to a chain of all ascents, or from \(h_k[F_{1,\varnothing}]=h_k\). The two-cycle comparison follows from \(\phi_m(h_2[B])=\phi_m(B)^2/2\) and the fundamental shuffle product \(B^2\) for ordinary shuffles of disjoint one-line inputs. The injective peak transform below then gives equality of peak polynomials with the claimed factor.

## 3. Peak specialization and finite inversion

For a permutation of length \(n\) with \(r\) interior peaks, a fixed grouping into consecutive blocks of constant absolute value allows exactly two choices of signs in each block with no peak strictly inside. Within a block the negative labels first require descents and the positive labels last require ascents. In a valley-shaped block the turning entry can carry either sign; the same statement at an endpoint covers a monotone block and a singleton. A peak inside a block makes the grouping impossible. Equivalently, in the list of possible cuts between consecutive positions, each interior peak requires at least one of the immediately adjacent two cuts. These pairs of cuts are disjoint, since interior peaks cannot be adjacent. Accordingly the number of valid blockings by number of blocks is encoded by
\[
V(s)=s(2s+s^2)^r(1+s)^{n-1-2r}.
\]
For \(b\) selected blocks, the choice of ordered distinct absolute values contributes \(\binom m b\), and signs contribute \(2^b\). Since \(\sum_{m\geq0}\binom mb t^m=t^b/(1-t)^{b+1}\), the ordinary series of the resulting numbers over \(m\) is \(V(2t/(1-t))/(1-t)\). Simplifying yields exactly the \(A_m\) series in §1. Applying this to each permutation of length \(N\) proves (1) by (4), including the claimed dependence solely on \(n,r,k\). Because \(z(t)=4t+O(t^2)\), the peak polynomial is uniquely recoverable. For (2), taking the coefficient of \(y^d\) after solving (1) for \(yP_{n,r,k}(y)\) and setting \(y=z(t)\) uses the formal residue change
\[
\frac{dy}{y}=\frac{1-t}{1+t}\frac{dt}{t}.
\]
The factor \(y^{-d}\) contributes \(4^{-d}t^{-d}(1+t)^{2d}\). The product gives (2), in which terms \(m>d\) cannot contribute.

**Exact prior and scope.** The source supplies the descent plethysm. Stembridge's enriched \(P\)-partition character and the fundamental-basis shuffle rule are classical. [Gessel–Zhuang, Adv. Math. 375 (2020), 107370, arXiv:2001.00654v2 §§3 and 7](https://arxiv.org/html/2001.00654v2) give the relevant peak transforms for symmetric descent series and whole conjugacy types. The calculation (3) establishes the even-Adams cancellation on individual quasisymmetric inputs, and formulas (1)–(2) give the requested explicit single standardized cycle-type refinement, including arbitrary \(k\).

**Replay.** The companion `aegr_cycle_shuffle_peak_check.py` computes every actual unordered-block permutation, with its literal interior peak count, for 164 choices of standardized cycle and multiplicity comprising 94,028 shuffles. It includes every \(n\)-cycle through \(n=6\) at \(k=2\) (the trivial singleton case is tested at \(k=4\)), cases with \(k=3,4\), and direct ordinary-shuffle comparisons through \(n=5\).
