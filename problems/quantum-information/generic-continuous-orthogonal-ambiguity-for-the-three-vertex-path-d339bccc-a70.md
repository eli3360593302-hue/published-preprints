# Generic continuous orthogonal ambiguity for the three-vertex path

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/generic-continuous-orthogonal-ambiguity-for-the-three-vertex-path-d339bccc-a70.md)

**Independently checked answer**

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

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
