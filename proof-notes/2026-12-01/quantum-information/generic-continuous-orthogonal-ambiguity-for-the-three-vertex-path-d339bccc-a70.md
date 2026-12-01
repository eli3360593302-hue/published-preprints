# Generic continuous orthogonal ambiguity for the three-vertex path

[Research question card](../../../problems/quantum-information/generic-continuous-orthogonal-ambiguity-for-the-three-vertex-path-d339bccc-a70.md)

## Original problem

For r≥3 and a forest G whose components have ≥3 vertices, for generic T in V_G: Q∈O(d) satisfies Q•T∈V_G iff Q is a signed permutation whose permutation is a graph automorphism of G.

[Section 4.5, Conjecture 4.2](https://arxiv.org/abs/2402.10089)

## Result

To show surjectivity for generic $f$, take the particular allowed polynomial $f_0=x^3+z^3+x^2y$. Use the two skew input vector fields

$$
D_1=z\partial_x-x\partial_z,\qquad
 D_2=z\partial_y-y\partial_z ,
$$

which are the infinitesimal actions of curves $Q(t)^{\mathsf T}$ in $\mathrm{SO}(3)$ with $Q(0)=I$. At $f_0$, the derivatives are

$$
D_1 f_0=3x^2z-3xz^2+2xyz,\qquad
 D_2 f_0=x^2z-3yz^2.
$$

Hence the two corresponding columns of $D\Psi_{f_0}(I)$ are $(3,-3)^{\mathsf T}$ and $(1,0)^{\mathsf T}$, with determinant $3$. The same minor is a polynomial in the eight coefficients. Its nonvanishing set $U$ is therefore nonempty Zariski open and dense in $V$. For each $f\in U$, $D\Psi_f(I)$ has rank two. The regular-level implicit function theorem, applied in a real smooth chart of $\mathrm{SO}(3)$ around $I$, gives a one-dimensional submanifold of exact solutions through $I$. Every sufficiently small nonidentity point on it is outside the finite set of signed permutation matrices. Thus it cannot have the form demanded by Conjecture 4.2. If one also requires that $Q\bullet T$ lie in the same generic open subset, this holds near $I$ by continuity and openness of $U$.

## Proof and verification

**Original question.** Marina Garrote-López and Monroe Stephenson, [arXiv:2402.10089v1 §4.5, Eq. (9) and Conjecture 4.2](https://arxiv.org/html/2402.10089v1#S4.SS5), also [MiS Preprint 36/2024](https://www.mis.mpg.de/publications/preprint-repository/article/2024/issue-36). They ask, for forests with at least three vertices in every component, whether the pointwise orthogonal admissible set for a generic symmetric tensor consists precisely of the signed graph automorphisms. The answer is no already for order \(r=3\) and the path on three vertices. In that case there is a real one-dimensional family through the identity for each tensor in a nonempty Zariski-open subset.

**Scope.** 反驳 Eq. (9) 与 Conj. 4.2 规定的泛型逐张量命题。三阶、单分支三顶点树合法，实正交连续自由度在 Zariski 开稠密的原约束张量集上成立。

## 1. The exact sparsity space for this path

Use \(G=1-2-3\). Equation (9) imposes zero on entries whose **distinct-index support induces a disconnected graph**. In degree three the only disconnected nonempty support is \(\{1,3\}\). The three-element support \(\{1,2,3\}\) is connected. Thus the symmetric zero list consists of \(T_{113}=T_{133}=0\) and their permutations. Identify symmetric tensors with their homogeneous cubics \(f(x,y,z)\) using \(f(v)=T(v,v,v)\). The space \(V\) of allowed cubics is the eight-dimensional linear space cut out by the coefficients of \(x^2z\) and \(xz^2\). The equivalent coefficient constraints differ from the two tensor coordinates by nonzero factors of \(3\), with no effect on their zero set.

The condition \(\mathcal G_T(\mathcal V_G)\) in §4.2 concerns an individual generic \(T\). It asks whether \(Q\bullet T\) belongs to the same space. In polynomial coordinates the action is \(f(v)\mapsto f(Q^{\mathsf T}v)\). We use both features of the original definition. In Example 4.4 the prose after the path automorphism calculation makes an inconsistent claim about consecutive entries of an index tuple. At \(r=3\), e.g. \(T_{132}=T_{123}\) is allowed by Eq. (9). Our support and pointwise membership test use the equations defining the conjecture.

## 2. The exact rank and the local fiber

For \(f\in V\) define the smooth map
\[
 \Psi_f:\mathrm{SO}(3)\to\mathbb R^2,\qquad
 \Psi_f(Q)=\bigl([x^2z] f(Q^{\mathsf T}v),[xz^2] f(Q^{\mathsf T}v)\bigr),
 \quad v=(x,y,z)^{\mathsf T}.
\]
Its zero set is exactly the positive-determinant part of the pointwise admissible set, and \(\Psi_f(I)=0\). Its derivative at \(I\) in any fixed skew direction is linear in the coefficients of \(f\).

To show surjectivity for generic \(f\), take the particular allowed polynomial \(f_0=x^3+z^3+x^2y\). Use the two skew input vector fields
\[
 D_1=z\partial_x-x\partial_z,\qquad
 D_2=z\partial_y-y\partial_z ,
\]
which are the infinitesimal actions of curves \(Q(t)^{\mathsf T}\) in \(\mathrm{SO}(3)\) with \(Q(0)=I\). At \(f_0\), the derivatives are
\[
 D_1 f_0=3x^2z-3xz^2+2xyz,\qquad
 D_2 f_0=x^2z-3yz^2.
\]
Hence the two corresponding columns of \(D\Psi_{f_0}(I)\) are \((3,-3)^{\mathsf T}\) and \((1,0)^{\mathsf T}\), with determinant \(3\). The same minor is a polynomial in the eight coefficients. Its nonvanishing set \(U\) is therefore nonempty Zariski open and dense in \(V\). For each \(f\in U\), \(D\Psi_f(I)\) has rank two. The regular-level implicit function theorem, applied in a real smooth chart of \(\mathrm{SO}(3)\) around \(I\), gives a one-dimensional submanifold of exact solutions through \(I\). Every sufficiently small nonidentity point on it is outside the finite set of signed permutation matrices. Thus it cannot have the form demanded by Conjecture 4.2. If one also requires that \(Q\bullet T\) lie in the same generic open subset, this holds near \(I\) by continuity and openness of \(U\).

The rank calculation at \(f_0\) certifies a polynomial nonidentity, so the example is not relying on nongeneric symmetries of \(f_0\). It establishes a continuum of valid positive-determinant transformations of each generic tensor.

## 3. Scope and closest comparison

The original is a claim about \(T\) in the linear variety of Eq. (9). It does not require a latent distribution for the counterexample. In addition, each homogeneous real cubic occurs as the third cumulant polynomial of a centered vector with identity covariance. Write the cubic as a finite real linear combination of cubes of linear forms, using polarization. For each summand, choose an independent centered two-point scalar with the prescribed third moment and arbitrarily small positive variance. For fixed variance its standardized third moment ranges over the whole real line as the two-point weight ranges over \((0,1)\). Choose the variances so that their mapped covariance sum is strictly below the identity, and add an independent centered Gaussian vector with the remaining covariance. The third cumulant adds and the Gaussian contributes zero. This realizes exactly the required third cumulants and Eq. (9); no stronger graphical independence interpretation is needed.

The closest precursor is [Mesters–Zwiernik arXiv:2206.13668v4, Supplement §S2, Lemma S4, Lemma S5 and the paragraph before Theorem S7](https://arxiv.org/html/2206.13668v4). It supplies the orthogonal-action derivative and calls out the expected minimum number of constraints. The general isolation equivalence as stated in S5 cannot itself turn an underdetermined real linearization into a curve: even \(x^2+y^2=0\) has an isolated real point with zero linearization. For the exact original path and cubic sparsity, the rank-two minor above ensures that the real solutions actually integrate by the regular-level theorem. The same precursor's main source investigates diagonal and reflectional patterns and does not state the three-vertex generic path conclusion. The authors’ bibliographies, MiS public report, arXiv, and GitHub/Lean plus follow-on queries were checked on 2026-12-01. No path-specific regular rank calculation or complete same-range counterexample was located.
