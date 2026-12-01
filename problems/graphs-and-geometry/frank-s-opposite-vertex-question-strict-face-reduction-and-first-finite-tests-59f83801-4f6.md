# Frank's opposite-vertex question: strict-face reduction and first finite tests

**Partial progress**

## Original problem

Is it true that if all vertices of a base polytope B are in $\{0,1,-1\}^n$ and $0 \in B$, then B has a vertex v such that -v is also a vertex?

As in the source; definitions in the surrounding section of the source.

[Open-problem page: Opposite vertices of base polyhedra (UnsolvedMath AMR-029-0058;](https://oldlemon.cs.elte.hu/egres/open/List_of_open_problems)

## Result

If $\varnothing\ne S\ne V$ has $f(S)=0$, the face $x(S)=0$ is the product of the bases of the restriction to $S$ and the contraction by $S$. To see the sufficiency of the two component inequalities, put $R=A\cap S$ and $U=A\setminus S$. Then

$$
x(A)\le f(R)+f(S\cup U)-f(S)\le f(R\cup U)
$$

by submodularity across $A$ and $S$. Necessity follows by restriction and taking sets $S\cup U$. Both factors contain the origin and retain the ternary coordinate bounds because each is a projection of the face. Opposite vertices of both factors give opposite vertices of the product face, which are vertices of the full polyhedron. Thus a smallest possible counterexample satisfies $f(S)>0$ on every nonempty proper set; it has $f$ equal to 1 on all singletons and co-singletons, and contains every unit difference $e_i-e_j$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
