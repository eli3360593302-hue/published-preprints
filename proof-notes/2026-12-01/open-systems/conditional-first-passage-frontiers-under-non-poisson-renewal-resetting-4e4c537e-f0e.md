# Conditional first-passage frontiers under non-Poisson renewal resetting

[Research question card](../../../problems/open-systems/conditional-first-passage-frontiers-under-non-poisson-renewal-resetting-4e4c537e-f0e.md)

## Original problem

For the external non-Poisson renewal clock extension of selective first-passage time optimization, determine the exact optimum of conditional mean time at a prescribed outcome splitting probability and the exact optimal conditional variance at prescribed splitting probability and conditional mean.

Each fresh attempt starts in the same state and draws the same arbitrary independent completion-time/outcome law and an independent iid reset deadline; restarting regenerates the actual attempt. Outcomes may include two absorbing CTRW exits. Use finite indicated conditional moments and positive desired splitting probability. Deadline law may have atoms or a no-deadline value.

[Das–Basu–Pal arXiv:2604.01986, concluding paragraph (HTML lines 122–127) explicitly proposing non-Markovian reset clocks. The current renewal is Eq. (2) and the two measured conditional quantities are Eqs. (6) and (7).](https://arxiv.org/html/2604.01986)

## Result

**Result.** At any feasible prescribed positive probability of the specified terminal outcome, minimizing the conditional mean over every external iid deadline law is exactly a minimization over laws with at most **two** deterministic deadline values. At fixed prescribed outcome probability and conditional mean, minimizing the conditional variance is exactly a minimization over laws with at most **three** deadline values. These are equalities of infima without a compactness assumption, and an attained finite optimum has a version with the stated support. The formulas respect clocks whose deadlines sometimes cannot produce even one successful attempt. In a continuous-time marked example an ordinary mixture of two deadlines has conditional mean strictly below every deterministic deadline, even without prescribing the outcome probability.

## Proof and verification

**Source and scope.** Suvam Pal, Rahul Das and Arnab Pal, [arXiv:2604.01986v2, Conclusion and Eqs. (2), (6)–(7)](https://arxiv.org/html/2604.01986v2), name non-Markovian reset clocks as an extension of their conditional speed and fluctuation criteria for competing outcomes. Here use an arbitrary external iid renewal clock. Every restart regenerates the underlying attempt and draws an independent fresh deadline. The underlying joint attempt time and mark are arbitrary, including the source's two-exit CTRW with its internal waiting-time memory. The actual time through all failed and final successful attempts is counted. The result gives the global conditional mean and variance optima in this named renewal branch. A clock that retains internal state between resets is outside the renewal hypothesis.

**Result.** At any feasible prescribed positive probability of the specified terminal outcome, minimizing the conditional mean over every external iid deadline law is exactly a minimization over laws with at most **two** deterministic deadline values. At fixed prescribed outcome probability and conditional mean, minimizing the conditional variance is exactly a minimization over laws with at most **three** deadline values. These are equalities of infima without a compactness assumption, and an attained finite optimum has a version with the stated support. The formulas respect clocks whose deadlines sometimes cannot produce even one successful attempt. In a continuous-time marked example an ordinary mixture of two deadlines has conditional mean strictly below every deterministic deadline, even without prescribing the outcome probability.

## 1. Actual terminal mark and failed resetting cycles

Let \((T,J)\) have the fresh attempt law, with \(T<\infty\) almost surely, and let \(R\in[0,\infty]\) be independent of it. Completion has precedence at a tie, so the attempt completes on \(T\le R\) and it resets on \(R<T\). For \(s\ge0\) define
$
 A_j(s)=\mathbb E[e^{-sT};\,T\le R,J=j],\qquad
 B(s)=\mathbb E[e^{-sR};\,R<T].
$
Write \(q=\mathbb P(T\le R)>0\) and \(q_j=A_j(0)\). The first-cycle renewal gives
$
 \mathbb E[e^{-s\mathsf T};\,\mathsf J=j]
 =\frac{A_j(s)}{1-B(s)},\qquad
 p:=\mathbb P(\mathsf J=j)=q_j/q.
 \tag{1}
$
Here \((\mathsf T,\mathsf J)\) is the final total time and the terminal mark. This Stieltjes form extends the source's current expression to all clocks, including atomic deadlines. The denominator accounts for the genuine elapsed time in each reset. It also proves termination almost surely for the iid process whenever \(q>0\).

For \(k=1,2\) put \(a_k=\mathbb E[T^k;\,T\le R,J=j]\) and \(b_k=\mathbb E[R^k;\,R<T]\). At positive \(p\) the conditional time transform factors as
$
 \mathbb E[e^{-s\mathsf T}\mid\mathsf J=j]
   =\underbrace{\frac{A_j(s)}{q_j}}_{\text{terminal time}}\,
    \underbrace{\frac{q}{1-B(s)}}_{\text{elapsed failed time}} .
$
Equivalently, given the final mark, the number of failures is still geometric on \(\{0,1,\ldots\}\) with success parameter \(q\), the failed intervals have the iid \(R\)-law on \(R<T\), and the terminal interval has the \(T\)-law on \(T\le R,J=j\), independently. This follows directly by taking products of independent attempt laws up to the first completion. Consequently
$
 m:=\mathbb E[\mathsf T\mid\mathsf J=j]=b_1/q+a_1/q_j,\qquad
 \operatorname{Var}(\mathsf T\mid\mathsf J=j)
   =b_2/q+(b_1/q)^2+a_2/q_j-(a_1/q_j)^2.
 \tag{2}
$
For example the variance of the geometric sum of failures is \(b_2/q+(b_1/q)^2\), either by the law of total variance or by differentiating its transform. When \(B(0)=0\), its time and variance are zero and the same formulas apply. The equalities for finite moments need no moment of the unmarked unrestarted \(T\). Nonnegative moments on the failed and terminal events can be treated by truncation.

## 2. Exact optimal frontiers and support bounds

Define deterministic-deadline functions, for \(t\in[0,\infty]\),
$
\begin{split}
 q(t)&=\mathbb P(T\le t), & q_j(t)&=\mathbb P(T\le t,J=j),\\
 a_k(t)&=\mathbb E[T^k;\,T\le t,J=j],
   & b_k(t)&=\mathbb E[t^k;\,t<T].
\end{split}
$
For \(t=\infty\) set \(b_k(\infty)=0\), since \(T<\infty\) almost surely. The unnormalized intensity measure \(\xi=\mathcal L(R)/q\) is a finite positive measure satisfying \(\int q(t)d\xi(t)=1\). Conversely any finite positive \(\xi\) with this constraint defines an allowed deadline law by normalization by its total mass. That law has per-cycle completion probability \(1/\xi([0,\infty])\) and recovers the same \(\xi\); this follows by integrating \(q(t)\). In particular, a deadline with \(q(t)=0\) is retained with all its failed-time cost, without dividing pointwise by \(q(t)\).

For fixed \(p>0\), (2) gives the exact conditional-mean frontier
$
 {\mathcal M}(p)
   =\inf_{\xi\ge0}
    \left\{ \int [b_1(t)+a_1(t)/p]\,d\xi(t):
            \int q\,d\xi=1,\ \int q_j\,d\xi=p\right\}.
 \tag{3}
$
The infimum runs over finite measures. For fixed \(p>0\) and mean \(m<\infty\), add \(\int(b_1+a_1/p)d\xi=m\). Then the two squared terms in the variance formula differ by
$
 \left(\int b_1\,d\xi\right)^2 -
 \left(m-\int b_1\,d\xi\right)^2=2m\int b_1\,d\xi-m^2 .
$
Thus the optimal conditional variance is exactly
$
 {\mathcal V}(p,m)
 =\inf_{\xi\ge0}\left\{\int[b_2(t)+a_2(t)/p+2m b_1(t)]\,d\xi(t)-m^2:
   \int q\,d\xi=1,\ \int q_j\,d\xi=p,\
   \int(b_1+a_1/p)\,d\xi=m\right\}.
 \tag{4}
$
The functionals in (3) and (4) are linear in the same intensity measure. Equations (3)–(4) include only the actual original observables; in particular, no unmarked second moment or comparison at different splitting probabilities is needed to linearize variance. If the constrained class has no finite indicated value, the corresponding infimum is interpreted as \(+\infty\).

For completeness, a linear problem here with \(h\) equality constraints, one of them \(\int q\,d\xi=1\), has an equivalent infimum over at most \(h\) atoms. Take a finite candidate value. Its normalized finite measure has an integrable vector of the constraint integrands and objective integrand. The mean of an integrable random vector is in the convex hull of its allowed finite values. To see this, it lies in the closure by separation. If it is in the relative interior of the closed convex hull, it belongs to the convex hull itself by the equality of relative interiors of a convex set and its closure. Otherwise a supporting hyperplane contains the expectation on its boundary. The signed distance to this plane has one sign almost surely and expectation zero, so it vanishes almost surely. Repeat within that lower-dimensional plane. Therefore one can replace the measure by a finite positive combination with exactly the same constraint moments and cost. Multiply weights by the original total mass to preserve the unnormalized values.

If the resulting support has more than \(h\) points, its constraint vectors are linearly dependent. Vary those weights in a null direction of the constraint matrix while their cost changes linearly. Choose its sign to make the cost nonincreasing. If this signed direction had every component nonnegative, nonnegativity of the pointwise cost integrands in (3)–(4) would force the cost derivative to vanish; reverse the direction then. Move until a weight first reaches zero. This preserves feasibility and the cost never increases. Iterating gives \(h\) atoms. Normalize the resulting measure back to a proper iid deadline law as above. The proof applies to every finite candidate, which proves the stated equalities of infima and the attainment assertion. It gives \(h=2\) for (3) and \(h=3\) for (4). One can minimize (3) over \(p>0\) to obtain the unrestricted optimal conditional mean; two deadline values still suffice in the same infimum sense.

## 3. A continuous witness against sharp restart for conditional means

Fix \(\delta=1/10\). With probability \(1/5\), an attempt completes uniformly on \([1,1+\delta]\) and its mark is \(j\). With the remaining probability \(4/5\), it completes uniformly on \([10,10+\delta]\). Within this late class the probability of mark \(j\) is \(1/5\), independently of the late completion time. This is a continuous-time regenerative two-outcome model with finite moments.

Every deterministic deadline with positive completion probability has conditional mean at least \(5\). For \(t<10\) with \(q(t)>0\), one has \(t\ge1\), \(q(t)\le1/5\), so the failed-time mean \(t(1-q(t))/q(t)\ge4\), and the terminal interval is at least one. For \(10\le t\le10+\delta\), write \(u=(t-10)/\delta\). Then \(q(t)=(1+4u)/5\) and \(q_j(t)=(5+4u)/25\). The terminal mean is at least \(\bar s=(5+40u)/(5+4u)\), so its possible deficit below \(5\) is at most \(20(1-u)/(5+4u)\). The failed-time mean is at least \(40(1-u)/(1+4u)\), which covers that deficit. For \(t>10+\delta\) (including \(\infty\)), the terminal mean itself is \(5+\delta/2\).

Now draw the deadline \(1+\delta\) with probability \(5/6\) and \(10+\delta\) with probability \(1/6\), independently on every attempt. Conditional on terminal completion irrespective of mark, these two deadlines have equal weights since their unconditional per-deadline completion probabilities are \(1/5\) and \(1\). At these two deadlines their splitting probabilities are \(1\) and \(9/25\). Hence the terminal-time conditional mean of the mixed law is \(35/17+\delta/2\), by mixing the respective means \(1+\delta/2\) and \(5+\delta/2\) in the ratio \(1:(9/25)\). Its failed-time mean is \(2(1+\delta)\). The actual total conditional mean is therefore \(69/17+(5/2)\delta<5\). Randomizing the clock strictly improves conditional completion speed in this exact admissible renewal model, although the best deterministic clock has the usual universal properties for different objectives.

## Prior work and scope

[Belan, PRL 120 080601 (2018)](https://arxiv.org/abs/1703.01486), proves the deterministic-restart comparison when optimizing the ultimate probability of a selected result. [Pal and Reuveni, PRL 118 030603 (2017)](https://arxiv.org/abs/1607.06048), prove the corresponding comparison for the unconditioned mean completion time. The source itself gives the marked current renewal and uses a constant-rate clock for its subsequent conditional moment optimizations. Those results provide the starting renewal, whereas (3)–(4) optimize outcome-conditioned timing with leading probability and, for variance, the matching conditional mean held fixed. The support reduction uses their original observables for arbitrary iid external deadlines. More general history-dependent coordination across attempts is a different clock class.
