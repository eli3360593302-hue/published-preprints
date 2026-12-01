# Finite free group-sets are skeletal but need not be strongly skeletal

[Read the full proof](../../proof-notes/2026-12-01/open-systems/finite-free-group-sets-are-skeletal-but-need-not-be-strongly-skeletal-0c49bb06-c20.md)

**Independently checked answer**

## Original problem

Does there exist an essentially small category A equipped with an isomorphism-invariant degree function deg: Ob(A) -> N and an orthogonal factorization system (A_-,A_+) such that every nonisomorphism in A_- strictly lowers degree and every nonisomorphism in A_+ strictly raises degree, for which every morphism in A_- is a split epimorphism and no two distinct morphisms in A_- have the same set of sections, but which is not strongly skeletal; equivalently, can one find morphisms p: a -> b and p': a -> b' in A_- with identical sets of pseudo-sections {i: c -> a | p i is an isomorphism} = {i: c -> a | p' i is an isomorphism}, yet with no isomorphism phi: b -> b' satisfying phi p = p'?

[Remark 5.4](https://arxiv.org/abs/2303.06206)

## Result

Now take $X=G\sqcup G$, $Y=G$, and $p,p':X\to Y$ given by the identity on both orbits for $p$, and identity on the first orbit and left multiplication by $\sigma$ on the second for $p'$. Both are equivariant surjections. A pseudo-section of either can only have domain isomorphic to $G$. Conversely every equivariant $i:G\to X$ is a pseudo-section of both, since it selects one orbit and its composite with either surjection is an equivariant bijection of torsors. The two sets of pseudo-sections are exactly equal. If $\phi p=p'$ with $\phi:Y\to Y$ an isomorphism, restriction to the first orbit forces $\phi=1$; restriction to the second then fails. This proves failure of the original strong condition.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
