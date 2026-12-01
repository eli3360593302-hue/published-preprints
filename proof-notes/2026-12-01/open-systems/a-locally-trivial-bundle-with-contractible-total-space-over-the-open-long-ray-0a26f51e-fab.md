# A locally trivial bundle with contractible total space over the open long ray

[Research question card](../../../problems/open-systems/a-locally-trivial-bundle-with-contractible-total-space-over-the-open-long-ray-0a26f51e-fab.md)

## Original problem

Let omega_1 be the first uncountable ordinal, let L_{>=0}=omega_1 x [0,1) with the lexicographic order topology, and let L_+=L_{>=0}\{<0,0>}. Does there exist a locally trivial fibre-bundle projection p:E -> L_+ (with arbitrary fibre) whose total space E is contractible, i.e. whose identity map is homotopic to a constant map?

[Section 4](https://arxiv.org/abs/2308.03459)

## Result

A locally trivial bundle with contractible total space over the open long ray.

Baillif, Problem 4.4, exactly the open long ray, arbitrary topological fiber and genuine local product homeomorphisms. The answer is yes. The example is Hausdorff and locally homeomorphic to a separable Banach space.

## Proof and verification

**Scope.** Baillif, Problem 4.4, exactly the open long ray, arbitrary topological fiber and genuine local product homeomorphisms. The answer is yes. The example is Hausdorff and locally homeomorphic to a separable Banach space.

## Original question and construction

[Baillif, arXiv:2308.03459, §4 Problem 4.4](https://arxiv.org/html/2308.03459#S4), and the [published version, p. 315](https://riunet.upv.es/server/api/core/bitstreams/ff457e2f-3b47-4a85-8165-da1fff1f9977/content#page=13), ask whether there is a genuinely locally trivial fiber bundle over the open long ray \(B=\mathbb L_+\) whose total space is contractible. The problem gives no finite-dimensional or compactness requirement on the fiber. The preceding theorem about the positive tangent bundle concerns a particular kind of fiber bundle.

Fix a point \(c\in B\). Let \(I=[0,1]\), \(E=\{\gamma\in C(I,B):\gamma(0)=c\}\) with the compact-open topology, and \(p(\gamma)=\gamma(1)\). Evaluation is continuous. The contraction is
\[
H(\gamma,s)(t)=\gamma((1-s)t).
\]
Its values are based paths; \(H(\gamma,0)=\gamma\), and \(H(\gamma,1)\) is the constant path at \(c\). It is continuous by the compact-open evaluation and exponential law for the locally compact Hausdorff source \(I\). The key remaining obligation is a homeomorphism over each base patch, not just homotopy lifting or a local section.

## A common fiber and actual local products

Let \(b_0\in B\) be any prescribed base point. There are \(l,r\in B\) with \(l<\min(c,b_0)\) and \(r>\max(c,b_0)\). The bounded interval \(J=[l,r]\) in the open long ray is order-isomorphic to a compact real interval: it is a complete densely ordered interval with endpoints, and the ordinal coordinate of \(r\) is countable, so rational real coordinates in its countably many copies of \([0,1)\) give a countable order-dense set. The standard order characterization of the real interval yields an increasing homeomorphism \(\theta:J\to[-1,1]\), which we may choose with \(\theta(c)=0\) by a change of coordinates on the real interval. Set \(U=(l,r)\), an open neighborhood of \(b_0\) in \(B\).

For \(-1<d<1\), define an increasing homeomorphism of \([-1,1]\) by
\[
h_d(z)=z+d(1-|z|).
\]
It fixes \(\pm1\) and sends 0 to \(d\). Its inverse is \((u-d)/(1+d)\) for \(u\le d\) and \((u-d)/(1-d)\) for \(u\ge d\). Both families vary jointly continuously in parameter and space. Let \(g_d:B\to B\) be \(\theta^{-1}h_d\theta\) on \(J\) and the identity outside its interior. The forward and inverse families are jointly continuous by pasting across the two closed sets \(J,B\setminus U\); their overlap consists of the fixed endpoints. In particular \(g_0\) is the identity and \(g_{\theta(b)}(c)=b\) for \(b\in U\).

Use the same fiber \(F=p^{-1}(c)\) over every patch. Define
\[
\begin{split}
\Phi_U:U\times F&\longrightarrow p^{-1}(U),\\
\Phi_U(b,\gamma)(t)&=g_{t\,\theta(b)}(\gamma(t)).
\end{split}
\]
At \(t=0\) the homeomorphism \(g_0\) preserves the required start \(c\); at \(t=1\) it carries the endpoint \(c\) to \(b\). In particular \(p\) is surjective, by applying this construction to the constant loop for a patch around each \(b_0\). For \(\eta\in p^{-1}(U)\), the inverse is
\[
\eta\longmapsto\bigl(p(\eta),\ t\mapsto g_{t\,\theta(p(\eta))}^{-1}(\eta(t))\bigr).
\]
The path on the right starts and ends at \(c\). The two maps are inverse by pointwise cancellation. Their adjoints obtained by evaluating at \(t\) are jointly continuous because evaluation, \(\theta\), and both families \(g_d^{\pm1}\) are continuous. The compact-open exponential law therefore establishes continuity into the relevant path spaces, and restrictions to the subspaces \(E\) and \(F\) preserve it. Thus \(\Phi_U\) is a homeomorphism with \(p\Phi_U=\operatorname{pr}_U\), using exactly the original total and base spaces.

The construction also gives a local size statement. For any \(\gamma\in E\), its compact image is contained in some bounded open order interval \(V\) in \(B\). Indeed the final intervals towards the missing minimum do not trap a compact subset, and the increasing open initial intervals cover every compact subset with a finite subcover; equivalently any nonempty compact subset of a linearly ordered space has a minimum and maximum. The interval \(V\) is order-homeomorphic to \(\mathbb R\) by the same countable dense order argument. The compact-open neighborhood of paths staying in \(V\) is consequently homeomorphic to \(\{f\in C(I,\mathbb R):f(0)=0\}\) after centering a coordinate at \(c\). The compact-open topology there is the uniform topology. The space \(E\) is Hausdorff because \(B\) is, and each such neighborhood is a separable Banach-space chart. This additional statement uses no assertion about finite-dimensional total spaces.

## Source and method comparison

The ordinary [based path-space fibration](https://math.stanford.edu/~ralph/math215b/book.pdf#page=183) supplies contractibility and homotopy lifting. The local product obligation in Baillif additionally needs an inverse that preserves the endpoint parameter; concatenation of paths alone gives no such inverse. Here the time-dependent order homeomorphism pays that obligation. Warner's [different long-ray bundle example](https://math.washington.edu/~warner/TTHT_Warner.pdf#page=179) shows why general local triviality and homotopy lifting must be distinguished in this nonparacompact base. The 2025 published Problem 4.4 still states the question. Searches by author, exact phrase and numbering, long-ray path-space evaluation, topological local triviality, and GitHub/Lean surfaced the original and standard path-fibration references, without an earlier result identified at this exact nonmetrizable bundle scope. No global priority assertion follows.
