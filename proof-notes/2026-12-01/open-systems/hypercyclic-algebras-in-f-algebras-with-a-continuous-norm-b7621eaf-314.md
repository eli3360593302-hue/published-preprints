# Hypercyclic algebras in $F$-algebras with a continuous norm

[Research question card](../../../problems/open-systems/hypercyclic-algebras-in-f-algebras-with-a-continuous-norm-b7621eaf-314.md)

## Original problem

Does every separable infinite-dimensional F-algebra admitting a continuous norm support a continuous linear T with a nonzero hypercyclic subalgebra?

F-algebra is associative with jointly continuous multiplication on complete metrizable TVS; continuous norm is a genuine norm continuous in that topology, which may be nonlocally convex. Every nonzero vector of the subalgebra must have dense orbit under T.

[Costa Jr.–Rocha journal DOI 10.1007/s00574-026-00534-2; arXiv v2 §4 Q2](https://arxiv.org/abs/2609.13983v1)

## Result

Yes. More generally, every prescribed dense countably infinite-dimensional subalgebra can be made invariant, with all its nonzero vectors hypercyclic. No boundedness or submultiplicative property of the continuous norm is required.

## Proof and verification

**Original task.** Costa Júnior–Rocha, [arXiv:2609.13983v2, §4 Question 2](https://arxiv.org/html/2609.13983v2#S4), also [the article](https://doi.org/10.1007/s00574-026-00534-2). Does every separable infinite-dimensional \(F\)-algebra admitting a continuous norm support an operator with a hypercyclic algebra? The scalar field is real or complex. The source's Proposition 4.2 already supplies a hypercyclic operator on the underlying space via Shkarin. Its Theorems 2.2 and 3.4 pay the Fréchet, hence locally convex, case. The point here is continuity of the actual conjugacy and its inverse in the potentially nonlocally convex topology. The searches on the title/author and on \(F\)-space linear transitivity with continuous norm, including code/formalization, located the Grivaux, Albanese and Shkarin locally convex results and the already cited underlying operator existence. They did not locate the same nonlocally convex statement.

**Scope.** Yes. More generally, every prescribed dense countably infinite-dimensional subalgebra can be made invariant, with all its nonzero vectors hypercyclic. No boundedness or submultiplicative property of the continuous norm is required.

## Transitivity on countable dense independent sets

Let \(X\) be a separable infinite-dimensional \(F\)-space and \(p\) a continuous norm on \(X\). Fix a complete translation-invariant metric \(d\) for its given topology. Let \(A,B\) be any countable dense linearly independent subsets of \(X\), enumerated without repetitions. We construct a continuous linear automorphism \(U\) carrying \(A\) onto \(B\). The topology throughout is that of \(d\); \(p\) is used to obtain finitely constrained functionals and control perturbations on scalar intervals.

Start with \(U_0=V_0=I\). Inductively let \(V_j=U_j^{-1}\); require both maps to be \(d\)-continuous and bounded as linear maps with respect to \(p\). At every step keep all established matches. For an odd step, let \(a\) be the first unmatched member of \(A\), let \(u=U_{j-1}a\), and let \(M\) be the span of the matched members of \(B\). Then \(u\notin M\) by independence. On the finite-dimensional subspace \(M+\mathbb K u\) define \(\phi(M)=0,\phi(u)=1\). The normed-space Hahn–Banach theorem for \((X,p)\) gives a \(p\)-bounded extension, which is continuous for \(d\). No completeness or separation assumption concerning quotients of \(X\) is involved in this particular application.

Choose an unmatched \(v\in B\) as close to \(u\) as desired in \(d\). Such choices exist because removing finitely many points from a dense subset of this space leaves a dense subset. Put \(w=v-u\), \(R=I+w\phi\). Then \(Ru=v\), \(R\) fixes \(M\), and whenever \(|\phi(w)|<1/2\),
\[
R^{-1}=I-\frac{w\phi}{1+\phi(w)}.
\]
Set \(U_j=R U_{j-1}\), \(V_j=V_{j-1}R^{-1}\). Explicitly the forward difference on \(x\) is \(w\phi(U_{j-1}x)\), and the inverse difference on \(x\) is \(-V_{j-1}w\,\phi(x)/(1+\phi(w))\). Both differences can be made \(p\)-operator norm \(<2^{-j}\). In the given topology both differences can also be made \(d\)-distance from zero \(<2^{-j}\) uniformly for \(p(x)\le j\). Indeed the scalar factors range over bounded intervals (or disks) by the fixed \(p\)-operator bounds and the denominator bound. For any scalar disk \(|t|\le C\), joint continuity of multiplication by scalars and compactness give \(\sup_{|t|\le C}d(tw,0)\to0\) as \(w\to0\); apply the same fact to the continuous image \(V_{j-1}w\). Continuity of \(p\) gives the asserted norm smallness and the denominator bound.

For an even step start instead with the first unmatched \(v\in B\), choose \(u\) close to it from the dense set \(U_{j-1}(A)\) after removing the finitely many matched images, and choose a \(p\)-bounded \(\psi\) with \(\psi(v)=1,\ \psi(M)=0\). Now prescribe \(R^{-1}=I+(u-v)\psi\), so \(Ru=v\). The inverse formula and the same two estimates give the forward and inverse differences with the same bounds. Thus both lists are exhausted by the alternating steps; every stage preserves previous matches.

Both sequences of maps converge in \(d\) uniformly on each \(p\)-bounded ball: after its radius, the tail bounds sum, and completeness gives pointwise limits \(U,V\) into \(X\). Linearity follows by pointwise convergence. The closed \(p\)-unit ball contains a \(d\)-neighborhood of zero, so the uniform convergence on that ball and continuity of the approximants give continuity at zero of both limits. The \(p\)-operator difference estimates give uniform bounds \(\sup_j\|U_j\|_{p\to p},\sup_j\|V_j\|_{p\to p}<\infty\). For fixed \(x\), the arguments \(V_jx\) lie in one \(p\)-bounded ball. Uniform convergence there gives \(d(U_j V_j x,U V_jx)\to0\), while continuity of \(U\) gives \(UV_jx\to U Vx\). Hence \(UVx=x\). Interchanging the two sequences shows \(VUx=x\). The completed matches survive the limit, proving \(U(A)=B\).

## Prescribe the invariant algebra

For any dense countably infinite-dimensional linear subspace \(E\subset X\), make a dense independent subset of \(E\) by choosing one vector from each nonempty basic open set, outside the span of the previous choices. A finite-dimensional subspace of a Hausdorff real or complex topological vector space is closed, and a proper subspace has empty interior, so each choice exists. Extend this independent set to a Hamel basis \(B\) of \(E\); it remains countable and dense.

Take a continuous linear hypercyclic operator \(S\) on \(X\), which exists by the source's [Proposition 4.2](https://arxiv.org/html/2609.13983v2#S4). Fix a hypercyclic vector \(x\). Its forward orbit \(A=\{S^n x:n\ge0\}\) is dense and linearly independent: a finite dependence would put the entire orbit in a finite-dimensional invariant subspace. Every nonzero element of its span is hypercyclic. To see this even in the nonlocally convex case, let \(P\) be a nonzero polynomial and form the Hausdorff quotient by \(\overline{P(S)X}\). This is an \(S\)-invariant closed subspace, so the quotient operator has a dense orbit given by the image of \(x\), and is annihilated by \(P\). Thus its orbit spans a finite-dimensional subspace, necessarily the entire quotient. A nonzero finite-dimensional real or complex space has no hypercyclic linear operator: on its complex dual (complexification of the real dual if needed) use an eigenfunctional. Its image on the original space is a nonzero real linear scalar subspace of \(\mathbb C\), and the moduli along the image orbit are geometric, so the image orbit is not dense. The quotient is consequently zero. Since \(P(S)\) is continuous with dense range and commutes with \(S\), the orbit of \(P(S)x\) is dense.

Apply the proved automorphism result to \(A,B\), and put \(T=USU^{-1}\). It sends \(E=U(\operatorname{span} A)\) to itself, and every nonzero member of \(E\) is now hypercyclic for \(T\). Finally, if \(X\) is an \(F\)-algebra, the algebra generated by a countable dense set is countably spanned by finite products, hence dense and of countably infinite algebraic dimension. Use this as \(E\), or use any prescribed dense countably infinite-dimensional subalgebra. This completes the original question.
