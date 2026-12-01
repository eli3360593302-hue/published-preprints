# All-order asymptotics for bidirectionally confined lattice walks

[Research question card](../../../problems/enumeration/all-order-asymptotics-for-bidirectionally-confined-lattice-walks-7ff8f5e1-6a7.md)

## Original problem

Determine the asymptotic expansion of C_{d,n}/(2d)^n for every fixed positive integer dimension d, where C_{d,n} counts nearest-neighbor lattice walks starting at the coordinate-wise minimum and ending at the coordinate-wise maximum.

Coordinate repetitions are weak extrema. Each of 2d steps equiprobable, d fixed as n→∞. The first one-dimensional expression of Question 6.3 is an antecedent to clarify, not a separately counted target.

[§6 Question 6.3, PDF page 22, second expression; §5 Proposition 5.3 and Theorem 5.2 fix the model.](https://yufeizhao.com/research/bidirectional_ballot.pdf#page=22)

## Result

Every fixed positive integer $d$, every fixed truncation precision, and both parities of the walk length, for the actual weak endpoint extremum event in Zhao §5. In particular,

$$
\frac{C_{d,n}}{(2d)^n}
=\left(\frac dn\right)^d
\left(1-\frac{d(5d+3)}{6n}+O_d(n^{-2})\right).
\tag{1}
$$

Equations (5) and (9) below specify all higher coefficients by finite calculations.

## Proof and verification

Yufei Zhao’s [full 2009 author preprint, §6 Question 6.3, physical p.22](https://yufeizhao.com/research/bidirectional_ballot.pdf#page=22) requests the asymptotic expansions of \(B_n/2^n\) and \(C_{d,n}/(2d)^n\). The longer public draft contains this question, whereas the shorter [arXiv:0908.4442v1 and JNT version](https://arxiv.org/abs/0908.4442v1) omit it. [Hackl–Heuberger–Prodinger–Wagner, Ann. Comb. 20 (2016), Proposition 2.1 and Theorem 3](https://arxiv.org/pdf/1503.08790) give the fixed-height generating function and six terms in dimension one. We use their generating function and Zhao’s original interleaving to give explicit arbitrary-order coefficients for the fixed-dimensional expansion. The weaker error estimate in Zhao’s Conjecture 6.2 follows already from the one-dimensional result and Zhao's reduction and is not a separate resolution here.

**Scope.** Every fixed positive integer \(d\), every fixed truncation precision, and both parities of the walk length, for the actual weak endpoint extremum event in Zhao §5. In particular,
\[
\frac{C_{d,n}}{(2d)^n}
=\left(\frac dn\right)^d
\left(1-\frac{d(5d+3)}{6n}+O_d(n^{-2})\right).
\tag{1}
\]
Equations (5) and (9) below specify all higher coefficients by finite calculations.

## 1. Height series loses its negative-endpoint logarithm

Write \(q_n=C_{1,n}/2^n\) and \(Q(z)=\sum_{n\ge0}q_nz^n\). A walk counted by \(C_{1,n}\) begins at zero, remains in \([0,h]\) and ends at \(h\) for some \(h\ge0\). In the notation of Hackl et al. Proposition 2.1 its fixed-height generating function is \(2/(zU_{h+1}(1/z))\), where \(U_j\) is the second-kind Chebyshev polynomial. At \(z=\operatorname{sech}t\) with \(t>0\) small, the identity \(U_{h+1}(\cosh t)=\sinh((h+2)t)/\sinh t\) gives
\[
Q(z)=2\cosh t\,\sinh t\,\bigl(S(t)-\operatorname{csch}t\bigr),
\qquad S(t)=\sum_{m\ge1}\operatorname{csch}(mt).
\tag{2}
\]
By the parity of the fixed-height series the negative-endpoint formula is
\[
Q(-z)=2\cosh t\,\sinh t\,\bigl(2S(2t)-S(t)+\operatorname{csch}t\bigr).
\tag{3}
\]
These identities hold locally also for complex \(t\) with \(\Re t>0\).

The expansion \(1/\sinh y=2\sum_{j\ge0}e^{-(2j+1)y}\) gives the Mellin representation
\[
S(t)=\frac{1}{2\pi i}\int_{\Re s=2}
2\Gamma(s)(1-2^{-s})\zeta(s)^2\,t^{-s}\,ds,
\quad |\arg t|<\pi/2.
\tag{4}
\]
For positive \(t\) this follows by absolute summation and Mellin inversion of the exponential. The same integral and sum converge normally on compact subsets of this sector. For every closed proper subsector the gamma factor decays exponentially on vertical lines and the zeta factors have polynomial growth in a fixed vertical strip, so the contour can be shifted to any negative half-integer \(-L-1/2\). Its final integral is \(O_L(|t|^{L+1/2})\) in that subsector. The pole at \(s=1\) is double and its leading Laurent coefficient is \(1\), yielding \((\log(1/t)+c)/t\) for a constant \(c\). At \(s=0\), \(1-2^{-s}\) cancels the gamma pole. Negative even integers are regular by the zeta zeros. The remaining crossed poles are simple at negative odd integers, yielding odd positive powers of \(t\). Consequently \(2S(2t)-S(t)\) has leading term \(-(\log 2)/t\), with the logarithm and \(c/t\) both cancelled. Its other terms are again odd positive powers. Multiplication by the odd analytic factor \(2\cosh t\,\sinh t\) therefore leaves only even powers of \(t\) near the negative endpoint. The \(\operatorname{csch}t\) corrections in (2) and (3) are analytic after multiplication.

Put \(\delta=1-z\), and let \(T=T(\delta)\) be the analytic germ defined by \(\cosh\sqrt T=1/(1-\delta)\), \(T(0)=0\). The inverse function theorem applies because the derivative of \(\cosh\sqrt T\) at zero is \(1/2\), so \(T=2\delta+O(\delta^2)\). Thus \(t=\sqrt T\) takes every closed proper dented sector around \(\delta=0\) into a closed proper subsector of \(|\arg t|<\pi/2\). Define
\[
\ell_j=[\delta^j]\frac{\sinh(2\sqrt{T(\delta)})}{2\sqrt{T(\delta)}}.
\]
The sole logarithm after (2), to any fixed endpoint precision, is \(\bigl(\sum_j\ell_j\delta^j\bigr)\log(1/\delta)\), since \(\log(1/t)=\tfrac12\log(1/\delta)-\tfrac12\log(T/\delta)\). Formula (3) has only integer Taylor powers to any finite precision.

For the coefficient return, \(Q\) is analytic on \(\mathbb C\setminus((-\infty,-1]\cup[1,\infty))\). Indeed the variable \(w=z/(1+\sqrt{1-z^2})\), with the branch at zero, satisfies \(z=2w/(1+w^2)\) and \(|w|<1\) there. It cannot cross the unit circle except on the omitted real rays. Each summand is a common prefactor times \(w^{h+2}/(1-w^{2h+4})\); exponential decay in \(h\) on compact sets gives normal convergence. The germ at \(z=0\) is the original enumerative series. Apply the standard [dented-contour coefficient transfer of Flajolet–Odlyzko](https://doi.org/10.1137/0403019) at the two endpoints. To see the order explicitly, for truncation at \(\ell_J\) one may deduct the logarithms through \(\ell_{J+1}\) first. These are analytic near \(-1\). Deduct an ordinary polynomial matching the remaining two analytic jets through degree \(J+1\) at their respective endpoints by Hermite interpolation. Shifting (4) far enough leaves an error \(O(|1\mp z|^{J+3/2})\) there in the proper sectors; unremoved logarithms at \(+1\) are \(O(|1-z|^{J+2}\log(1/|1-z|))\), also within that error. The two-endpoint contour gives \(O(n^{-J-5/2})\) for that remainder and the \(\ell_{J+1}\) term is \(O(n^{-J-2})\). The exact coefficient for \(n>j\) of \((1-z)^j\log(1/(1-z))\) is the \(j\)-fold finite difference of \(1/n\). It follows that, for every fixed \(J\ge0\),
\[
q_n=\sum_{j=0}^J \frac{(-1)^j j!\ell_j}{(n)_{\underline{j+1}}}
     +O_J(n^{-J-2}),\qquad
(n)_{\underline r}=n(n-1)\cdots(n-r+1).
\tag{5}
\]
In particular \(\ell_0=1,\ell_1=4/3,\ell_2=74/45\), giving \(q_n=1/n-4/(3n^2)+88/(45n^3)+O(n^{-4})\) as in the prior theorem. The relation \(B_n/2^n=q_{n-2}/4\), \(n\ge2\), also gives the complete first expansion asked in Question 6.3. Here we use the one-dimensional coefficients explicitly in the new fixed-\(d\) return.

## 2. Exact interleaving with a shifted occupancy law

Let \(P_{d,n}:=C_{d,n}/(2d)^n\). The walk chooses its coordinate uniformly at each step. Conditional on the vector \(A=(A_1,\ldots,A_d)\) of coordinate counts, the one-dimensional signs in those interleaved subsequences are independent fair signs. The original weak endpoint condition holds exactly when it holds in each coordinate. Thus Zhao’s Proposition 5.3 is
\[
P_{d,n}=\mathbb E_{A\sim\mathrm{Mult}(n;1/d,\ldots,1/d)}\prod_i q_{A_i}.
\]
Writing \(N=n+d\) and \(X_i=A_i+1\) in the sum gives the equivalent identity
\[
P_{d,n}
=\frac{d^d}{(n+1)(n+2)\cdots(n+d)}
 \mathbb E_{X\sim\mathrm{Mult}(N;1/d,\ldots,1/d)}
 \left[\boldsymbol1_{\min_iX_i\ge1}\prod_i f(X_i)\right],
\quad f(m)=m q_{m-1}.
\tag{6}
\]
This follows from the ratio of the two multinomial masses after the shift, which is \(d^d\prod_i X_i/(n+1)\cdots(n+d)\). The origin convention \(q_0=1\) handles zero visits in the original \(n\)-step walk.

Let \(a_r\) be the formal coefficients defined by
\[
\sum_{r\ge0}a_r u^r
=\sum_{j\ge0}
 \frac{(-1)^j j!\ell_j u^j}{(1-u)(1-2u)\cdots(1-(j+1)u)} .
\tag{7}
\]
By (5), \(f(m)=\sum_{r=0}^R a_r m^{-r}+O_R(m^{-R-1})\) for every fixed \(R\). In particular \(a_0=1\), \(a_1=-1/3\), and \(a_2=13/45\).

For \(\boldsymbol k=(k_1,\ldots,k_d)\), write \(|\boldsymbol k|=\sum_i k_i\) and let \(M_{\boldsymbol k}(N)\) be the exact centered multinomial moment of \(\prod_i(X_i-N/d)^{k_i}\). It is the explicitly computable polynomial
\[
M_{\boldsymbol k}(N)=\left(\prod_i k_i!\right)
   [t_1^{k_1}\cdots t_d^{k_d}]
   \exp\!\left(N\left[\log\!\left(\frac{e^{t_1}+\cdots+e^{t_d}}{d}\right)
                         -\frac{t_1+\cdots+t_d}{d}\right]\right).
\tag{8}
\]
Its degree in \(N\) is at most \(\lfloor |\boldsymbol k|/2\rfloor\) because the series inside the square bracket has no constant or linear term.

Define \(E_{d,R}(N)\) by
\[
 \sum_{\substack{\boldsymbol r,\boldsymbol k\ge0\\
       |\boldsymbol r|+\lceil|\boldsymbol k|/2\rceil\le R}}
  \left(\prod_{i=1}^d a_{r_i}\binom{-r_i}{k_i}\right)
  d^{|\boldsymbol r|+|\boldsymbol k|}
  N^{-|\boldsymbol r|-|\boldsymbol k|} M_{\boldsymbol k}(N).
\tag{9}
\]
In this finite sum discard powers smaller than \(N^{-R}\). Then (6) is the same prefactor times \(E_{d,R}(n+d)+O_{d,R}(n^{-R-1})\). Expansion of these rational factors in \(1/n\) specifies the requested coefficients to order \(n^{-d-R}\).

For rigor, take the event \(|X_i-N/d|\le N/(2d)\) simultaneously. The complement has exponentially small probability for each fixed \(d\) by a binomial Chernoff bound, and the product in (6) is at most \(N^d\) there. On the event all \(X_i\) are positive for large \(N\). Use the expansion from (7) at each \(X_i\) and discard terms with \(|\boldsymbol r|>R\); the error is \(O_{d,R}(N^{-R-1})\) since each \(X_i\asymp_d N\). For the other terms expand \(\prod_i(1+(X_i-N/d)/(N/d))^{-r_i}\) in a joint Taylor polynomial through total degree \(2R+1\) on the cube \([-1/2,1/2]^d\). The absolute remainder is bounded by a constant times \(\sum_i |(X_i-N/d)/(N/d)|^{2R+2}\); its expectation is \(O_{d,R}(N^{-R-1})\) by (8) applied to each even one-coordinate moment. Each polynomial term can be averaged over all \(X\) at exponentially small cost, since the arguments are bounded for fixed \(d\). After averaging, (8) shows that omitted terms with \(|\boldsymbol r|+\lceil|\boldsymbol k|/2\rceil>R\) cannot contribute through \(N^{-R}\). This proves (9) and the claimed error.

At first order, (9) gives \(E_{d,1}(N)=1-d^2/(3N)\): terms with all \(r_i=0\) have \(k_i=0\), and the only other contributions have one \(r_i=1\) and all \(k_i=0\). Multiply by \(d^dn^{-d}(1-d(d+1)/(2n)+O_d(n^{-2}))\) in (6) to obtain (1). For \(d=2\), for example, the relative coefficients begin \(1-13/(3n)+679/(45n^2)\). The formulas include \(d=1\) without a separate parity rule.

## 3. Evidence and prior scope

The companion checker computes the inverse germ and all six published \(q_n\) coefficients exactly, tests the centered shift and occupancy return against literal coordinate walks, and verifies the displayed two-dimensional coefficients from the transfer. Zhao’s Proposition 5.3 already gives exact interleaving counts, and Hackl et al. Proposition 2.1 and Theorem 3 contain the one-dimensional generating function and the first six asymptotic coefficients. The additional conclusion for Question 6.3 is the explicit all-order procedure with its remainder for every fixed dimension. The Mellin cancellation explains why a parity contribution cannot reappear at any algebraic order.

The precise historical source and later official paper were inspected. Source/title and all-dimensional expansion queries on TrureTuring and GitHub Left to Solve had no same-scope result at the status check on 2026-12-01. Short arbitrary-d leading or first-error estimates directly derivable from the cited one-dimensional theorem do not supply the higher coefficients (9).
