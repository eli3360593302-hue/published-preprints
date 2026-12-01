# one noisy measurement round on the Tan–Zhu CCZ codes

**Independently checked answer**

## Original problem

For the Tan–Zhu balanced-product binary CSS family under its original uniform subfield product-expansion assumption, can one decode from one noisy round of the stated sparse checks in polynomial time with a residual reduced weight O(|m|) for sufficiently small adversarial data and measurement error weights on the proven scale Ω(N/log² N), separately for X and Z?

Use the source checks and fixed field/degree family. One syndrome s=H e + m, one measurement outcome for each supplied check, no adapting or adjoining checks. Reduced weight is minimization modulo the appropriate stabilizer; for |m|+|e|≤c N/log²N, aim for constants independent of N with wt_red(e+r(s))≤C|m|, including exact correction modulo stabilizers for m=0. Faulty syndrome phenomenological; arbitrary anomalous outcomes are allowed within Hamming budget.

[Tan–Zhu arXiv:2611.23762v1 §1.2 “Decoding”; Corollary 6.7 and §§4–6.](https://arxiv.org/html/2611.23762v1#S1.SS2)

## Result

one noisy measurement round on the Tan–Zhu CCZ codes.

**Answer.** With those hypotheses, there are constants c,C>0 independent of N and deterministic polynomial-time correction algorithms. For either sector, put s=H e+m, with adversarial data-error and measurement-error vectors e,m. If |e|+|m|≤c N/(log N)^2, the returned recovery R(s) satisfies min_{b in the stabilizer subspace}|e+R(s)+b|≤C|m|. Thus at m=0 the correction is exact modulo stabilizers. The statement is for the supplied check presentation and phenomenological syndrome errors. Constants are allowed to depend on the fixed local code data. Runtime is polynomial given the original combinatorial description and choice of local bases of the code, which are available in its construction.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
