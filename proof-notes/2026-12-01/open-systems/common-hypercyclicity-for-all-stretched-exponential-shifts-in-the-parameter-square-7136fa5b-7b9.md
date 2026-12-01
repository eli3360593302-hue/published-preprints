# Common hypercyclicity for all stretched-exponential shifts in the parameter square

[Research question card](../../../problems/open-systems/common-hypercyclicity-for-all-stretched-exponential-shifts-in-the-parameter-square-7136fa5b-7b9.md)

## Original problem

Is there one x for which every weighted backward shift in the family indexed by (a,b)∈(0,1]² has dense forward orbit?

X is c₀ or ℓᵖ for 1≤p<∞ as in the paper. Positive weights are fixed by w₁(a,b)⋯w_n(a,b)=exp(a nᵇ). Density is ordinary orbit density, and the same x must work for all (a,b).

[Costa Jr.–Ernst–Mestiri–Mouze, arXiv:2609.19219v1 Example2.4, §5.1 Question10.](https://arxiv.org/abs/2609.19219v1)

## Result

on each such Banach space over either field, the common hypercyclic vectors of the entire square form a dense $G_\delta$. We give a separate residual assertion for each space.

## Proof and verification

**Original task.** Costa Jr.–Ernst–Mestiri–Mouze, [arXiv:2609.19219v1, Q10 in §5.1](https://arxiv.org/html/2609.19219v1#S5.SS1), for the family from Remark 2.4. The operators are weighted backward shifts with products \(\prod_{k=1}^n w_k(a,b)=\exp(a n^b)\), \(0<a,b\le1\). The question is ordinary common hypercyclicity on each of \(c_0\) and \(\ell^p\) (\(1\le p<\infty\)). The diagonal example in Remark 2.4 uses the one-dimensional criterion. As noted there, the earlier Bayart–Costa–Menet method and the authors’ main sufficient criterion do not settle this full square. A title/author and structural search including GitHub and Lean did not locate a full-square answer.

**Scope.** on each such Banach space over either field, the common hypercyclic vectors of the entire square form a dense \(G_\delta\). We give a separate residual assertion for each space.

## Reduction to a compact rectangle and narrow intervals

Write \(A_{a,b}(m)=a m^b\), with \(A_{a,b}(0)=0\). The \(j\)-th coordinate after \(n\) shifts is
\[
(B_{a,b}^n x)_j=e^{A_{a,b}(n+j)-A_{a,b}(j)}x_{n+j},\qquad j\ge0.
\]
The individual weights are at most \(e\), by concavity, and continuous in the parameters in the square. For each fixed power, the joint map in parameters and vectors is continuous: check this first on finitely supported vectors and use the uniform norm bound \(e^n\). In particular for compact \(K\), finitely supported \(y\), tolerance \(\epsilon>0\) and time floor \(n_*\), the subset
\[
U(K,y,\epsilon,n_*)=\{x:\ \forall(a,b)\in K\ \exists n\ge n_*:\ \|B_{a,b}^n x-y\|<\epsilon\}
\]
is open. For a vector in this set, the parameter neighborhoods and accompanying vector neighborhoods obtained by joint continuity have a finite subcover in the parameter variable.

Fix \(K=[a_-,a_+]\times[b_-,1]\) with \(a_-,b_->0\), and a target supported in \(0,\ldots,L\). The estimate \(\|\cdot\|_X\le\|\cdot\|_1\) on the vectors under consideration works in every stated space. If \(y=0\), finite support vectors already imply density. Otherwise, choose a small \(\eta>0\) with \(\|y\|_1(e^\eta-1)<\epsilon/2\). Cover the \(a\)-interval by finitely many closed subintervals \(I\), narrow enough that \(|a-a_0|\max(1,L)<\eta/4\), where \(a_0\) is the right endpoint of the given \(I\). The sets \(U\) for these subrectangles are open, and their finite intersection is exactly the set for \(K\). It suffices to prove density on one such interval.

## Stripes with monotonically increasing exponents

Let \(x^{(0)}\) be finitely supported. Set \(\beta=b_-/2\), choose \(0<h<\min(1,\eta/16)\), and use times \(n_i=N+iD\), \(i=0,1,\ldots\), with integer gap \(D>L\), to be set below. Start \(b_0=\beta\). Set \(b_{i+1}=\min(1,b_i+h/(4n_i\log n_i))\) until \(b_I=1\) at a finite index (the progression sum diverges). Define for \(a\) in the chosen subinterval
\[
u_i(a)=b_i+\frac{\log(a_0/a)}{\log n_i},
 \qquad w_i=\frac{h}{n_i\log n_i}.
\]
For all sufficiently large \(N\), uniformly in \(a\) and \(i\), consecutive centers differ in absolute value by at most \(w_i/2\). Indeed \(\left|(\log x)^{-1}\!{}'\right|=1/(x(\log x)^2)\), and the extra movement is at most \(\log(a_0/a_-)D/[n_i(\log n_i)^2]\), with \(D\) fixed first. The initial center is at most \(b_-\), the last is at least \(1\), and the intervals of radii \(w_i\) about the centers overlap consecutively. They cover \([b_-,1]\) for every \(a\).

For an arbitrary parameter in the rectangle, choose a covering stripe \(i\), so \(|b-u_i(a)|\le w_i\). Writing \(\ell_i=a_0 n_i^{b_i}\) and \(A=a n_i^b\), we have
\[
|\log(A/\ell_i)|\le h/n_i,\qquad |A-\ell_i|\le 2h,\qquad
|b-b_i|\le C/\log n_i,
\]
where \(C\) can be fixed using the compact rectangle and \(h\le1\). The middle inequality uses \(\ell_i\le n_i\) and \(e^{h/n_i}-1\le 2h/n_i\).

Put a copy of the target in each disjoint block:
\[
x=x^{(0)}+\sum_{i=0}^I\sum_{j=0}^L y_j
       e^{-a_0[(n_i+j)^{b_i}-j^{b_i}]} e_{n_i+j}.
\]
Here \(e_j\) denotes the coordinate vector. Take \(N\) beyond the support of \(x^{(0)}\) and the time floor. This perturbation can be made arbitrarily small: its \(\ell^1\) norm is bounded by \(\|y\|_1e^{\max(1,L)}\sum_{n\ge N} e^{-a_-n^\beta}\), which tends to zero.

At time \(n_i\), the intended target block differs in its \(j\)-th coordinate by \(y_j(e^{E_{ij}}-1)\), where
\[
E_{ij}=a(n_i+j)^b-a_0(n_i+j)^{b_i} -a j^b+a_0 j^{b_i}.
\]
For \(t=1+j/n_i\le2\),
\[
|A t^b-\ell_i t^{b_i}|
\le 4h+2 L C/\log n_i .
\]
Use \(t^b\le2\), \(|t^b-t^{b_i}|\le2\log(t)|b-b_i|\), and \(\ell_i\le n_i\). The fixed-\(j\) difference satisfies \(|a j^b-a_0 j^{b_i}|\le\eta/4+o(1)\) uniformly by the interval choice and \(|b-b_i|\le C/\log n_i\); it is zero for \(j=0\). Thus \(|E_{ij}|<\eta\) for sufficiently large \(N\), giving total intended-block error \(<\epsilon/2\).

## Uniform control of all later blocks

Earlier blocks and the starting vector disappear at time \(n_i\). For a later block at \(m=n_k+j\), \(k>i\), put \(z=(m-n_i)/n_i>0\). Its exponent, excluding the bounded term \(a_0j^{b_k}\le\max(1,L)\), is at most
\[
 A[(1+z)^b-z^b]-\ell_i(1+z)^{b_i}
 \le 2h-\ell_i[(1+z)^{b_i}-(1+z)^b+z^b].
\]
The first inequality uses \(b_k\ge b_i\) and \(m\ge1\); the second uses \(0\le(1+z)^b-z^b\le1\). For \(z\le1\), the bracket is at least \(z^b-2Cz/\log n_i\ge z^b/2\) when \(N\) is large. Also \(\ell_i z^b\ge(a_-/2)(m-n_i)^b\), by the log-ratio bound. For \(z\ge1\), the same concavity bound shows that the bracket is at least
\[
 (1+z)^{b_i}-1\ge(1-2^{-\beta})(1+z)^{b_i}.
\]
Now \(\ell_i(1+z)^{b_i}=a_0 m^{b_i}\ge a_-(m-n_i)^\beta\). In both cases the negative term is bounded above by \(-c(m-n_i)^\beta\) with \(c=\min(a_-/4,\ a_-(1-2^{-\beta}))>0\), using \(m-n_i\ge1\).

The sum of the absolute contributions of all later blocks is therefore at most
\[
 \|y\|_1\,e^{2h+\max(1,L)}\sum_{r\ge1}e^{-c(rD)^\beta}.
\]
Choose \(D>L\) so this is \(<\epsilon/2\), then choose \(N\) large enough for the stated stripe and block estimates and the requested small perturbation. All choices work for every parameter simultaneously, with the time index allowed to vary with the parameter. This proves density.

Finally take the countable intersection of these open dense sets for \(K=[1/s,1]^2\), \(s\ge2\), a countable dense set of finite-support targets, errors \(1/k\), and time floors in the positive integers. These conditions express exactly common hypercyclicity on the parameter square; each compact rectangle is covered and their union is \((0,1]^2\). The Baire category theorem finishes the proof.
