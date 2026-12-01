# Tangent ring characteristic can increase on nonunital categories

[Research question card](../../../problems/open-systems/tangent-ring-characteristic-can-increase-on-nonunital-categories-c6dd339e-039.md)

## Original problem

Let C be one of the following categories: Ring_n, all (possibly non-unital) rings with all zero-, addition-, and multiplication-preserving homomorphisms; CRing_n, its full subcategory of commutative rings; Ring_1, the full subcategory of unital rings with arbitrary ring homomorphisms (not required to preserve the unit); or CRing_1, its full subcategory of commutative unital rings. Write char(R) for the least positive integer n such that n x=0 for every x in R, and write char(R)=infinity if no such n exists. Although the tangent structure on CRing_u with T(R)=R[x]/(x^2) preserves characteristic (and also defines one on CRing_1), does there exist a tangent structure (T,p,0,+,ell,c) on C and an object R of C for which char(T(R)) differs from char(R), while, for every object R of C, there is a number n_R such that char(T(R))=n_R char(R) and char(T^2(R))=char(T(R))?

[Section 6.1](https://arxiv.org/abs/2602.15807)

## Result

There exists a single tangent structure on all commutative possibly-nonunital rings with all ring homomorphisms for which $T(\mathbb F_3)$ has characteristic $6$. The construction also works on all possibly-nonunital associative rings. For every object of either category, $\mathrm{char}(TR)=n_R\mathrm{char}(R)$ for an integer $n_R\in\{1,2\}$ and $\mathrm{char}(T^2R)=\mathrm{char}(TR)$. On the two categories of unital rings with maps allowed to fail to preserve units, **every** tangent structure preserves characteristic.

## Proof and verification

Florian Schwarz, [The dimension of the tangent bundle and the universality of the vertical lift, arXiv:2602.15807v1](https://arxiv.org/pdf/2602.15807v1#page=25), §6.1 following Example 6.11, with Corollary 6.10. This answers the existence question on the allowed categories. It also gives a classification of the yes/no question separately for all four categories listed there.

**Scope.** There exists a single tangent structure on all commutative possibly-nonunital rings with all ring homomorphisms for which $T(\mathbb F_3)$ has characteristic $6$. The construction also works on all possibly-nonunital associative rings. For every object of either category, $\mathrm{char}(TR)=n_R\mathrm{char}(R)$ for an integer $n_R\in\{1,2\}$ and $\mathrm{char}(T^2R)=\mathrm{char}(TR)$. On the two categories of unital rings with maps allowed to fail to preserve units, **every** tangent structure preserves characteristic.

## The assignment

First work in $\mathsf{CRing}_n$. Define $H(R)$ to be the set of $x\in R$ with $2x+x^2=0$, with law $x\circ y=x+y+xy$. In the unitalization $\mathbb Z\oplus R$, the map $x\mapsto 1+x$ is an isomorphism from this set with its law to the subgroup of the multiplicative group consisting of elements congruent to $1$ in $\mathbb Z$ whose squares are $1$. Hence $H(R)$ is an abelian group of exponent dividing two. Every possibly-nonunital ring map induces the stated functor on these groups, since it preserves the equation and law. This functor preserves finite products: the equation and law hold separately in each coordinate. In particular it takes the terminal zero ring to the trivial group.

Let $Z(V)$ denote the ring with underlying abelian group $V$ and identically zero product. Give
\[
 L(R)=Z(H(R))
\]
its natural internal additive group structure, with group operation given by the underlying ring addition, which is $\circ$ on its labels. All these structure maps are ring homomorphisms between zero-product rings. If $V$ is an abelian group of exponent dividing two, then $H(Z(V))$ identifies canonically with $V$: the defining equation becomes $2x=0$ and the law becomes the original addition. On maps between these zero-product rings this identification is the same map on the underlying sets. Thus $L(L(R))=L(R)$ under the canonical identification. The component $\nu_R:L^2(R)\to L(R)$ is an internal group isomorphism, and $\nu_{L(R)}=L(\nu_R)$ since both are the identity in these coordinates. This verifies the additive assignment axioms of Ikonicoff–Pacaud Lemay–Van der Linden, [From Abelianization to Tangent Categories](https://tac.mta.ca/tac/volumes/45/26/45-26.pdf), Definition 2.1. Their Theorem 3.5 gives a Cartesian Rosický tangent structure, hence an ordinary tangent structure, with $T(R)=R\times L(R)$.

For concreteness, put $M=L(R)$. Then $TR=R\times M$ and $T^2R=R\times M^3$, with coordinates $(r,u,v,w)$ for inner, outer, and mixed directions. The projection and zero use the first factor and zero tangent coordinate. The fiber sum uses the addition in $M$, the flip sends $(r,u,v,w)$ to $(r,v,u,w)$, and the lift sends $(r,u)$ to $(r,0,0,u)$. The vertical-lift map sends $(r,u_1,u_2)$ in the fiber square to $(r,u_2,0,u_1)$ with the source's order of projections. Its image is the pullback of $T(p_R)$ along $0_R$, since $T(p_R)(r,u,v,w)=(r,v)$. Thus the central pullback of Schwarz Definition 2.3 is visible directly. Its preservation is included in the additive assignment theorem. For the commutative construction it also follows directly because $H$ is defined by a coordinate equation and law, so it preserves limits, as does $Z$.

On the category $\mathsf{Ring}_n$ of all associative possibly-nonunital rings, first apply $R\mapsto R_{\rm comm}$, the quotient by the two-sided ideal generated by all ordinary commutators, and use $L(R)=Z(H(R_{\rm comm}))$. This quotient commutes with finite products: inclusion of the commutator ideal of a product in the product of the ideals is componentwise, and the reverse inclusion holds by using commutators and the ideal operations entirely in a chosen factor, with zeros in all other factors. The quotient acts as the identity on zero-product rings and their maps. The same proof of the additive assignment axioms and the same theorem consequently give $TR=R\times L(R)$ in $\mathsf{Ring}_n$.

## Characteristics

If $H(R)$ is trivial, use $d_R=1$, and otherwise use $d_R=2$. In the associative case use $H(R_{\rm comm})$ in its place. Then $\mathrm{char}(M)=d_R$ and
\[
 \mathrm{char}(TR)=\operatorname{lcm}(\mathrm{char}R,d_R)
                 =\mathrm{char}(T^2R)
\]
since $T^2R\cong R\times M^3$ as rings. For finite characteristic the displayed lcm equals $n_R\mathrm{char}R$ with $n_R=1$ or $2$, and for infinite characteristic both sides are infinite and one may take $n_R=1$. In $\mathbb F_3$ the element $x=1$ satisfies $2x+x^2=0$ and is nonzero. Thus $d_R=2$ at this object and $\mathrm{char}(T\mathbb F_3)=6$.

## Why unital objects with non-unit-preserving maps behave differently

Let $R$ be an object of $\mathsf{Ring}_1$ or $\mathsf{CRing}_1$, and $B=TR$ for any tangent structure there. The endofunctor ensures that $B$ itself is unital. The projection $p:B\to R$ is split by the zero section $z:R\to B$, hence surjective. It follows that $p(1_B)=1_R$ because it acts as a two-sided unit on every element in the image. The pullback $B\times_R B$ is the ordinary ring of pairs (it is unital with identity $(1_B,1_B)$, so also a pullback among unital objects and arbitrary ring maps). For $b,b'\in\ker p$, the elements $(b,0)$ and $(0,b')$ in this pullback multiply to zero. By the fiber addition unit laws, the fiber addition map sends them to $b$ and $b'$ respectively, because $z(0)=0$. Since the fiber addition map is a ring map, $bb'=0$. Thus $\ker p$ has zero multiplication. The idempotent $1_B-z(1_R)$ belongs to this kernel, so is both idempotent and square-zero, and hence is zero. Therefore $z$ as well as $p$ is unit-preserving. The characteristic of a unital ring is the additive order of its unit, and a split unit-preserving pair forces these orders to agree, including the infinite and zero-ring cases.

## Prior construction and new input

The 2026 TAC article supplies the general linear/additive assignment theorem. Its ring example uses the abelianization reflector, for which the ring quotient cannot increase characteristic. Schwarz gives the numerical restrictions and explicitly raises whether a change occurs. The involutory quasi-unit group followed by zero multiplication is a different, product-preserving idempotent assignment, and its exponent is independent of the additive exponent of the original ring. The original title, author's topic listings, exact search on characteristic/involutions, and searches for the construction in preprints and GitHub/Lean located no prior instance paying this characteristic-changing conclusion.
