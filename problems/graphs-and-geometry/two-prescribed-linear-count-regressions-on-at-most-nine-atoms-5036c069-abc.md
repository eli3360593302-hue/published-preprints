# Two prescribed linear count regressions on at most nine atoms

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/two-prescribed-linear-count-regressions-on-at-most-nine-atoms-5036c069-abc.md)

**Independently checked answer**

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

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
