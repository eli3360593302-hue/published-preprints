# Infinite summation obstructs a one-arrow extension of contramodules

[Research question card](../../../problems/open-systems/infinite-summation-obstructs-a-one-arrow-extension-of-contramodules-10e97be9-4ba.md)

## Original problem

Let k be a field and E a small k-linear category with no zero objects. Write x ⪯ y when there is a finite chain of nonzero morphisms from x to y, and x ≺ y when x ⪯ y but y ⪯̸ x. Assume every Hom_E(x,y) is finite-dimensional, every interval {z : x ⪯ z ⪯ y} is finite, and, for each y, there is a finite set X_y of objects x ≺ y such that every morphism z → y with z ≺ y is a finite sum of composites z → x → y with x ∈ X_y. Let C_E = ⊕_{x,y} Hom_E(x,y)^* be the coalgebra whose counit is dual to the identity morphisms and whose comultiplication is dual, componentwise, to composition. A left C_E-contramodule has an underlying left E-module (a covariant k-linear functor E → k-Vect), with its value at x given by the x-component of the contramodule’s canonical product decomposition. The underlying E-modules of locally finite contramodules, meaning those with finite-dimensional values at every x, are known to be closed under extensions. Does there exist such an E and a short exact sequence 0 → P' → P → P'' → 0 of left E-modules in which P' and P'' underlie left C_E-contramodules, but P does not underlie any left C_E-contramodule?

[Introduction](https://arxiv.org/abs/2307.13358)

## Result

On the other hand regard $g$ as the finite-support element of $\mathcal C_{\mathsf E}^*$ dual to $g^\vee$. Contraassociativity gives

$$
g\cdot\pi_{\mathfrak P}(\Phi)
  =\pi_{\mathfrak P}\bigl(c\mapsto
                     \sum_{(c)}g(c_{(1)})\Phi(c_{(2)})\bigr).
$$

This is the convention in which $f\in \mathsf E(z,v)$ acts covariantly from the $z$-component to the $v$-component; the first tensor factor in a nonzero contribution above would record the later arrow $g$. The map in parentheses is zero: its only proposed terms pair $g^\vee$ with $f_i^\vee$, whose coefficient in the coproduct of any basis vector is zero exactly because $g f_i=0$. The result is zero, a contradiction. This proves the asserted failure of extension closedness.

## Proof and verification

Positselski, [arXiv:2307.13358 §6, after Corollary 6.4](https://arxiv.org/html/2307.13358#S6). The conjecture concerns the essential image in the category of all covariant \(\mathsf E\)-modules, still requiring the original lower strict local finiteness of \(\mathsf E\). Over every field \(k\) there is such a category and a short exact sequence of \(\mathsf E\)-modules with both end terms coming from contramodules and the middle term outside that image.

Let \(\mathsf E\) be the \(k\)-linear path category on vertices \(y,v_0,v_1,\ldots,x_0,x_1,\ldots\) and arrows
\[
 g:v_0\to y,\qquad a_i:v_{i+1}\to v_i,\qquad b_i:x_i\to v_i\quad(i\ge0),
\]
modulo the relations killing the unique path from \(x_i\) to \(y\), for every \(i\). There is at most one nonzero basis path for any ordered pair. The reachability relation is acyclic, and a fixed pair can bound only finitely many vertices, since the undirected graph is a tree with a unique finite path between the pair. A frontier for \(v_i\) consists of \(x_i,v_{i+1}\), a frontier for \(y\) is \(v_0\), and a frontier for \(x_i\) is empty. All nonzero nonidentity incoming paths factor through the indicated frontier, so the category is lower strictly locally finite. It has no zero objects.

Put \(B=\prod_{i\ge0}\mathsf E(x_i,-)\), the product of covariant representables, and let \(S_y\) be \(k\) at \(y\) and zero elsewhere. Each \(\mathsf E(x_i,-)\) has finite support and is finite dimensional at each object. It is contrafinite in the sense of [Theorem 4.2](https://arxiv.org/html/2307.13358#S4), because any vector source of a nonzero action is in the finite support. It comes from a left \(\mathcal C_{\mathsf E}\)-contramodule. The same applies to \(S_y\). Products of contramodules are taken on the products of vector spaces with coordinatewise contraactions, and \(\Theta_{\mathsf E}\) takes the product componentwise at each object. Thus \(B\) also comes from a contramodule. In coordinates \(B(v_i)=\prod_{j\ge i}k\), \(B(x_i)=k\), \(B(y)=0\), and \(a_i\) pads by a zero in coordinate \(i\).

Choose a linear functional \(\lambda:k^\mathbb N\to k\) that vanishes on \(k^{(\mathbb N)}\) and takes the all-ones vector to 1. The vector is nonzero in the quotient by direct sum, so one may extend its linear functional on the one-dimensional span to the quotient. Define \(P\) to agree with \(B\) away from \(y\), with \(P(y)=k\) and \(P(g)=\lambda\), leaving each \(a_i,b_i\) unchanged. This is a well-defined covariant functor on \(\mathsf E\): the path from \(x_i\) to \(v_0\) sends 1 to the \(i\)-th standard coordinate vector, which \(\lambda\) kills, enforcing every defining relation. It fits in a pointwise short exact sequence \(0\to S_y\to P\xrightarrow{q} B\to0\).

Suppose \(P\) underlies a contramodule \(\mathfrak P\). With the specified contramodule \(\mathfrak B\) on \(B\), the module projection \(q\) lifts to a contramodule morphism by source Theorem 3.7. Write \(f_i:x_i\to v_0\) for the nonzero basis path, \(f_i^\vee\) for its dual coalgebra basis element, and \(p_i\in\mathfrak P^{x_i}\) for the vector 1 embedded as that component. Define \(\Phi:\mathcal C_{\mathsf E}\to\mathfrak P\) by \(\Phi(f_i^\vee)=p_i\) and zero on the other basis elements. This is a legitimate map because the path-dual coalgebra is a direct sum. With \(\pi_{\mathfrak P}\) the contraaction, the \(v_0\)-component of \(q(\pi_{\mathfrak P}(\Phi))\) is all ones. Indeed in the \(j\)-th representable coordinate of \(\mathfrak B\) the input is supported solely on \(f_j^\vee\), so its contraaction is the ordinary \(f_j\)-action on \(1\), equal to 1 at \(v_0\). Since \(q\) is identity at \(v_0\), the \(y\)-component of \(g\cdot \pi_{\mathfrak P}(\Phi)\) is therefore 1.

On the other hand regard \(g\) as the finite-support element of \(\mathcal C_{\mathsf E}^*\) dual to \(g^\vee\). Contraassociativity gives
\[
 g\cdot\pi_{\mathfrak P}(\Phi)
  =\pi_{\mathfrak P}\bigl(c\mapsto
                     \sum_{(c)}g(c_{(1)})\Phi(c_{(2)})\bigr).
\]
This is the convention in which \(f\in \mathsf E(z,v)\) acts covariantly from the \(z\)-component to the \(v\)-component; the first tensor factor in a nonzero contribution above would record the later arrow \(g\). The map in parentheses is zero: its only proposed terms pair \(g^\vee\) with \(f_i^\vee\), whose coefficient in the coproduct of any basis vector is zero exactly because \(g f_i=0\). The result is zero, a contradiction. This proves the asserted failure of extension closedness.

**Coverage checked.** The closest conilpotent result, [Positselski arXiv:2301.09561 §8](https://arxiv.org/html/2301.09561#S8), treats the ambient module category of the dual of a conilpotent coalgebra. Its infinite-degree-\(2\) obstruction does not supply a lower strictly locally finite many-object counterexample; here the distinct relations come from infinitely many leaf objects and every individual Hom remains of dimension at most one. The source §7 chain example gives a module outside the essential image and does not realize it as an extension of two objects in the image. [The author's sequel on semialgebras](https://arxiv.org/abs/2310.05550), [author publications](https://users.math.cas.cz/~positselski/) and targeted preprint/GitHub/Lean searches did not yield this same scope counterexample.
