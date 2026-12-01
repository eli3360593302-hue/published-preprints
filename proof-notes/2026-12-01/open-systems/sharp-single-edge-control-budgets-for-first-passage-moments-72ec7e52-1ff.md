# Sharp single-edge control budgets for first-passage moments

[Research question card](../../../problems/open-systems/sharp-single-edge-control-budgets-for-first-passage-moments-72ec7e52-1ff.md)

## Original problem

Determine sharp universal single-directed-rate logarithmic sensitivity bounds and homogeneous sum rules for higher first-passage moments, splitting probabilities, and target-conditioned moments on the same finite absorbing Markov networks.

Finite continuous-time Markov chain with finitely many transient states and fixed absorbing channels; absorption is almost sure from every retained state. Perturb one positive directed edge rate, other rates fixed. Condition only on outcomes of positive probability and measure actual physical first-passage time.

[Liang–Bao arXiv:2608.06368v2 §VI paragraph beginning with homogeneity, explicitly asks if the local bound travels to higher completion moments, splitting probabilities and conditional completion times. Original equations (1)–(3) set finite-chain single-directed-edge log response.](https://arxiv.org/html/2608.06368v2#S6)

## Result

For every finite continuous-time Markov chain with an almost surely reached absorbing set, every positive individual directed rate, and every positive integer $n$, the absolute log-sensitivity of the $n$-th raw absorption-time moment is at most $n$, and of the moment conditional on any positive-probability absorbing class is at most $n+1$. The splitting probability and its odds (when defined) have unit bounds. All (two-sided) constants are sharp over finite networks. The result includes the order-$n$ time scales obtained by taking $n$-th roots, and identifies the failure of the mean's unit constant for *conditional* mean time. Precision observables depending on the central variance, full distributions and semi-Markov dynamics are distinct questions.

## Proof and verification

Original question: Liang and Bao, [*A Universal Control Budget for First-Passage Kinetics*, arXiv:2608.06368v2, §VI](https://arxiv.org/html/2608.06368v2#S6). The authors prove a unit log-sensitivity bound for the mean and ask whether local bounds extend to higher completion moments, splitting probabilities and conditional completion times.

**Scope.** For every finite continuous-time Markov chain with an almost surely reached absorbing set, every positive individual directed rate, and every positive integer \(n\), the absolute log-sensitivity of the \(n\)-th raw absorption-time moment is at most \(n\), and of the moment conditional on any positive-probability absorbing class is at most \(n+1\). The splitting probability and its odds (when defined) have unit bounds. All (two-sided) constants are sharp over finite networks. The result includes the order-\(n\) time scales obtained by taking \(n\)-th roots, and identifies the failure of the mean's unit constant for *conditional* mean time. Precision observables depending on the central variance, full distributions and semi-Markov dynamics are distinct questions.

## 1. Positive rate polynomials for the same absorbing chain

Use row convention and let \(A=-Q\), where \(Q\) is the generator restricted to transient states. Separate parallel directed rate channels, including absorbing channels, as separate variables. Collapse all absorbing vertices to a root \(*\) while keeping the absorbing channel labels. Let \(B\) be any class of those labels, and \(b_B\) the vector of sums of the corresponding absorption rates out of each transient vertex. The assumptions ensure that \(A\) is invertible and all passage moments are finite. For example, finite state space and a positive-rate path to absorption from every retained state give a fixed positive chance of absorption in each fixed-length time block.

We first prove that each of
$$
D=\det A,\qquad
D[A^{-1}]_{xy},\qquad
D[A^{-1}b_B]_x
\tag{1}
$$
is a rate polynomial of degree at most one in each individual channel, with nonnegative coefficients. To see this for \(D\), write the row for \(i\) as the sum over its outgoing channels. An internal channel \(i\to j\) contributes \(k_{ij}(e_i^\top-e_j^\top)\), and an absorbing channel contributes \(k_{i*}e_i^\top\). Expand the determinant by row multilinearity. For a choice of one channel at each transient vertex, an internal directed cycle gives zero because the rows of the cycle sum to zero. In a cycle-free choice all paths lead to the root. Ordering the rows and columns by depth to the root gives a triangular matrix with diagonal one, so the contribution is the positive product of the selected rates.

For the last expression in (1), use Cramer's rule replacing column \(x\) by \(b_B\). For a deterministic choice of outgoing channels the inserted component is one for a chosen absorbing channel in \(B\) and zero otherwise. A cycle still makes the sum of its rows zero. A cycle-free choice has its selected-chain absorption probability equal to one if the route from \(x\) terminates via a \(B\)-label, and zero otherwise. Hence the Cramer numerator is the sum of the same positive products, counting only the choices whose \(x\)-route has the correct label.

For the middle expression in (1), add a new absorbing channel out of \(y\), of independent rate \(\lambda\). The probability of absorption through this channel is
$$
\lambda[A+\lambda e_y e_y^\top]^{-1}_{xy}.
$$
Its polynomial numerator obtained above contains the new channel in every term. Factor out the single \(\lambda\) and then let \(\lambda\downarrow0\). This gives \(D[A^{-1}]_{xy}\) as another nonnegative multiaffine polynomial. This argument uses the same original labelled rate variables throughout, including for a controlled absorbing channel. No extra effective-rate dependence is introduced by conditioning.

## 2. Local and global bounds

Let \(T\) be the actual first-passage time, starting from a transient state \(x\). The Laplace transform selected by \(B\) is \([(A+sI)^{-1}b_B]_x\). Its derivatives give
$$
\begin{aligned}
\frac{\mathbb E_x T^n}{n!}&=[A^{-n}\mathbf1]_x,\\
p_B:=\Pr_x(B)&=[A^{-1}b_B]_x,\\
\frac{\mathbb E_x[T^n\mid B]}{n!}
&=\frac{[A^{-n}(A^{-1}b_B)]_x}{[A^{-1}b_B]_x}.
\end{aligned}
\tag{2}
$$
The first identity also follows from the survival transform. Label by \(P\) the matrix of inverse numerators in (1), and by \(N_B\) the vector of its absorption numerators. The ratios in (2), after inserting (1), are of the form
$$
\frac{[P^n\mathbf1]_x}{D^n},\qquad
\frac{(N_B)_x}{D},\qquad
\frac{[P^nN_B]_x}{D^n(N_B)_x}.
\tag{3}
$$
Every numerator and denominator has nonnegative coefficients. Along any one positive rate \(k\), the first pair has degree at most \(n\), the second at most one, and the third at most \(n+1\). This includes a perturbation of an absorbing rate whose label defines the conditioning event.

For a nonzero nonnegative-coefficient polynomial \(f\) of degree at most \(d\) in \(k\), \(k f'(k)/f(k)\) is the weighted mean of the monomial degrees and belongs to \([0,d]\). Applying this to numerator and denominator in (3) proves
$$
\begin{aligned}
\bigl|\partial_{\log k}\log \mathbb E_x T^n\bigr|&\le n,\\
\bigl|\partial_{\log k}\log p_B\bigr|&\le1,\\
\bigl|\partial_{\log k}\log \mathbb E_x[T^n\mid B]\bigr|&\le n+1.
\end{aligned}
\tag{4}
$$
When \(0<p_B<1\), its odds equal \((N_B)_x/(N_{B^c})_x\), so the logarithmic odds have the same unit bound. Bounds for multiplication of a rate by any factor \(c>0\) follow by integrating (4), with absolute log change at most the corresponding constant times \(|\log c|\).

A simultaneous multiplication of every physical rate by \(c\) divides the same time law by \(c\) and preserves all branching events. Thus all edge log-sensitivities sum to \(-n\) for both raw moments and conditional moments, and to zero for splitting and odds. For the \(n\)-th root time scales, the sums are \(-1\), with local constants one and \(1+1/n\), respectively.

## 3. Sharpness with a single selected rate

A one-state chain exiting at rate \(k\) has an exponential passage law and attains sensitivity \(-n\) for its \(n\)-th moment. For the other sign, start in \(i\) with \(i\to j\) at rate \(k\), \(j\to i\) at rate one, and \(i\to *\) at rate one. The first-passage transform is
$$
\frac{1+s}{1+(k+2)s+s^2}.
\tag{5}
$$
The coefficient of \(t^n\) after \(s=-t\) is a monic polynomial of degree \(n\) in \(k\). In fact the coefficients of \(1/[1-(k+2)t+t^2]\) satisfy a monic recursion of consecutive degrees, and multiplying by \(1-t\) preserves the leading term at each order. Therefore the \(n\)-th moment sensitivity tends to \(+n\). For the splitting probability \(p=k/(1+k)\), the sensitivity approaches \(+1\) as \(k\downarrow0\). For the complementary probability, the sensitivity approaches \(-1\) as \(k\to\infty\). The odds \(k\) and its reciprocal attain the respective constants exactly.

We next take the large parameter \(K\to\infty\), evaluate at \(k=K\), and always differentiate only \(k\). Rates prescribed in terms of \(K\) are therefore held fixed in the derivative.

**Conditioned negative extremum.** From the starting state \(x\), jump with equal probabilities directly to \(B\) or to \(i\), at total rate \(\Lambda=K^3\). In \(i\), let the rate to \(B\) be one and to the other absorbing class be \(k\). The \(B\)-selected transform is
$$
F_B(s)=\frac12\frac{\Lambda}{\Lambda+s}
\left(1+\frac{1}{1+k+s}\right).
\tag{6}
$$
Dropping the common \(1/2\), the \(t^n\) coefficient of \(F_B(-t)\) is
$$
\Lambda^{-n}+\sum_{j=0}^n\Lambda^{-(n-j)}(1+k)^{-(j+1)}.
$$
At \(k=K\), for \(n\ge1\) the \(j=n\) term dominates. The other terms in the sum have relative factors \(O((K/\Lambda)^{n-j})\), and the direct term is \(O(K^{1-2n})\) relative to the dominant term. As all summands have bounded log derivatives for fixed \(n\), the coefficient's log derivative tends to \(-(n+1)\). The normalizing probability \(F_B(0)\) tends to \(1/2\) and has log derivative tending to zero. This gives the sharp negative conditional response.

**Conditioned positive extremum.** Use the same initial choices from \(x\), again with \(\Lambda=K^3\). In the indirect branch use \(i\to j\) at rate \(k\), \(i\to B^c\) at rate one, \(j\to i\) at rate \(1-\epsilon\) and \(j\to B\) at rate \(\epsilon=K^{-2}\), all positive for \(K>1\). From \(i\), the selected transform is
$$
F_i(s)=\frac{k\epsilon}{1+k\epsilon+(k+2)s+s^2}.
\tag{7}
$$
This follows from the two successive jumps, with at most one visit to \(j\) per loop. Set \(d=1+k\epsilon\) and \(b=k+2\). At \(k=K\), the coefficient \(H_j=[t^j]F_i(-t)\) satisfies
$$
H_j=\frac{k\epsilon b^j}{d^{j+1}}\{1+O(d/b^2)\}
\tag{8}
$$
for each fixed \(j\). To check both the estimate and its differentiation, factor \((b/d)^j\) from the coefficient of \(1/[1-(b/d)t+t^2/d]\). The remaining factor is a finite polynomial in \(d/b^2\) with constant one by the coefficient recursion. Its logarithmic correction and its derivative in \(\log k\) tend to zero, because \(d/b^2\to0\) and \(\partial_{\log k}\log(d/b^2)\) stays bounded. The leading factor in (8) has logarithmic derivative \(1+j k/b-(j+1)k\epsilon/d\to j+1\). Its magnitude is \(H_j\sim K^{j-1}\).

The selected transform from \(x\) is \(\tfrac12\Lambda(\Lambda+s)^{-1}(1+F_i(s))\). For \(n\ge1\), the \(j=n\) indirect coefficient dominates contributions from the initial wait or direct absorption under this choice of \(\Lambda\). Its log derivative tends to \(n+1\). The actual absorbing probability again tends to \(1/2\), with vanishing log derivative. This gives the opposite sharp conditional response. In particular, the original unit local bound fails for the conditional mean, and the optimal absolute constant is exactly two. The extra unit arises when varying the same edge both makes a long completion route more likely and changes the elapsed time on that route.

## Prior scope

The original paper's Eq. (3) and [Bao–Liang, arXiv:2608.11202](https://arxiv.org/html/2608.11202v1) control the ordinary mean. [Bao–Liang, Chin. Phys. Lett. 43, 100002 (2026)](https://doi.org/10.1088/0256-307X/43/10/100002) treat higher statistics of stationary state observables. Phase-type moments and absorbing tree formulas are the antecedents for (1)–(2). The additional steps are the selected-absorption coefficient degree \((n+1)\), its universal rate inequality and explicit saturation by the same physical single edge, including both signs. The sharp ordinary \(n=1\) statement is inherited from the source; the positive and negative limiting families demonstrate the higher and conditioned bounds.
