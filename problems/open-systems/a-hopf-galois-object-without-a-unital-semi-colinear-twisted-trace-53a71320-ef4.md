# A Hopf–Galois object without a unital semi-colinear twisted trace

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-hopf-galois-object-without-a-unital-semi-colinear-twisted-trace-53a71320-ef4.md)

**Independently checked answer**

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

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
