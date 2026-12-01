# A Hopf–Galois object without a unital semi-colinear twisted trace

[Research question card](../../../problems/open-systems/a-hopf-galois-object-without-a-unital-semi-colinear-twisted-trace-53a71320-ef4.md)

## Original problem

Over the fixed base field k, let A be any Hopf algebra and let R be a nonzero left or right A-comodule algebra which is an A-Galois object: in the left case the canonical map can_l:R tensor R -> A tensor R, x tensor y |-> x_{(-1)} tensor x_{(0)}y, is bijective, and in the right case the canonical map can_r:R tensor R -> R tensor A, x tensor y |-> xy_{(0)} tensor y_{(1)}, is bijective. Must R admit a unital twisted trace with respect to a semi-colinear automorphism? This asks whether the additional twisted-trace hypothesis used previously for the cohomological-dimension comparison is automatic for every left or right A-Galois object.

[Remark 3.3](https://arxiv.org/abs/2602.12731)

## Result

Define the left coaction by

$$
\delta(X)=x\otimes1+1\otimes X,\qquad
 \delta(Y)=y\otimes1+1\otimes Y.
$$

It preserves the two relations, since the first tensor factor is commutative and $2=0$, and it satisfies the counit and coassociativity identities on the generators. The left canonical map is ${\rm can}_l(s\otimes r)=\delta(s)(1\otimes r)$. Filter its domain by degree of $s$ in the displayed basis and its codomain by degree of the first factor in $y^jx^i$. For $s=Y^jX^i$, the degree $i+j$ term of $\delta(s)$ in the first factor is $y^j x^i\otimes1$, and every other term has strictly lower first-factor degree. Thus the associated graded map is the identity in these bases with the second factor $R$ unchanged. The filtrations are bounded below and exhaustive, so induction on degree shows that the canonical map is bijective. The transpose right coaction gives a right Galois object by filtering the second factor in the same way. Alternatively one left Galois object already suffices.

## Proof and verification

[Bichon, arXiv:2602.12731, Remark 3.3](https://arxiv.org/html/2602.12731#S3), with “twisted trace” and “semi-colinear” in Definitions 4.4 and 4.5 of [arXiv:2307.05980](https://arxiv.org/html/2307.05980#S4). Remark 3.3 asks about a general Galois object, without a restriction on the base characteristic or cohomological dimension. Over the fixed base \(k=\mathbb F_2\), an explicit bicomodule Galois object disproves automatic existence. The first test is whether the semicolinearity equation fixes one algebra generator whose commutator is \(1\).

Let \(A=k[x,y]/(x^2)\) with both \(x,y\) primitive, and \(R=k\langle X,Y\rangle/(X^2,XY-YX-1)\). The first relation in \(A\) is a Hopf ideal relation because the characteristic is 2. The Ore polynomial algebra \(k[Y][X;d/dY]\) has the normal basis \(Y^jX^i\) for \(i,j\ge0\). Its element \(X^2\) is central: \([X^2,Y]=X[X,Y]+[X,Y]X=2X=0\). The quotient therefore has the basis \(Y^jX^i\), \(j\ge0,\ i\in\{0,1\}\), and is nonzero.

Define the left coaction by
\[
 \delta(X)=x\otimes1+1\otimes X,\qquad
 \delta(Y)=y\otimes1+1\otimes Y.
\]
It preserves the two relations, since the first tensor factor is commutative and \(2=0\), and it satisfies the counit and coassociativity identities on the generators. The left canonical map is \({\rm can}_l(s\otimes r)=\delta(s)(1\otimes r)\). Filter its domain by degree of \(s\) in the displayed basis and its codomain by degree of the first factor in \(y^jx^i\). For \(s=Y^jX^i\), the degree \(i+j\) term of \(\delta(s)\) in the first factor is \(y^j x^i\otimes1\), and every other term has strictly lower first-factor degree. Thus the associated graded map is the identity in these bases with the second factor \(R\) unchanged. The filtrations are bounded below and exhaustive, so induction on degree shows that the canonical map is bijective. The transpose right coaction gives a right Galois object by filtering the second factor in the same way. Alternatively one left Galois object already suffices.

The nilradical of \(A\) is \(xk[y]\), and the only nilpotent primitive elements are \(a x\) for \(a\in k\). Indeed a nilpotent element is \(x f(y)\). In \(A\otimes A\), the coefficient of \(x_1\) in its coproduct is \(f(y_1+y_2)\), whereas for a primitive it is \(f(y_1)\), so putting \(y_1=0\) shows \(f\) is constant. Every Hopf automorphism preserves this primitive subspace and fixes its only nonzero element \(x\).

If \(\sigma\) is a semi-\(A\)-colinear automorphism of \(R\) with Hopf automorphism \(\gamma\), then
\[
 \delta(\sigma(X)-X)
  =(\gamma\otimes\sigma)\delta(X)-\delta(X)
  =1\otimes(\sigma(X)-X).
\]
The left coinvariants are \(k\), as the leading-degree term of \(\delta(s)\) for a nonconstant \(s\) in the above basis has a nonzero positive-degree first factor. Thus \(\sigma(X)=X+c\). The relation \(\sigma(X)^2=0\) gives \(c^2=0\), so \(c=0\). A twisted trace would satisfy \(\psi(XY)=\psi(Y\sigma(X))=\psi(YX)\), hence \(\psi(1)=\psi(XY-YX)=0\). This contradicts unitality. The same fixed-generator proof applies to the right coaction.

**Coverage checked.** [Bichon's earlier Example 4.10](https://arxiv.org/html/2307.05980#S4.SS3) treats the unrestricted ordinary Weyl algebra over a polynomial Hopf algebra and shows existence of a unital twisted trace in characteristic zero by scaling the Weyl generators with inverse factors. The square-zero primitive restriction together with the two-element field removes this scaling on \(X\) for every allowed automorphism. The source's newer comparison theorem makes the trace assumption unnecessary for a different conclusion; it explicitly keeps the existence question. Focused author/preprint, GitHub/Lean, and characteristic-two Weyl searches did not reveal the same negative result. This example makes no assertion about the separately restricted characteristic-zero question.
