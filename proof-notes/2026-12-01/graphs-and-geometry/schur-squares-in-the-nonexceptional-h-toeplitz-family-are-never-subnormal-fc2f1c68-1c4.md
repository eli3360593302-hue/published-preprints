# Schur squares in the nonexceptional H-Toeplitz family are never subnormal

[Research question card](../../../problems/graphs-and-geometry/schur-squares-in-the-nonexceptional-h-toeplitz-family-are-never-subnormal-fc2f1c68-1c4.md)

## Original problem

For k∈N, 2^k−1<s<2^{k+1}−1 and j≥1, the weighted shift with weights a_n²=(2^n+1/j)/(2^n+(s+1)/j) (Schur square of W_j(s)) is never subnormal?

W_j(s) is k-hyponormal but not (k+1)-hyponormal (source); the Schur square is at least k-hyponormal.

[Section 3, Remarks](https://arxiv.org/abs/2409.12395)

## Result

Benhida–Exner–Lee–Lee, [arXiv:2409.12395v1](https://arxiv.org/html/2409.12395v1#S3), §3 last paragraph referring expressly to Theorem 2.1 and the displayed weights in §2.1.3, conjecture that the indicated Schur products of two shifts of fixed finite hyponormality cannot be subnormal. The two factors are identical here. For every $j\ge1$ (so in particular for every legal orbit founder), each $k\ge1$ and $2^k-1<s<2^{k+1}-1$, the orbit-weight sequence is

$$
w_n=\left(\sqrt{\frac{2^n+1/j}{2^n+(s+1)/j}}\right)^2,\qquad n\ge0.
$$

The conjecture holds. The proof includes the potentially problematic endpoint $j=1$, without using a Taylor expansion at its unshifted boundary argument.

## Proof and verification

## Original question

Benhida–Exner–Lee–Lee, [arXiv:2409.12395v1](https://arxiv.org/html/2409.12395v1#S3), §3 last paragraph referring expressly to Theorem 2.1 and the displayed weights in §2.1.3, conjecture that the indicated Schur products of two shifts of fixed finite hyponormality cannot be subnormal. The two factors are identical here. For every \(j\ge1\) (so in particular for every legal orbit founder), each \(k\ge1\) and \(2^k-1<s<2^{k+1}-1\), the orbit-weight sequence is
\[
w_n=\left(\sqrt{\frac{2^n+1/j}{2^n+(s+1)/j}}\right)^2,\qquad n\ge0.
\]
The conjecture holds. The proof includes the potentially problematic endpoint \(j=1\), without using a Taylor expansion at its unshifted boundary argument.

## Proof

A slightly more general claim will also establish the exact boundary. Let \(0<q<1\), \(0<a\le b<\infty\), and \(\alpha_n^2=(1+aq^n)/(1+bq^n)\). For any positive integer \(\ell\), the shift with weights \(\alpha_n^\ell\) is subnormal if and only if \(b/a=q^{-k}\) for some integer \(k\ge0\). All these shifts have norm one, since their weights are at most one and tend to one.

Let \(\gamma_n=\prod_{i=0}^{n-1}(1+aq^i)/(1+bq^i)\), with \(\gamma_0=1\). The exact moments of the Schur \(\ell\)-th power are \(m_n=\gamma_n^\ell\). The limit \(\gamma_\infty>0\) follows by absolute convergence of the real logarithms of the factors. Cancelling the common finite part gives
\[
 \gamma_n=\gamma_\infty F(q^n),\qquad
 F(z)=\frac{\prod_{i=0}^{\infty}(1+bq^i z)}
            {\prod_{i=0}^{\infty}(1+aq^i z)}. \tag{1}
\]
Both products converge locally uniformly on \(\mathbb C\) by summability of \(q^i\). At any point where no factor vanishes the product is nonzero, since the tail has a convergent logarithm and the finite remaining factors are nonzero.

First suppose \(b/a\) is not a power \(q^{-k}\) for \(k\ge0\). The nearest denominator zero to 0 is the simple zero \(-1/a\); no numerator factor vanishes there because that would require \(b q^i=a\). There is no other possible pole as close, and the next denominator zero has modulus \(1/(aq)\).

Choose an integer \(N\ge0\) with \(a q^N<1\), and set \(t=a q^N\), \(R=1/t>1\). For the actual family \(q=1/2\), \(a=1/j\) we can use \(N=1\) for every \(j\), including \(j=1\). Write \(F(q^N z)^\ell=\sum_{h\ge0} c_h z^h\) in \(|z|<R\). For each \(n\ge0\), by (1),
\[
m_{N+n}=\gamma_\infty^\ell\sum_{h\ge0}c_h(q^h)^n.
\]
Because \(R>1\), the signed measure \(\nu=\gamma_\infty^\ell\sum_{h\ge0}c_h\delta_{q^h}\) on \([0,1]\) has finite total variation. If there were a positive Berger measure \(\mu\) for the norm-one shift, the finite positive measure \(x^N\,d\mu(x)\) would have the same moments as \(\nu\) for every \(n\ge0\). Polynomials are dense in \(C([0,1])\), so the finite measures would agree. In particular every \(c_h\) would be nonnegative.

In fact the \(c_h\) eventually alternate in sign. The meromorphic function \(F(q^N z)^\ell\) has an exact pole of order \(\ell\) at \(-R\). Subtract its principal part there in the basis \((1+t z)^{-j}\):
\[
 F(q^N z)^\ell=\sum_{j=1}^\ell \frac{B_j}{(1+t z)^j}+J(z),
 \qquad B_\ell\ne0.
\]
All coefficients \(B_j\) are real since the pole and the real-positive input parameters are real. The remainder \(J\) is holomorphic on \(|z|<R/q\). Fix any \(\rho\in(R,R/q)\). By Cauchy's estimate,
\[
 c_h=(-t)^h\sum_{j=1}^\ell B_j {h+j-1\choose j-1}
          +O(\rho^{-h}).
\]
The real polynomial in \(h\) has degree \(\ell-1\) and nonzero leading coefficient \(B_\ell/(\ell-1)!\). The error is \(o(t^h)\). Thus some \(c_h<0\), contradicting positivity of the moment measure. For the square, \(B_2>0\) because it is the square of the nonzero leading simple-pole coefficient of \(F(q^N z)\), so every sufficiently large odd-indexed atom is negative.

For completeness, if \(b/a=q^{-k}\), (1) telescopes to \(F(z)=\prod_{i=-k}^{-1}(1+aq^i z)\), a polynomial with nonnegative coefficients. Then \(\gamma_\infty^\ell F(q^n)^\ell\) is represented directly by a finite positive measure on \(\{1,q,\ldots,q^{k\ell}\}\); total mass is \(m_0=1\). Berger's equivalence gives subnormality. The original open intervals exclude all such ratios \(b/a=s+1\). Take \(\ell=2\) for \(w_n=\alpha_n^2\). Since each applicable infinite shift is a reducing summand, the same obstruction proves nonsubnormality of the adjoint H-Toeplitz operator for any such \(s\): a subnormal operator restricted to a reducing summand is a subnormal restriction to an invariant subspace of its normal extension.

## Public source and nearest precedents

- The source is §3 last paragraph of [arXiv:2409.12395v1](https://arxiv.org/html/2409.12395v1#S3), referring to Theorem 2.1 and the case \(s=t>0\); the exact square is displayed in the proof of Theorem 2.1. The published paper has the revised title [*Toeplitz operators on several function spaces: decompositions yielding subnormality*](https://link.springer.com/article/10.1007/s43037-025-00422-9), Banach J. Math. Anal. 19, 33 (2025). Publisher and SKKU author-affiliation metadata inspected. Publisher PDF URL redirected to subscription/abstract, and the exact publicly readable statement is the arXiv version. Author-publication searches included Jongrak Lee, Ji Eun Lee, and Bucknell’s repository.
- Benhida–Curto–Exner [*Geometrically regular weighted shifts*, arXiv:2309.05888v2 §§2.2 and 2.5](https://arxiv.org/html/2309.05888v2) gives the signed charge and non-subnormality for one factor in Sector IV off the power rays. This alone does not determine positivity of the convolution square. Their later [*Signed representing measures*, arXiv:2405.15000v2 §§3.2–3.3](https://arxiv.org/html/2405.15000v2) and [journal version](https://link.springer.com/article/10.1007/s00025-025-02574-4) explain multiplication of the atomic generating functions as a way to detect a negative mass. They give examples for quotients and sign alternation for the single GRWS charge. The needed additional assertion is that a negative coefficient survives after convolution for every original parameter, even if initial negatives have been masked; it follows here from the exact pole of the square. [Safe quotients JMAA 538, 128443](https://doi.org/10.1016/j.jmaa.2024.128443) gives sufficient zones and detects individual failures, not the whole original Schur-square locus.
- Baek [Filomat 39 (2025), pp. 6048, 6051 ff.](https://www.pmf.ni.ac.rs/filomat-content/2025/39-17/39-17-23-25834.pdf) provides the general moment-product identity (1.1) and computes positive Berger measures for special homographic shifts whose factors are already subnormal, not the geometric non-subnormal factors here. The [trureturing GitHub issue 32089](https://github.com/the-omega-institute/trureturing/issues/32089) concerns a distinct Bernstein interpolation problem for \(a=N<0\); GitHub source, issue, PR, commit and Lean queries found no same-scope completion. The bilingual V4 lane 04 trace found no matching result among the returned candidates. All steps of the proof above are analytic; no finite Hankel scan is used as evidence for the full statement.
