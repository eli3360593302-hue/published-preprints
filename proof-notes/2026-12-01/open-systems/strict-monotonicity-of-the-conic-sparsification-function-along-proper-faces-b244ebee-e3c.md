# Strict monotonicity of the conic sparsification function along proper faces

[Research question card](../../../problems/open-systems/strict-monotonicity-of-the-conic-sparsification-function-along-proper-faces-b244ebee-e3c.md)

## Original problem

Let K be any closed convex cone, and let F be any face of K. For each closed convex cone C and each \epsilon\in(0,1), define \sparse_C(\epsilon) as the infimum, over all non-increasing upper-semicontinuous functions \alpha:(0,1)\to\mathbb R such that for every finite family x_1,\ldots,x_m\in C with \sum_{i=1}^m x_i=e\in\operatorname{relint}(C), there are S\subseteq\{1,\ldots,m\} with |S|\leq\alpha(\epsilon) and positive scalars \lambda_i (i\in S) satisfying (1-\epsilon)e\preceq_C\sum_{i\in S}\lambda_i x_i\preceq_C(1+\epsilon)e, where x\preceq_C y means y-x\in C. It is known that \sparse_F(\epsilon)\leq\sparse_K(\epsilon) for all \epsilon\in(0,1) if F is projectionally exposed (there is an idempotent linear map \pi:\operatorname{span}(K)\to\operatorname{span}(K) with \pi(K)=F) or amenable (there is \kappa>0 such that d(x,F)\leq\kappa d(x,K) for every x\in\operatorname{span}(F)). Are either of these hypotheses necessary: does \sparse_F(\epsilon)\leq\sparse_K(\epsilon) hold for every face F of every closed convex cone K and every \epsilon\in(0,1), and can this inequality be strict for proper faces?

[Section 9](https://arxiv.org/abs/2512.21812)

## Result

James Saunderson, [arXiv:2512.21812v1](https://arxiv.org/html/2512.21812v1), §9 “Faces,” Question For every finite-dimensional closed convex cone $K$, every nonempty proper face $F\subsetneq K$, and every $\epsilon\in(0,1)$, the answer is

$$
\textsc{sp}_{F}(\epsilon)+1\le \textsc{sp}_{K}(\epsilon).
$$

For $F=K$ there is equality. Neither projectional exposure nor amenability is required. The loss of one is sharp, for instance for a coordinate ray in the two-dimensional nonnegative orthant.

## Proof and verification

**Scope.** James Saunderson, [arXiv:2512.21812v1](https://arxiv.org/html/2512.21812v1), §9 “Faces,” The source question. For every finite-dimensional closed convex cone $K$, every nonempty proper face $F\subsetneq K$, and every $\epsilon\in(0,1)$, the answer is
\[
\textsc{sp}_{F}(\epsilon)+1\le \textsc{sp}_{K}(\epsilon).
\]
For $F=K$ there is equality. Neither projectional exposure nor amenability is required. The loss of one is sharp, for instance for a coordinate ray in the two-dimensional nonnegative orthant.

## 1. Force one selected summand to leave the face

First suppose $K$ is pointed, and work relative to $\operatorname{span}K$. Let $\alpha$ be **any** admissible sparsification function for $K$ in Definitions 1.2–1.3. Fix $\epsilon$ and a finite list $x_i\in F$ with $e=\sum_{i=1}^m x_i\in\operatorname{relint}F$. Fix $u\in\operatorname{relint}K$. For $\delta_j=1/j$ append the vector $\delta_j u$ to the same list; its sum $e_j=e+\delta_j u$ is in $\operatorname{relint}K$. There is a reweighted sum $y_j$ of the augmented list with at most $\alpha(\epsilon)$ terms such that
\[
y_j-(1-\epsilon)e_j\in K,\qquad (1+\epsilon)e_j-y_j\in K.
\]
Because $1-\epsilon>0$ and addition of any element of $K$ preserves its relative interior, $y_j$ is interior to $K$ relative to its span. It cannot be a sum of original vectors all in the proper face. Consequently **every** such selection uses the appended index. Exactly this index disappears in the limit.

As the list has finite size, there is an infinite subsequence with one fixed support $S\cup\{m+1\}$. Its canonical generators for all $j$ are the fixed vectors $\{x_i:i\in S\}\cup\{u\}$; a positive rescaling of the last vector does not change their generated cone. This finitely generated cone is closed. The $y_j$ are bounded: otherwise divide an unbounded subsequence by $\|y_j\|$ and take a unit limit $v$. The relations $y_j\in K$ and $(1+\epsilon)e_j-y_j\in K$ force $v,-v\in K$, contradicting pointedness. Pass to a convergent subsequence. Its limit $y$ is in the generated cone, and both inequalities pass to the limit at the exact same $\epsilon$ by closedness of $K$.

Now $y\in K$ and $(1+\epsilon)e-y\in K$ with sum $(1+\epsilon)e\in F$, so by the defining face property both are in $F$. In a nonnegative representation $y=\sum_{i\in S}\lambda_i x_i+\beta u$, the face property implies $\beta u\in F$ and hence $\beta=0$ since $u\notin F$. Drop all zero coefficients. Likewise, $y-(1-\epsilon)e\in K$ belongs to $\operatorname{span}F$, and thus to $F$. For completeness $K\cap\operatorname{span}F=F$: if $z$ is in that intersection, a small displacement $f-\eta z$ of a relative interior point $f\in F$ remains in $F$, and the decomposition $f=(f-\eta z)+\eta z$ forces $z\in F$. This also gives closedness of $F$.

The resulting sum is a legal $\epsilon$-sparsifier for the original list with at most $|S|\le\alpha(\epsilon)-1$ terms. Holding for every list and every $\epsilon$, the function $\alpha-1$ is a sparsification function for $F$, with the monotonicity and upper semicontinuity required by the original Definition 1.2 inherited from $\alpha$. Taking the pointwise infimum over all $\alpha$ avoids presuming its attainment and proves the strict bound.

## 2. Lineality and sharpness

In the general case let $L=K\cap(-K)$. Every nonempty face contains $L$: it contains $0$, and $0=v+(-v)$ for every $v\in L$. Both $K$ and $F$ split as $L$ plus their intersections with $L^\perp$ by subtracting the $L$ component, which remains available in either cone. Thus $F\cap L^\perp$ is a proper face of $K\cap L^\perp$. Cone orders and relative-interior membership reduce exactly to the $L^\perp$ factors. Projecting a list there and lifting its same weights proves preservation of sparsification functions; the other direction uses lists lying entirely in $L^\perp$. This also reuses the original Lemma 3.4 and covers the zero-dimensional projected face with the empty sum.

For $K=\mathbb R_+^2$ and a coordinate ray $F$, each ray list with interior sum has an exact one-term representation. The two coordinate vectors in $K$ sum to an interior vector with each coordinate nonzero. Every $\epsilon<1$ retains both coordinates in the lower order bound, so no one-term solution suffices. Conic Carathéodory, or the two-dimensional positive-cone elimination, gives at most two. Hence $\textsc{sp}_F=1$ and $\textsc{sp}_K=2$ for the entire interval.

## 3. Source and search

[Original §3.2](https://arxiv.org/html/2512.21812#S3.SS2) Lemmas 3.6 and 3.8 treat projectionally exposed and amenable faces. [Original §9](https://arxiv.org/html/2512.21812#S9) explicitly asks about monotonicity or strict monotonicity in general. Its Lemma 3.4 is the exact lineality reduction; Lemma 3.2 treats intersections meeting the ambient relative interior, whereas a proper face misses it. Focused searches by ePrint/title, the author and subsequent face-monotonicity terms, including GitHub/Lean, found the same original work and the cited amenability literature but no prior direct same-scope strict bound. The proof here instead forces and then removes an extra term at fixed tolerance, using only the face axiom and finite-dimensional compactness.
