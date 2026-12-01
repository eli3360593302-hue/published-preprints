# The all-powers numerical-radius gap extension fails over real Hilbert spaces

[Research question card](../../../problems/graphs-and-geometry/the-all-powers-numerical-radius-gap-extension-fails-over-real-hilbert-spaces-3666aa07-b0a.md)

## Original problem

Let X be a real Hilbert space and let T:X→X be a continuous linear operator with D(T)=X. Define w(T)=sup{|⟨Tx,x⟩|: x∈X, ||x||=1}, ||T||=sup{||Tx||: x∈X, ||x||=1}, and c(T)=inf{|⟨Tx,x⟩|: x∈X, ||x||=1}. The paper proves the n=2 bound w(T)^2−w(T^2)≤||T||^2−c(T)^2. Is it true that, for every integer n≥1 and every such T, w(T)^n−w(T^n)≤||T||^n−c(T)^n?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 3, Example 3.5 (Numerical radius and RKHS); quote: "We conjecture that (28) might hold for any n ≥ 1."](https://arxiv.org/abs/2403.13964)

## Result

The proposed bound fails for a rational $2\times2$ orthogonal real matrix at $n=3$. For each integer $n\ge3$ a real plane rotation furnishes another violation.

## Proof and verification

**Scope.** The proposed bound fails for a rational \(2\times2\) orthogonal real matrix at \(n=3\). For each integer \(n\ge3\) a real plane rotation furnishes another violation.

## Original contract and first test

[Sergio Scarlatti, arXiv:2403.13964, §3, Example 3.5, Eq. (28) and following sentence](https://arxiv.org/html/2403.13964#S3), discussing \(w(T)^2-w(T^2)\le\|T\|^2-c(T)^2\) and proposing the extension to all powers. The paper explicitly restricts its discussion to real Hilbert spaces at the beginning of §2. Here \(w\) and \(c\) are respectively the supremum and infimum of \(|\langle Tx,x\rangle|\) on real unit vectors. The first test is a real unit-norm plane rotation, for which taking powers multiplies the rotation angle and the quadratic form reads only its cosine. The dimension, full operator domain, and real field are preserved.

## Rational witness at the first open exponent

Set
\[
 T=\frac1{13}\begin{pmatrix}12&-5\\5&12\end{pmatrix}
\]
on the real Euclidean plane. Since \(T^\mathsf{T}T=I\) and its symmetric part is \((12/13)I\), one has \(\|T\|=1\) and \(w(T)=c(T)=12/13\). The operator is rotation by an angle \(\alpha\) with \(\cos\alpha=12/13\). Its cube is the rotation by \(3\alpha\), whose cosine is \(4(12/13)^3-3(12/13)=828/2197>0\). Hence
\[
 w(T)^3-w(T^3)=\frac{900}{2197}>\frac{469}{2197}
 =\|T\|^3-c(T)^3.
\]
The same witness also violates the alternate unscaled-RHS reading \(\|T\|^2-c(T)^2=25/169=325/2197\). This leaves the \(n=2\) theorem unchallenged.

For every \(n\ge3\), the plane rotation by \(\pi/(2n)\) has \(w(T^n)=0\), \(\|T\|=1\) and \(w(T)=c(T)=\cos(\pi/(2n))\). Bernoulli's inequality and \(1-\cos u\le u^2/2\) give
\[
 c(T)^n\ge 1-\frac{\pi^2}{8n}>\tfrac12 .
\]
Thus \(w(T)^n>1-c(T)^n\), answering negatively even for each integer \(n\ge3\) separately.

## Closest prior and distinction between the fields

The [VoR](https://link.springer.com/article/10.1007/s00362-024-01600-x) is Statistical Papers 65 (2024), 5931–5940, DOI 10.1007/s00362-024-01600-x. The Springer full text and [Tor Vergata author's repository postprint](https://art.torvergata.it/handle/2108/419265) were subscription or access restricted, so the exact original above is taken from the author's posted arXiv. Gourgoulias' 2024 reading note only treats the earlier vector Cauchy–Schwarz material. Searches by exact source ID, equation and numerical-radius gap phrase or Crawford number, alternate rotation terminology, journal/author records, MathDB/clawrXiv/Hexagon and GitHub/Lean found no prior in the accessed results giving the explicit original counterexample. The source's Eq. (28) is the strongest exact \(n=2\) local precursor.

On real Hilbert spaces this quadratic-form supremum need not be a norm, visibly so for a nonzero \(90^\circ\) rotation. The introductory statements about a complex numerical radius do not impose an extra hypothesis on the real full-domain operator in the conjecture. Applying the witness to complex test vectors would change the problem and does not give the displayed numbers.
