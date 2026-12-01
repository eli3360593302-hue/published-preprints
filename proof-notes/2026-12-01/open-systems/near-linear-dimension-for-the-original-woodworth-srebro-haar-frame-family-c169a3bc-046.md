# Near-linear dimension for the original Woodworth–Srebro Haar-frame family

[Research question card](../../../problems/open-systems/near-linear-dimension-for-the-original-woodworth-srebro-haar-frame-family-c169a3bc-046.md)

## Original problem

For every L,B > 0 and epsilon in (0,LB/2), consider minimizing an arbitrary convex function f on {x in R^d: ||x|| <= B} that is L-Lipschitz in the Euclidean norm, using a randomized first-order algorithm whose queries may leave the span of earlier oracle responses and whose oracle returns f(x) and an arbitrary subgradient in partial f(x). The paper's explicit construction proves that, when d >= (2L^8B^8/epsilon^8) log(L^4B^4/epsilon^4), some such f and a valid first-order oracle force expected Omega(L^2B^2/epsilon^2) oracle queries before an epsilon-suboptimal point is found; the corresponding deterministic lower bound needs only d = Theta(L^2B^2/epsilon^2). Can a more careful analysis of the randomized construction reduce this extra polynomial dimension requirement while preserving the same Omega(L^2B^2/epsilon^2) expected-query lower bound?

[Section 1, Introduction](https://arxiv.org/abs/1709.03594v2)

## Result

Normalize $L=B=1$ until the end. Fix a target $0<\alpha\le1/8$, set $k=\lfloor1/(4\alpha^2)\rfloor\ge16$ and $c=\alpha/k$, and draw $v=(v_1,\dots,v_k)$ as a uniform ordered orthonormal frame in $\mathbb R^d$. Set

$$
F_v(x)=\max_{j\le k}(\langle x,v_j\rangle-jc).
$$

It is a globally convex 1-Lipschitz function. At any query, return its exact value and $v_i$ with $i$ the least maximizing index, exactly the original oracle. This is a stateless valid subgradient selection for every $v$ and every query.

## Proof and verification

**Original problem.** Woodworth and Srebro, [Lower Bound for Randomized First Order Convex Optimization, §1 following Theorem 1 and §2 equation (2)](https://arxiv.org/pdf/1709.03594v2#page=2), asks whether a more careful analysis can reduce the dimension cost of the randomized first-order lower bound. Their explicit orthonormal-frame construction used \(d\) of order \((LB/\varepsilon)^8\log(LB/\varepsilon)\). The proof below uses the **same** Haar-orthonormal frame, affine offsets, and fixed smallest-index subgradient selection, and gives the unchanged \(\Omega((LB/\varepsilon)^2)\) query order in dimension
\[
d=O\big((LB/\varepsilon)^2\log(2LB/\varepsilon)\big).
\]
The argument allows arbitrary adaptive query locations, exact function values, and a final feasible output that need not have been queried. An unrelated hard family already establishes linear dimension for the broader minimax question; novelty here is improvement on the actual Haar construction with its original oracle.

## The exact family and good outputs

Normalize \(L=B=1\) until the end. Fix a target \(0<\alpha\le1/8\), set \(k=\lfloor1/(4\alpha^2)\rfloor\ge16\) and \(c=\alpha/k\), and draw \(v=(v_1,\dots,v_k)\) as a uniform ordered orthonormal frame in \(\mathbb R^d\). Set
\[
F_v(x)=\max_{j\le k}(\langle x,v_j\rangle-jc).
\]
It is a globally convex 1-Lipschitz function. At any query, return its exact value and \(v_i\) with \(i\) the least maximizing index, exactly the original oracle. This is a stateless valid subgradient selection for every \(v\) and every query.

The feasible point \(-\sum_{j\le k}v_j/\sqrt{k}\) gives \(F_v^*\le-1/\sqrt{k}-c\). If \(\|x\|\le1\) and \(F_v(x)\le F_v^*+\alpha\), then for each \(j\le \lfloor k/2\rfloor\),
\[
\langle x,v_j\rangle
\le -1/\sqrt{k}+\alpha+(j-1)c
\le -1/(4\sqrt{k}).
\tag{1}
\]
The last step uses \(\alpha\le1/(2\sqrt k)\). Consequently for any set \(J\) of at least \(k/4\) such indices, its normalized sum has \(\langle x,|J|^{-1/2}\sum_{j\in J}v_j\rangle\le-1/8\).

## Replay with a fixed sequence of returned indices

Fix the random seed of the algorithm. In a replay with an arbitrary fixed sequence \(i_1,\ldots,i_s\in\{1,\ldots,k\}\), run the deterministic algorithm, and reply at step \(r\) with \((\langle x_r,v_{i_r}\rangle-i_r c,v_{i_r})\). These queries and replies need not come from a consistent convex function. The only required property is that on the event in which the actual indices are the specified sequence, the replay agrees with the actual transcript up to that time, including the stopping decision and the output. Define default dummy behaviour if a replay encounters an unreachable input or a prior stop. The replay's output after that prefix and its next query are both functions only of the columns indexed in the prefix (and the fixed seed). Unlike conditioning on the event that this prefix is actual, conditioning only on those specified columns leaves the unobserved columns Haar in their orthogonal complement.

Let \(t=\lfloor k/8\rfloor\) and \(s\le t\). For a prescribed prefix let \(J=\{1,\ldots,\lfloor k/2\rfloor\}\setminus\{i_1,\ldots,i_s\}\). Then \(|J|\ge k/4\). Conditional on the indexed columns, the random vector \(w_J=|J|^{-1/2}\sum_{j\in J}v_j\) is a uniform unit vector in the orthogonal complement by rotational invariance and frame orthogonality. For each fixed feasible next query or output \(x\) of the replay, its conditional probability of being \(\alpha\)-optimal is therefore at most \(\exp(-(d-t-1)/128)\). Indeed (1) requires \(\langle x,w_J\rangle\le-1/8\), and the projection of \(x\) to the complement has norm at most one. The one-sided spherical cap inequality in dimension \(m\) is \(\Pr(U_1\le-a)\le(1-a^2)^{(m-1)/2}\le e^{-(m-1)a^2/2}\): express \(U\) as a normalized standard Gaussian, condition on the last \(m-1\) entries, and use the Chernoff bound for the first. An infeasible replay point cannot be a successful output or a feasible solution and contributes zero.

Each actual success within the query budget occurs as the success of one of these replays. We may bound the event by the union over all replay sequences without assuming the actual selected indices are independent of the missing directions. There are at most two candidates (next query and possible output) per prefix, and \(2\sum_{s=0}^t k^s\le4k^t\). Accordingly
\[
\mathbb P_{v,\operatorname{seed}}(\text{an }\alpha\text{-solution by }t\text{ queries})
\ \le\ 4 k^t\exp(-(d-t-1)/128).
\tag{2}
\]
We may include the next query for the prefix of length \(t\) in this upper bound even though that extra point is unnecessary to define success by time \(t\). The estimate was uniform in the seed, so averaging seeds is legitimate. For example \(d\ge t+1+128(t\log k+\log 16)\), with \(d\ge k\), makes (2) at most \(1/4\).

For any algorithm that guarantees an \(\alpha\)-solution eventually with probability at least \(2/3\) on every instance, let \(T\) be its stopping time. On the Haar/seed average, at least \(2/3-1/4\) of its probability has \(T>t\). Its worst-case expected number of queries is therefore at least \(5t/12\); for the first time the algorithm finds a feasible \(\alpha\)-solution with no prescribed stop, use \(\mathbb E T_{\rm hit}\ge 3t/4\) directly, allowing infinite hit time. For a fixed-budget expected error guarantee at level \(\varepsilon\), take \(\alpha=2\varepsilon\) for small \(\varepsilon\), so failure by (2) gives expected error at least \(3(2\varepsilon)/4>\varepsilon\) for some \(v\). The same truncation argument, using success at \(2\varepsilon\) at least \(1/2\) by Markov, gives a worst-case expected query lower bound for a variable-time expected error guarantee. In the remaining constant range of \(\varepsilon\in(0,1/2)\), the opposing linear objectives \(x\mapsto\pm x_1\) give disjoint feasible success regions, so a no-query guess succeeds on at most half the input-sign and seed probabilities. Since a zero-query random stopping decision is independent of the sign, bounded-error success at least \(2/3\) gives positive constant expected query cost; similarly the conditional mean zero-query error averaged over the signs is one, so guaranteeing expected error \(\varepsilon<1/2\) costs a positive constant in expectation.

For arbitrary \(L,B\), apply the proof to normalized accuracy \(\varepsilon/(LB)\) and scale the objective as \(f(x)=LB\,F_v(x/B)\). The subgradient scales by \(L\), the exact scalar value by \(LB\), and the deterministic smallest-index tie rule is unaltered. The construction works for every dimension at or above the displayed threshold.

## Nearest predecessors and precise difference

Garg, Kothari, Netrapalli and Sherif, [Near-optimal lower bounds for convex optimization for all orders of smoothness](https://papers.nips.cc/paper/2021/hash/fa6c94460e902005a0b660266190c8ba-Abstract.html) and Sherif's [thesis Theorem 6.1.3 and §6.3](https://suhailsherif.github.io/uploads/Suhail_Thesis.pdf#page=126), explicitly give \(\Omega((LB/\varepsilon)^2)\) classical randomized calls already in dimension \(O((LB/\varepsilon)^2)\) using varying signed coordinate maxima (a different family). This is stronger in dimension for the generic optimization class. Parallel work of [Bubeck–Jiang–Lee–Li–Sidford](https://arxiv.org/abs/1906.10655) obtains an approximately quadratic budget dimension for a modified construction with a radial barrier; [Diakonikolas–Guzmán, §1.2](https://jmlr.org/papers/volume21/19-771/19-771.pdf#page=5) gives context and broader local-oracle classes. Neither of those mechanisms is used to modify the original \(F_v\). Newer [exact zeroth-order work](https://arxiv.org/abs/2607.16558) uses max observations without subgradients, and [mismatched-geometry work](https://arxiv.org/html/2609.32910#A4.Thmproposition1) treats different geometric parameters and signed first-order instances. Searches for replay with fixed maximizing index sequences and a spherical cap at a successful output did not locate a same-Haar-family result at this dimension. The exact distinction is the logarithmic-over-linear sufficient dimension for the original family and oracle; the generic rate at improved dimension was already known.
