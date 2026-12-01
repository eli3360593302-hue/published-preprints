# Two prescribed linear count regressions on at most nine atoms

[Research question card](../../../problems/graphs-and-geometry/two-prescribed-linear-count-regressions-on-at-most-nine-atoms-5036c069-abc.md)

## Original problem

For every a,b,c,d>0 with ac<1, Lemma 3 shows that the coefficient restriction ac<1 is necessary for a positive-variance solution of the bivariate linear conditional-expectation model. Is it also sufficient: does there always exist a joint probability distribution of count variables (X,Y) on N_0^2 such that E[X|Y]=cY+d and E[Y|X]=aX+b?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 5.3, New solutions through linear programming; quote: "By virtue of Lemma 3, given a, b, c, d > 0 and ac < 1, can we always find a joint distribution (X, Y ) satisfying (5)? This remains an open problem but in the remainder of this subsection, we will provide some partial answers."](https://arxiv.org/abs/2502.20227)

## Result

for every $a,b,c,d>0$ with $ac<1$, there is a law of $(X,Y)$ on $\mathbb N_0^2$ with positive variances and at most three values per marginal such that

$$
\mathbb E[Y\mid X]=aX+b,\qquad \mathbb E[X\mid Y]=cY+d .
$$

This answers both linked questions of Lu and Sun, [arXiv:2502.20227v1 §5.3, text following Lemma 3 and text following Theorem 7](https://arxiv.org/html/2502.20227v1#S5.SS3), and counts as one original obligation. In particular, both variables admit a common finite upper bound even when one of the slopes exceeds one.

## Proof and verification

**Scope.** for every \(a,b,c,d>0\) with \(ac<1\), there is a law of \((X,Y)\) on \(\mathbb N_0^2\) with positive variances and at most three values per marginal such that
\[
 \mathbb E[Y\mid X]=aX+b,\qquad \mathbb E[X\mid Y]=cY+d .
\]
This answers both linked questions of Lu and Sun, [arXiv:2502.20227v1 §5.3, text following Lemma 3 and text following Theorem 7](https://arxiv.org/html/2502.20227v1#S5.SS3), and counts as one original obligation. In particular, both variables admit a common finite upper bound even when one of the slopes exceeds one.

## Means and a finite-support marginal lemma

The two required means are \(\mu=(cb+d)/(1-ac)>0\) and \(\nu=(ad+b)/(1-ac)>0\). They obey \(\mu=c\nu+d\) and \(\nu=a\mu+b\).

Given any mean \(m>0\) and target variance \(v\ge m\), there is a law on \(\{0,k,k+1\}\) with this mean and variance, where \(k=\lfloor m+v/m\rfloor\ge m\) and \(k\ge1\). Its largest possible support point is at most \(m+v/m+1\). To obtain it, set \(s=m+v/m\), \(k=\lfloor s\rfloor\), and \(\theta=s-k\). For integer \(h\in\{k,k+1\}\), define \(Z_h=h\) with probability \(m/h\) and \(0\) otherwise. Its mean is \(m\) and its second moment is \(mh\). Mix the laws \(Z_k,Z_{k+1}\) with weights \(1-\theta,\theta\). The mean remains \(m\), the second moment is \(m(k+\theta)=m^2+v\), and the assertion follows. The positive-variance condition follows from \(v\ge m>0\).

## Positive coupling and both exact regressions

Choose any finite real
\[
 R>\max\!\left\{\frac{\mu}{c},\frac{\nu}{a},
                  \frac{\mu\nu}{d},\frac{\mu\nu}{b}\right\}.
\]
Take probability mass functions \(p,q\) of the preceding type with means \(\mu,\nu\) and variances \(cR,aR\), respectively. Write \(M_X,M_Y\) for their maximum support points. Then \(M_X-\mu\le cR/\mu+1\) and \(M_Y-\nu\le aR/\nu+1\). Define
\[
 \pi_{ij}=p_iq_j\left(1+\frac{(i-\mu)(j-\nu)}{R}\right).
\]
For any support cell with opposite signs of the centered coordinates, the magnitude of the negative correction is bounded above by one of
\[
 \frac{\nu(M_X-\mu)}{R}\le\frac{c\nu}{\mu}+\frac{\nu}{R}
   =1-\frac{d}{\mu}+\frac{\nu}{R}<1,\qquad
 \frac{\mu(M_Y-\nu)}{R}\le\frac{a\mu}{\nu}+\frac{\mu}{R}
   =1-\frac{b}{\nu}+\frac{\mu}{R}<1 .
\]
Cells with a nonnegative centered product have factor at least 1. Thus \(\pi\) is nonnegative and strictly positive on \(\operatorname{supp}(p)\times\operatorname{supp}(q)\). Centering gives \(\sum_j\pi_{ij}=p_i\), \(\sum_i\pi_{ij}=q_j\), and total mass 1.

The conditional mean in any row with \(p_i>0\) is
\[
 \sum_jj\,\frac{\pi_{ij}}{p_i}
 =\nu+\frac{i-\mu}{R}\sum_jj(j-\nu)q_j
 =\nu+a(i-\mu)=ai+b.
\]
On any column with \(q_j>0\), the mean is \(\mu+c(j-\nu)=cj+d\) by the same calculation using \(p\)'s variance \(cR\). The model therefore has both simultaneous original conditional expectations under the same nonnegative joint law. If a common box \(\{0,\ldots,N\}^2\) is required, take the larger of the two integer upper support bounds. The proof allows different actual marginal maxima inside this box.

## Prior scope and reusable step

- [Lu and Sun v1, §5.3](https://arxiv.org/html/2502.20227v1#S5.SS3) gives the necessary factor \(ac=\operatorname{Corr}(X,Y)^2\) for nondegenerate finite-second-moment solutions and states the full existence question below Lemma 3. After Theorem 7 it asks the finite-support question when one slope exceeds one, observing that then the corresponding predictive argument cannot occur at the top of a common box. The theorem pays \(0<a,c<1\). The present construction pays the case \(a\ge1\) or \(c\ge1\) under exactly the positive intercept and \(ac<1\) constraints, and gives at most nine atoms everywhere.
- The product perturbation is the classical Sarmanov form. See [Lin–Dou–Kuriki–Huang, 2014, Eq. (5)](https://link.springer.com/article/10.1186/2195-5832-1-14), for centered product perturbations with fixed marginals and their nonnegativity condition. The new use is selecting free integer marginals with prescribed and exactly matched large variances and maxima within one lattice unit of \(m+v/m\). The strict intercepts pay that rounding in the positivity comparison. Existing fixed-marginal coefficient bounds do not supply this free-marginal compatibility step.
- Scoped search of both original source clauses, arXiv and publisher/author versions, [Lu's submitted-paper listing](https://yangluensae.github.io/homepage/), and native GitHub files/commits/PRs by ID and full title found no same-contract resolution. The Working Paper link tracks the same arXiv preprint. The standard rank-one positivity calculation does not presuppose independent regressions, a triangular support, or a shared occupied right endpoint.
