# Hardin A227103: four exact sum-two projected image polynomials

**Independently checked answer**

## Original problem

Settle the four native polynomials with sharp degrees/onsets, plus Barker's two-width laws as applicable.

n>=1, k>=1. Witness binary (n+1)×(k+1) with rows and columns nondecreasing lex. Count distinct n×k masks whose ones are exactly adjacent witness 2x2 subblocks with entry sum 2.

[Empirical k=1..4 and Barker conjectures at A227099; linked 31-degree original A227101.](https://oeis.org/A227103)

## Result

Let $L$ be the longest nonloop path and $R$ the largest number of loop-bearing vertices on a path. The generating function including the empty output is a positive sum of terms $x^\ell/(1-x)^r$ from labelled DAG paths, counting any self-loop repetitions at the path's vertices. Thus the only pole has exact order $R$ and the numerator degree is bounded by $L+R$. This gives an exact finite cutoff for recovering the complete numerator. The tail polynomial has degree $R-1$, so integer evaluations at $R$ points beyond $L$ certify the printed polynomials by identity. The pinned replay includes every lower comparison needed for their proposed starting indices.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
