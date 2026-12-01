# A bounded dense simplex has quasi-relative interior but no face relative interior

[Research question card](../../../problems/open-systems/a-bounded-dense-simplex-has-quasi-relative-interior-but-no-face-relative-interior-65cc41c4-0fe.md)

## Original problem

Let X be any real topological vector space and C any nonempty convex subset of X, with all closures taken in X. For x in C, set cone(C-x) = {t(c-x): t >= 0, c in C} and define qri C = {x in C: the closure of cone(C-x) is a linear subspace of X}. Let F_min(x,C) be the intersection of all faces of C containing x, where a face is a convex subset F of C such that y,z in C and (1-t)y+tz in F for some t in (0,1) imply y,z in F. Define fri C = {x in C: C is contained in the closure of F_min(x,C)}. Every nonempty convex subset of a separable Banach space is known to have nonempty fri C. Does qri C != empty imply fri C != empty for every such X and C; that is, must there exist x in C whose minimal face has closure containing C whenever qri C is nonempty?

[Section 3.2, Nonemptiness of the face relative interior; Conjecture 3.7](https://arxiv.org/abs/2309.06699v2)

## Result

Díaz Millán–Roshchina's unrestricted conjecture is false even for a bounded convex subset of the separable real Hilbert space $\ell^2$, with its norm topology. In the example every point lies in the quasi-relative interior and no point lies in the face relative interior.

## Proof and verification

**Scope.** Díaz Millán–Roshchina's unrestricted conjecture is false even for a bounded convex subset of the separable real Hilbert space \(\ell^2\), with its norm topology. In the example every point lies in the quasi-relative interior and no point lies in the face relative interior.

## Exact question

[Díaz Millán and Roshchina, arXiv:2309.06699v2, Conjecture 3.7](https://arxiv.org/html/2309.06699v2#S3.SS2) allow any convex \(C\) in a topological vector space. Their \(\operatorname{qri}C\) consists of the \(x\in C\) for which the closure of \(\operatorname{cone}(C-x)\) is linear. Their \(\operatorname{fri}C\) consists of the \(x\in C\) for which \(C\subseteq\overline{F_{\min}(x,C)}\), where the face convention is the algebraic segment convention. Use the finite convex hull as in the original paper.

## A bounded Hilbert-space example

Put \(X=\ell^2(\mathbb N;\mathbb R)\) and \(U=\{x:\|x\|_2<1\}\). Let \(q_1,q_2,\ldots\) list the rational finitely supported points of \(U\), each infinitely often. At stage \(n\) choose a fresh coordinate \(k_n\) outside the finite union of the supports of \(q_n,v_1,\dots,v_{n-1}\). Set
$$
\delta_n=\min\left\{2^{-n},\,\tfrac12(1-\|q_n\|_2)\right\},
\qquad
v_n=q_n+\delta_n e_{k_n},
\qquad
C=\operatorname{conv}\{0,v_1,v_2,\ldots\}.
$$
Every \(v_n\) belongs to \(U\). The strict new coordinate makes every finite initial list of the \(v_n\)'s linearly independent. Since \(\delta_n\to0\), the repeated enumeration makes the \(v_n\)'s dense in \(U\). Thus \(C\subset U\) and \(\overline C=\overline U\).

Fix \(x\in C\) and \(w\in X\). For small \(s>0\), \(x+sw\in U\). Take a sequence \(y_\ell\in C\) tending to \(x+sw\). Then \((y_\ell-x)/s\in\operatorname{cone}(C-x)\) tends to \(w\). Consequently \(\overline{\operatorname{cone}(C-x)}=X\) for every \(x\in C\), and \(\operatorname{qri}C=C\).

By linear independence, each \(x\in C\) has unique barycentric coordinates on \(\{0,v_1,v_2,\ldots\}\), including the coordinate at zero determined by the sum-to-one condition. They are nonnegative and finitely supported. If \(I(x)\) is the finite set of vertices with positive coordinate at \(x\), the convex hull of \(I(x)\) is a face: convexly averaging any positive coordinate outside \(I(x)\) keeps that coordinate positive. Any face containing \(x\) must contain every vertex in \(I(x)\) by the defining segment property, so \(F_{\min}(x,C)=\operatorname{conv}I(x)\). This finite simplex is compact, hence norm closed, and misses every vertex outside \(I(x)\). This proves \(\operatorname{fri} C=\varnothing\).

## The separable-Banach corollary in the preprint

The same example also contradicts the unqualified separable-Banach assertion in Corollary 3.6 of v2. The proof invokes Proposition 3.2(vi), which treats completeness of the ambient space as sufficient for CS-closedness of any convex subset. The displayed claim fails under the paper's own convergent-series definition. For example, the very same paper's Example 3.1 exhibits a norm-convergent convex series of elements of the finite convex hull of \(0,e_1,e_2/2,\ldots\) whose limit has infinitely many nonzero coordinates and hence lies outside that hull.

The present \(C\) likewise fails CS-closedness explicitly. Choose \(a_1=1\) and \(a_{n+1}=a_n\min\{1/4,\delta_n/8\}\), and normalize \(\lambda_n=a_n/\sum_j a_j\). The convex series \(\sum_n\lambda_n v_n\) converges absolutely in \(X\). In coordinate \(k_n\), all earlier terms vanish and the \(n\)th term before normalization is \(a_n\delta_n\). The magnitude of the total later terms there is at most \(4a_{n+1}/3\le a_n\delta_n/6\). The sum therefore has infinitely many nonzero coordinates, whereas each member of \(C\) has finite coordinate support.

With CS-closedness retained the separable-Banach conclusion does hold, as in the source's Theorem 3.5. To see the needed step directly, choose a dense sequence \(z_n\) in a nonempty CS-closed convex set and positive weights proportional to \(2^{-n}/(1+\|z_n\|)\). The barycenter and each barycenter with one term deleted converge absolutely and belong to the set by CS-closedness. The full barycenter lies in a segment from each \(z_n\) to its corresponding deleted-term barycenter, so its minimal face contains the whole dense sequence. The closure of that face contains the set.

The counterexample binds to the open arXiv v2 wording. The [SIAM published record](https://doi.org/10.1137/23M1602814) identifies the article but the public abstract does not display its theorem text. [Fremlin–Talagrand's cited paper](https://doi.org/10.1112/S0025579300009578) is linked for the historical terminology. The counterexample and diagnosis of the invalid ambient-completeness step follow directly from the v2 definitions, independently of access to that older full text. Searches of the author page and exact paper/conjecture identifiers on 2026-12-01 found no earlier same-conjecture dense-simplex counterexample or correction.
