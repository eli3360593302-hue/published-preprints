# Nonisomorphic nontrivial compact subideals on the same Z_p

[Research question card](../../../problems/graphs-and-geometry/nonisomorphic-nontrivial-compact-subideals-on-the-same-z-p-9021fc7d-9e5.md)

## Original problem

Is there one Banach space E with two non-isomorphic closed two-sided ideals of K(E) neither of which is an ideal of L(E)? Can E be a direct sum Z_p of (3.1)?

Same E for both ideals; operator norm closed; Banach algebra isomorphism. For the displayed refinement, Z_p built from (3.1), 1<p<∞ and X,Y as specified in §3.

[Tylli–Wirzenius arXiv:2510.17310v1 printed p.17, §3 after Remarks 3.5, before Example 3.6.](https://arxiv.org/html/2510.17310v1#S3)

## Result

Nonisomorphic nontrivial compact subideals on the same Z_p.

Tylli–Wirzenius, *Structure of closed subideals of L(X)*, [arXiv:2510.17310v1, §3, printed p.17, Problem after Remarks 3.5](https://arxiv.org/html/2510.17310v1#S3), ask whether two closed nontrivial K(E)-subideals of L(E) can be nonisomorphic, and whether one can take E of form Z_p in (3.1). Both answers are affirmative, with one construction for each prescribed 1<p<∞. The two ideals of K(E) below both fail to be ideals of L(E). Their quotients by the intrinsic approximable ideal have different multiplication: the first is square-zero and the second has a nonzero square.

## Proof and verification

## Result

Tylli–Wirzenius, *Structure of closed subideals of L(X)*, [arXiv:2510.17310v1, §3, printed p.17, Problem after Remarks 3.5](https://arxiv.org/html/2510.17310v1#S3), ask whether two closed nontrivial K(E)-subideals of L(E) can be nonisomorphic, and whether one can take E of form Z_p in (3.1). Both answers are affirmative, with one construction for each prescribed 1<p<∞. The two ideals of K(E) below both fail to be ideals of L(E). Their quotients by the intrinsic approximable ideal have different multiplication: the first is square-zero and the second has a nonzero square.

Use real Banach spaces, which the source allows. Write A(F,G) for the norm closure of finite-rank operators, and abbreviate A(F,F)=A(F). All closures are in operator norm. Approximable operators form a two-sided operator ideal.

## Spaces supplying two different kinds of blocks

Use the JFA paper by the same authors, [*Closed ideals in the algebra of compact-by-approximable operators*, arXiv:2105.08403v1](https://arxiv.org/html/2105.08403v1), Theorem 2.8 / Example 2.9. It gives a subspace U of ell^{3/2} with a compact nonapproximable endomorphism R, and a subspace V of ell^4 with a compact endomorphism S such that S^2 is nonapproximable. In the source one can even require all positive powers of S to be nonapproximable. U is separable and reflexive with cotype 2, and V has type 2.

The quotient form of the Lindenstrauss construction supplies a Banach space H with H^{**} having a Schauder basis and H^{**}/H isomorphic to U. See Lindenstrauss–Tzafriri, *Classical Banach Spaces I*, Theorem 1.d.3, applied to separable U. This is the same construction cited before Example 4.2 of arXiv:2105.08403v1. Set X=H^{**}, taking Q:X→U to be the canonical quotient composed with the chosen isomorphism. The embedded H is canonical in its bidual. Then X has the approximation property, and Q^*:U^*→X^*=H^{***} is an isomorphism onto the kernel of restriction H^{***}→H^*. This restriction has a bounded canonical right inverse, so Q^* has a bounded left inverse L:X^*→U^*. Since the nonapproximable compact R shows U has no approximation property, U^* also has none by dual AP implying primal AP. Thus X^* fails the approximation property, as required in (3.1).

The operator T_0=RQ:X→U is compact and nonapproximable. In fact if it were approximable, T_0^*=Q^*R^* would be approximable. Composing by L would make R^* approximable, hence R^{**} approximable. Because U is reflexive, that would make R approximable. This pays the cotype-2 target condition while preserving the nonapproximable map out of the approximation-property space X.

Let C be the Hilbertian direct sum of countably many copies of U, so C has cotype 2. Put Y=C⊕V (any fixed standard finite direct-sum norm), W=(⊕_{j≥1} X_j)_{ell^p} with X_j=X, and E=Y⊕_p W. This is exactly E=Z_p of (3.1). For example, K(X,Y) strictly contains A(X,Y) because the inclusion of T_0 into any copy of U followed by its coordinate projection recovers T_0. These copies also yield arbitrarily many linearly independent classes modulo A(X,Y). W has the approximation property by finite-coordinate truncation and approximation on each coordinate (X even has a Schauder basis). Thus K(F,W)=A(F,W) for every Banach space F.

One further input is the Kwapien–Maurey–John theorem as assembled in the JFA paper, [Theorem 2.2, (2.1)](https://arxiv.org/html/2105.08403v1). Since V has type 2 and C has cotype 2, every compact V→C is approximable. This is used only in this direction, for the left product below.

## Two closed ideals in K(E)

Use the complemented pieces Y, C, V and X_1 in E, and denote the projection to a piece by P with that subscript. Define
\[
\begin{aligned}
 J_1&=\{T\in\mathcal K(E):P_YT|_Y\in\mathcal A(Y),\
                          P_YT|_{X_1}\in\mathcal A(X_1,Y)\},\\
 J_2&=\{T\in\mathcal K(E):P_CT|_Y\in\mathcal A(Y,C),\
                          P_CT|_{X_1}\in\mathcal A(X_1,C)\}.
\end{aligned}
\]
They are operator-norm closed linear spaces and both contain A(E). The first is the source's I_{ {1} }.

Let K be any compact operator on E and take T in J_1. For TK, the Y-row factors as the sum through Y and W. In the first summand P_YT|_Y is approximable by definition, and in the second the W-row of K is approximable since W has AP. The W-row of TK is itself approximable since TK is compact. Hence TK is in A(E). For KT on either input Y or X_1, the two terms of its Y-row are the Y-row of K applied to the corresponding Y-row of T (approximable by definition at these inputs) and the Y←W block of K applied to the corresponding W-row of T (approximable by AP). Therefore KT belongs to J_1, proving two-sided ideality. In particular (J_1/A(E))^2=0.

For T in J_2, the C-row of TK is approximable on all of E by the same factorisation through Y and W: P_CT|_Y is approximable, and the W-row of K is approximable. For KT use the decomposition C⊕V⊕W. At either input Y or X_1, the C→C term is approximable because the C-row of T on that input is approximable, the V→C term is approximable because P_CK|_V is compact and hence approximable by Theorem 2.2, and the W→C term is approximable because the W-row of T is approximable. Hence KT is in J_2 as well.

Neither J_1 nor J_2 is an ideal of L(E). Let M be the compact operator supported from X_2 to the first copy of U in C, with that block equal to T_0. It lies in both ideals because its relevant input restrictions vanish. Let B:E→E be the bounded copy identity from X_1 into X_2, zero on the complementary summands. The product MB fails both defining X_1 conditions, because projection onto the chosen U gives T_0. This is a literal common witness for right multiplication failure.

## Nonisomorphism

The embedded compact S supported on the V→V block belongs to J_2, and its square is nonapproximable on E because restriction and projection give the nonapproximable S^2 on V. Thus the quotient J_2/A(E) does not have zero multiplication.

For any nonzero T in either J_i, it has rank one if and only if the linear span of T J_i T is one-dimensional. For rank one all products lie in span(T), and a rank-one intermediate operator can make the product nonzero. For rank at least two, choose x with Tx≠0 and a bounded functional phi with phi T≠0. The rank-one intermediate operator x⊗phi is in J_i, and T(x⊗phi)T is nonzero rank one. If T J_i T were one-dimensional, this alone would not suffice, but one can take two choices x with independent Tx and keep the same phi, producing two linearly independent products. Thus every Banach algebra isomorphism between the J_i preserves the rank-one operators, their finite linear spans, and the closures of those spans. In particular it maps A(E) onto A(E) and induces an isomorphism of the quotient algebras. Their different product identities make this impossible. Equivalently, Chernoff's theorem used in the source's Example 3.6 gives this invariance of A(E).

## Prior scope and new use of a matched corner

The source Theorems 3.1 and 3.4 and the authors' earlier Proc. AMS 152 (2024), §2, give isomorphic families. Example 3.6 of the source distinguishes quotients by dimension for depth-three examples; the step from ideality inside I_{ {1} } to ideality in all of K(E) is not supplied there. The JFA paper's original compact subideal families (Example 4.5 and Remark 4.8 in v1) give J_1 and the common nonambient-column test. Its §2 type/cotype construction uses the compact cross-block equality, but does not combine this with a nonapproximable map from a repeated AP summand or with the intrinsic square-zero test for two nonambient subideals. The new return is leaving the V-row free in J_2 while controlling the sole dangerous compact V→C product and retaining the nonapproximate copy between X_2 and X_1. The general existential answer and its refined witness are counted once.

Bounded 2026-12-01 prior check: exact current v1 §3, prior JFA and Proc. AMS texts, authors and institutional publication channels, arXiv and journal alternatives, catalogue Q4687, GitHub code/commit/issues/PR and repository by primary arXiv ID/title and nonisomorphic compact subideal aliases. No full same-contract solution was located. V4 lane 04 bilingual call 12:58:14.632–12:58:16.644 UTC returned generation 4989 through the documented primary fallback (MACHINE2_SYNCHRONIZING); no V4 evidence was used.
