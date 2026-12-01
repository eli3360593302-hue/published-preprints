# Eighteen points are necessary and sufficient to realize all 70 Kuratowski boundary patterns

**Independently checked answer**

## Original problem

For a nonempty topological space (X,T), let a(B)=X\setminus B, b(B)=cl_X(B), i(B)=int_X(B), and f(B)=cl_X(B)\cap cl_X(X\setminus B) for every B⊆X. Compose operators from right to left, so pq(B)=p(q(B)). Let S={id,b,i,bi,ib,bib,ibi,0,f,if,fif,bif,ff,fb,fi,fbi,fib}, where id(B)=B and 0(B)=∅, and let L=S∪{ap:p∈S}; retain these as 34 operator labels even when some define identical maps on a particular space. For each A⊆X, its equality pattern is the equivalence relation on L defined by p∼_A q if and only if p(A)=q(A), for every p,q∈L. Exactly 70 such patterns are realizable as the nonempty space and its subset vary; these patterns are called ψ-numbers. A finite space realizing all 70 patterns is known to exist, while the computed maximum number realized in one 11-point space is 59. What is the minimum |X| among nonempty finite topological spaces (X,T), without any separation assumption, such that for every one of the 70 realizable patterns there exists A⊆X inducing that pattern: is this minimum 13, with a 13-point example and no 12-point example?

[Section 5.3](https://arxiv.org/abs/2210.10928)

## Result

**Result.** The minimum size of a space realizing every one of the 70 patterns is **18**. Sections 1–3 exclude size at most 17. Section 4 gives the explicit 18-point space and a checkable seed for each pattern.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
