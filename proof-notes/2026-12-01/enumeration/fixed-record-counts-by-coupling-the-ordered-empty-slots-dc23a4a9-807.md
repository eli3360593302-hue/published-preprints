# Fixed record counts by coupling the ordered empty slots

[Research question card](../../../problems/enumeration/fixed-record-counts-by-coupling-the-ordered-empty-slots-dc23a4a9-807.md)

## Original problem

For a uniform permutation of length n+k with exactly n left-to-right minima, as n,k→∞ with k/n→α∈(0,∞), prove convergence to ν*α of Definition 5.2.5.

The conditioning is on exactly n left-to-right minima, not random record counts or the union of four directional records. All fixed positive α and all realizable integer sequences in the ratio limit.

[Jacopo Borga, Random Permutations — A geometric point of view, arXiv:2107.09699v1 Ch.5 §5.2.3, Definition 5.2.5 and Conjecture 5.2.6, physical pp.150–151.](https://arxiv.org/pdf/2107.09699v1#page=151)

## Result

For every $\alpha>0$ and all $n,k\to\infty$ with $k/n\to\alpha$, the uniform permutation of size $n+k$ with exactly $n$ left-to-right minima converges in probability to the permuton in §4 below. This is the candidate of Borga's Conjecture 5.2.6 with the area normalization corrected. We also give a finite transport coupling between a fixed record slice and any tilted record measure.

## Proof and verification

**Scope.** For every \(\alpha>0\) and all \(n,k\to\infty\) with \(k/n\to\alpha\), the uniform permutation of size \(n+k\) with exactly \(n\) left-to-right minima converges in probability to the permuton in §4 below. This is the candidate of Borga's Conjecture 5.2.6 with the area normalization corrected. We also give a finite transport coupling between a fixed record slice and any tilted record measure.

**Sources and scope.** [Borga, *Random Permutations — A geometric point of view*, arXiv:2107.09699v1, Definition 5.2.5 and Conjecture 5.2.6, physical pp. 150–151](https://arxiv.org/pdf/2107.09699v1#page=150). [Bouvel–Nicaud–Pivoteau, *Record-biased permutations and their permuton limit*, arXiv:2409.01692v1](https://arxiv.org/pdf/2409.01692v1), §3.1, Remark 22 and Theorem 23, is the closest prior. It supplies the independent generator, the tilted limit and its identification after reflection with the intended candidate. The proof of Theorem 23 already gives exponential convergence for the tilted law. Remark 22 names the remaining exact-record condition. The [published record](https://doi.org/10.1017/S0963548326100376) describes the tilted model; the full mathematical comparison here uses the public author version. The general adjacent-cardinality domination used in §2 is known from [Borcea–Brändén–Liggett, Theorem 4.19](https://arxiv.org/pdf/0707.2340), as formulated in [Pemantle–Peres, Proposition 2.3](https://arxiv.org/pdf/1108.0687v3#page=6). We give an elementary simultaneous coupling specific to the finite conditional Bernoulli flags and return it to the permutation by the deterministic slot displacement.

## 1. Independent generation and coordinate changes

It suffices first to consider left-to-right maxima. Given \(N\) empty slots in order, place values \(j=1,\ldots,N\), choosing the indexed empty slot \(r_j\in\{1,\ldots,N-j+1\}\). This is a bijective code. The value \(j\) is a record exactly when \(r_j=1\), because a smaller ordinal empty slot, when present, will receive a later larger value. Under the tilted law
\[
 \Pr_\theta(\pi)=\frac{\theta^{R(\pi)}}{\prod_{i=0}^{N-1}(\theta+i)},
\]
where \(R\) counts these records, take the coordinates independently with first-slot probability \(\theta/(\theta+N-j)\) and probability \(1/(\theta+N-j)\) for each other slot. This is the generator of Bouvel–Nicaud–Pivoteau, §3.1. Conditional on a given exact record count, the law is uniform.

If a single index \(r_j\) in a legal code changes from \(a\) to \(b\), the two resulting permutons, formed by uniformly spreading each point on its rank square, are at Wasserstein-1 distance at most \(2/N\) for the sup metric on the square. To see this, let \(x_1<\cdots<x_m\) be the actual unfilled positions at step \(j\), common to the two codes. Changing \(a\) to \(b\) moves the value \(j\) by \(|x_b-x_a|\). Couple the slots remaining after the differing step by their increasing order. Later coordinate choices are identical, so each picks a pair of corresponding slots, which can be deleted together. Thus the later sum of absolute changes of position equals the sum of absolute differences between the two sorted remaining lists. If \(a<b\), these differences are \(x_{a+1}-x_a,\ldots,x_b-x_{b-1}\) and zeros, and hence sum to \(x_b-x_a\). The case \(b<a\) gives the same absolute formula. Coupling rank squares at the same value and the same fractional coordinates divides the total position displacement \(2|x_b-x_a|\) by \(N^2\). By telescoping, any two codes that differ in \(d\) coordinates have permuton distance at most \(2d/N\).

## 2. Nesting exact layers of record flags

The last flag is deterministic, and among the \(N-1\) other flags the selection set is independent Bernoulli with odds \(w_j=\theta/(N-j)\). Conditional on selecting \(r\) such indices, its probability on each \(r\)-set is proportional to the product of the selected weights.

For any positive weights \(w_1,\ldots,w_m\), let \(e_\ell\) be their elementary symmetric polynomials, extended by zeros outside \(0,\ldots,m\). There is a coupling \(S_0\subset S_1\subset\cdots\subset S_m\) in which \(S_r\) has the indicated product-weighted \(r\)-set law. Here is a direct induction. The conditional probability that element \(m\) is present at layer \(r\) has odds
\[
 w_m\,\frac{e_{r-1}(w_1,\ldots,w_{m-1})}{e_r(w_1,\ldots,w_{m-1})}.
\]
This is increasing in \(r\) by log-concavity. The probability at the two boundary layers is \(0,1\). For completeness, log-concavity follows inductively by adding a factor \(1+wz\). If the old coefficients are \(a_i\) and the new ones \(b_i=a_i+w a_{i-1}\), then
\[
 b_i^2-b_{i-1}b_{i+1}
 =a_i^2-a_{i-1}a_{i+1}
 +w(a_i a_{i-1}-a_{i-2}a_{i+1})
 +w^2(a_{i-1}^2-a_{i-2}a_i)\ge0.
\]
The middle sign follows from the nonincreasing successive ratios within the positive support, and outside it from the zero boundary values. At every layer use one shared uniform variable for the last-element probability. Its inclusion indicators \(I_r\) are nondecreasing in \(r\), and the residual sizes \(r-I_r\) are nondecreasing too. The same independent coupling for the first \(m-1\) elements at these residual sizes produces nested sets. Each marginal is correct by conditioning on \(I_r\). The empty case starts the induction.


## 3. Coupling the two permutation laws

Use the nested family indexed by the nondeterministic count, include the last flag, and generate common independent uniform choices of nonfirst slots, one choice for each potentially nonrecord value. For each valid total count \(q\), this samples the exact uniform \(q\)-record slice: the flagged set has exactly the conditional law of the independent flags in §1, and the other slot indices have exactly their conditional uniform laws. Two slices indexed by \(q,q'\) change precisely \(|q-q'|\) flags and hence differ in that many code coordinates.

Independently draw \(R\) with the count distribution of the tilted law and take its slice. By the law of total probability, the result has the tilted law. Take also the same family at a deterministic count \(r\). The coupling obeys
\[
 W_1(\mu_{\mathrm{tilted}},\mu_{\mathrm{fixed}(r)})
       \le \frac{2|R-r|}{N},\qquad
 \mathbb E W_1\le \frac{2|\mathbb E R-r|}{N}+\frac{1}{\sqrt N}.  \tag{1}
\]
The second bound uses \(\mathrm{Var}(R)\le N/4\) for a sum of independent Bernoulli variables. The comparison holds for every \(\theta>0\) and every \(1\le r\le N\). If \(\mathbb ER=r\) it gives a finite \(N^{-1/2}\) mean bound directly. For all positive fixed \(\lambda\) and \(\theta=\lambda N\), the count divided by \(N\) has expectation tending by a Riemann sum to
\[
 p(\lambda)=\int_0^1\frac{\lambda}{\lambda+t}\,dt
              =\lambda\log(1+1/\lambda).
\]
The integral is strictly increasing from \(0\) to \(1\). Take the unique \(\lambda\) with \(p(\lambda)=1/(1+\alpha)\). The required count \(r=n\) satisfies \(r/N\to p(\lambda)\), and (1) gives convergence to zero of the mean coupling distance. Importing the tilted limit from Bouvel–Nicaud–Pivoteau, Theorem 23, proves the fixed-maximum-count convergence to the same measure, and reflecting the \(y\)-axis coordinate \(y\mapsto1-y\) gives the fixed-minimum-count result. The argument needs no estimate of a conditioning event's small probability. Combining the pathwise bound in (1) with Hoeffding for \(R\) and the known fixed-\(\lambda\) tilted concentration further gives exponential convergence at every fixed positive distance.

## 4. The candidate, with its area normalization

In the notation of Bouvel–Nicaud–Pivoteau, the maximum-record curve is \(y=f_\lambda(x)=(1+\lambda)x/(\lambda+x)\). Its tilted limit has density \(1/(1+\lambda)\) below that curve and assigns mass \(\lambda/(\lambda+x)\,dx\) on the curve. Therefore the minimum-record limit is the measure with the same density above \(y=1-f_\lambda(x)\), and curve measure \(\lambda/(\lambda+x)\,dx\) along that reflected curve.

Set \(\gamma=1+1/\lambda\). Then \(\log(\gamma)/(\gamma-1)=p(\lambda)\) and
\[
 x=\frac{\gamma^t-1}{\gamma-1}
 \quad\Longrightarrow\quad
 1-f_\lambda(x)=\frac{\gamma^{1-t}-1}{\gamma-1}.
\]
This is the original parametrization. The planar part has total mass \(1-p=\alpha/(1+\alpha)\), and the curve part has total mass \(p\).

There is a literal normalization inconsistency in Definition 5.2.5. With \(A_t\) the ordinary area above the curve up to abscissa \(t\), the line there for the cumulative curve mass reads \(t-\frac{\alpha}{\alpha+1}A_t\). At \(t=1\) it would give \(1-\frac{\alpha}{\alpha+1}A_1>\frac1{\alpha+1}\), since \(A_1=\int_0^1 f_\lambda(x)\,dx<1\). This contradicts the stipulated total curve mass. The exact formula is
\[
 \rho\big(\Gamma([0,\log_\gamma(1+t(\gamma-1))])\big)
       = t-\frac{A_t}{1+\lambda}
       = t-\frac{\alpha}{\alpha+1}\frac{A_t}{A_1}.
\]
The two equal forms follow from \(A_1=(1+\lambda)(1-p)\). One may equivalently read the thesis formula using the fraction of the full above-curve area. This gives the unique curve measure with the uniform horizontal marginal after adding the planar part, and is the normalization implicit in the two-piece comparison in Bouvel–Nicaud–Pivoteau, Remark 22. Thus the raw-area reading specifies no such permuton, and the convergent sequence establishes the intended normalized result.

## Replay

The companion `borga_exact_record_slice_transport_check.py` verifies the two coupled marginals for every pair of layers on six unequal weights using exact rational arithmetic, and all individual slot edits and record flags for every code through size \(7\). In particular it checks the exact unnormalized total displacement \(2|x_b-x_a|\), stronger than the uniform bound in (1). The proof covers the entire finite and asymptotic parameter range.
