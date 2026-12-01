# Condensed Moore–Schmidt as an isomorphism on all test objects

[Research question card](../../../problems/open-systems/condensed-moore-schmidt-as-an-isomorphism-on-all-test-objects-1fcc7f57-873.md)

## Original problem

Let G be a discrete group acting continuously on an extremally disconnected compact Hausdorff space X, and let U be a compact abelian group. Regard U with the trivial ring structure in the paper's condensed-cohomology construction, so that H^1(G,X,U) is the first condensed group-cohomology group whose value at the point identifies with continuous U-valued cocycles rho: G x X -> U satisfying rho(hg,x) = rho(h,g.x) + rho(g,x), modulo continuous coboundaries rho(g,x) = f(g.x) - f(x) for continuous f: X -> U. Can one formulate and prove, by an abstract manipulation in condensed homological algebra, that [rho] = 0 in H^1(G,X,U) if and only if, for every continuous character chi in hat{U} = Hom_cont(U,T), the class [chi o rho] is zero in H^1(G,X,T)?

[Section 4.5](https://arxiv.org/abs/2503.22699)

## Result

Condensed Moore–Schmidt as an isomorphism on all test objects.

$G$ is any discrete group, $X$ any extremally disconnected compact Hausdorff $G$-space, and $U$ any compact Hausdorff abelian group with trivial coefficient action. Use the trivial analytic structure on the condensed ring $\mathbb Z$, so coefficients are all condensed abelian groups. There is no countability, metric, ergodicity or measure assumption. The claim is in condensed abelian groups over all extremally disconnected test spaces.

## Proof and verification

[Bihlmaier–Ruoff–Schmale, Aspects of Condensed Mathematics, arXiv:2503.22699v1, §4.5.4, final paragraph](https://arxiv.org/pdf/2503.22699v1#page=328).

**Scope.** $G$ is any discrete group, $X$ any extremally disconnected compact Hausdorff $G$-space, and $U$ any compact Hausdorff abelian group with trivial coefficient action. Use the trivial analytic structure on the condensed ring $\mathbb Z$, so coefficients are all condensed abelian groups. There is no countability, metric, ergodicity or measure assumption. The claim is in condensed abelian groups over all extremally disconnected test spaces.

Put $A=\widehat U$ with the discrete topology. Write $\underline V$ for the condensed object associated to a topological abelian group $V$ and $\mathcal H^1_G(X,V)$ for the condensed cohomology object of the source. The map induced by the characters is a natural isomorphism
\[
 \mathcal H^1_G(X,U)\ \xrightarrow{\ \simeq\ }\
 \underline{\operatorname{Hom}}\bigl(\underline A,\mathcal H^1_G(X,\mathbb T)\bigr).
 \tag{1}
\]
In particular, on every test space, a class vanishes if and only if all its character images vanish. At the point this is exactly the vanishing criterion for the continuous cocycles and coboundaries of Definition 4.5.29.

## Exact model for the cohomology

In the notation of source §4.5, the coefficient object $M_V$ is the internal Hom from the underlying free condensed module $\mathbb Z[X]$ to $\underline V$, given its $G$-action by pullback on $X$. The invariants of $M_V$ are derived in the condensed category. This describes the object denoted $H^1(G,X,V)$ at the end of the source, irrespective of its reuse of the subscript $G$ for the Hom with the pullback action.

For each extremally disconnected compact test space $S$, evaluating a condensed abelian group at $S$ is exact (Corollary 4.2.5 and Proposition 4.2.9). The evaluated invariants functor is $\operatorname{Hom}_{G\text{-}\mathsf{CondAb}}(\mathbb Z[S]_{\rm triv},-)$. An evaluated bar resolution is the augmented homogeneous bar complex $\mathbb Z[G^{n+1}\times S]\to\mathbb Z[S]$, with diagonal left $G$-action on the tuple and no action on $S$. Exactness follows from the usual nonequivariant insertion of the identity contracting the underlying augmented complex. The $n$th term is induced from the coproduct of copies of $\mathbb Z[S]$ indexed by $G^n$, and thus projective: induction is left adjoint to the exact underlying module functor, and $\mathbb Z[S]$ is projective. Consequently the bar cochains compute $H^1$ on each $S$. The adjunction for the free module and $\mathbb Z[Y]\otimes\mathbb Z[Z]=\mathbb Z[Y\times Z]$ (Lemma 4.2.27) identifies those cochains with
\[
 C_S^n(V)=C(S\times G^n\times X,V).
\]
All displayed products are the actual topological products here: the compact factors are compact Hausdorff and $G^n$ is discrete. In the source's convention the first coboundary sends $f$ to $(s,g,x)\mapsto f(s,gx)-f(s,x)$, and the kernel of the second is exactly $\rho(s,hg,x)=\rho(s,g,x)+\rho(s,h,gx)$. The identifications commute with restriction in $S$ and postcomposition in $V$. In particular no projectivity of $S\times X$ is needed.

## Divisibility on a test object

Write $K_S=C(S\times X,\mathbb T)^G$. Fix $m\ge 1$. Given an invariant $f_0:X\to\mathbb T$, choose finitely many open arcs covering the circle with each closure contained in a larger root-chart arc $U_i$ for multiplication by $m$. The closure of the preimage of the smaller arc is clopen by extremal disconnectedness, is $G$-invariant, and is contained in $f_0^{-1}(U_i)$. These clopens cover $X$. Successive set differences give a disjoint invariant clopen partition. Compose $f_0$ with the appropriate continuous local root on each partition element. This gives an invariant continuous root on $X$.

For an invariant $f:S\times X\to\mathbb T$, compactness of $X$ and continuity give continuity of $s\mapsto f(s,\cdot)$ for the supremum circle metric. For example, at each $s_0$ a finite cover of $X$ by product neighborhoods bounds $d(f(s,x),f(s_0,x))$ uniformly for $s$ near $s_0$. The compact zero-dimensional space $S$ has a finite disjoint clopen partition on each block of which $f(s,\cdot)$ is uniformly within a circle distance less than $1/4$ of $f(s_i,\cdot)$ at a selected point $s_i$. On that block take the root just constructed for $f(s_i,\cdot)$ and add the principal continuous root of $f(s,\cdot)-f(s_i,\cdot)$ in the arc $(-1/4,1/4)$ of $\mathbb R/\mathbb Z$. It is continuous and invariant and its $m$-fold multiple is $f$. Therefore $K_S$ is divisible. Using the same argument with the trivial group shows that $C_S^0(\mathbb T)$ is divisible. Neither construction assumes that $S\times X$ is extremally disconnected.

## Character comparison

Pontryagin duality identifies $U$ with the pointwise topology on $\operatorname{Hom}_{\mathsf{Ab}}(A,\mathbb T)\subset\mathbb T^A$. Thus composition with each character identifies $C_S^\bullet(U)$ with $\operatorname{Hom}_{\mathsf{Ab}}(A,C_S^\bullet(\mathbb T))$ in the degrees at issue. Let $B_S^1$ and $Z_S^1$ be the circle coboundaries and cocycles. The two short exact sequences
\[
 0\to K_S\to C_S^0(\mathbb T)\to B_S^1\to0,\qquad
 0\to B_S^1\to Z_S^1\to H^1(C_S^\bullet(\mathbb T))\to0
\]
are split as sequences of ordinary abelian groups. The first splits since the kernel $K_S$ is divisible, hence injective. The second splits because $B_S^1$ is an image of a divisible group and hence itself divisible and injective. Applying $\operatorname{Hom}_{\mathsf{Ab}}(A,-)$ gives image equal to $\operatorname{Hom}(A,B_S^1)$ and induces the canonical isomorphism of the first cohomologies. In particular, compatible families of character classes lift as well as detect zero. The splitting need not be natural: the comparison map is canonical and is natural in $S$ because it was defined by postcomposition with characters.

For a discrete abelian $A$ and any condensed abelian $F$, the test value of the internal Hom from $\underline A$ is $\operatorname{Hom}_{\mathsf{Ab}}(A,F(S))$. This follows by expressing $A$ by a presentation with free abelian groups: passage to the associated condensed groups preserves sums and cokernels of discrete groups (it is the left adjoint to evaluation at the point), tensor with $\mathbb Z[S]$ preserves colimits, and $\operatorname{Hom}(\mathbb Z[S],F)=F(S)$. The presentation then imposes exactly the ordinary group relations on the chosen sections. We have identified (1) on every test $S$, proving (1).

## Relationship to existing theorems

The same source states the topological point criterion as Theorem 4.5.32 and then explicitly requests a proof in the condensed setting in its closing paragraph. Jamneshan–Tao, [An uncountable Moore–Schmidt theorem](https://doi.org/10.1017/etds.2022.36), Thm. 1.6 and §§3–4, give the measurable-category analogue. They use the same general idea of correcting transfer functions by an abelian-group retraction, with a measurable global root selector. Such a selector is unavailable on the topological circle. The invariant clopen root construction, uniform parameter argument, and identification on all condensed test objects supply the condensed assertion. The complete pointwise criterion was already stated by the source. The contribution here is a proof in its requested condensed language, with the stronger canonical isomorphism on the entire cohomology object. Searches by the original title, theorem name, arXiv ID and condensed characters/cohomology found no prior statement of (1).
