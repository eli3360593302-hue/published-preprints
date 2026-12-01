# A smooth run-away diffeomorphism with returns at square times

[Research question card](../../../problems/open-systems/a-smooth-run-away-diffeomorphism-with-returns-at-square-times-d71a733a-fef.md)

## Original problem

In d≥2 and every open Ω⊂R^d, is every supercyclic weighted composition operator on C∞(Ω,K) mixing? The source also phrases this as run-away⇒strongly run-away for injective smooth symbols.

Preserve traceable statement and actual operator admissibility, including nonvanishing smooth weight and everywhere invertible Dψ for the equivalences used in Thm3. Run-away permits one escaping iterate per compact; strong requires all sufficiently late iterates.

[Bès–Foster Mathematics 13(18):2944 §5 Q1](https://www.mdpi.com/2227-7390/13/18/2944)

## Result

An unweighted composition operator on $C^\infty(\Omega,\mathbb K)$, for a connected open $\Omega\subset\mathbb R^3$ and $\mathbb K=\mathbb R$ or $\mathbb C$, is hypercyclic and supercyclic but fails to be mixing. Its inducing map is a $C^\infty$ diffeomorphism with unit Jacobian determinant. Products with the identity give the same conclusion in every dimension $d\geq3$.

## Proof and verification

**Scope.** An unweighted composition operator on \(C^\infty(\Omega,\mathbb K)\), for a connected open \(\Omega\subset\mathbb R^3\) and \(\mathbb K=\mathbb R\) or \(\mathbb C\), is hypercyclic and supercyclic but fails to be mixing. Its inducing map is a \(C^\infty\) diffeomorphism with unit Jacobian determinant. Products with the identity give the same conclusion in every dimension \(d\geq3\).

**Original question.** Bès and Foster, [*Supercyclic Weighted Composition Operators on the Space of Smooth Functions*, Mathematics 13 (2025), no. 18, 2944, §5 Question 1](https://www.mdpi.com/2227-7390/13/18/2944#sec5-mathematics-13-02944), ask whether supercyclicity implies mixing for their smooth operators on arbitrary Euclidean open sets in dimensions at least two. The answer is negative. Their Theorem 3 identifies the exact symbolic distinction as run-away versus strongly run-away when the weight never vanishes and the smooth symbol is injective and has everywhere nonsingular derivative.

## 1. A shear localized near the balance point

Use \(\Omega=(\mathbb R^2\setminus\{(0,0)\})\times\mathbb R\). Let \(\eta\) be a nonnegative \(C^\infty\) function supported in \((-2,2)\) and equal to one on \([-1,1]\). Let \(a\in C^\infty(\mathbb R)\) be nonnegative, identically zero for \(t\leq 1\), and given by

$$
a(t)=t^2\sin^2(\pi\sqrt t),\qquad t\geq 2.
$$

Such a function comes from multiplying the formula on \(t>1\) by a smooth cutoff from zero at \(1\) to one at \(2\), with the zero extension for \(t\leq1\).

For \(xy\ne0\) set

$$
g(x,y)=\eta\!\left(\log_2|x/y|\right)a\!\left(-\log_2|xy|\right).
\tag{1}
$$

Give \(g\) the value zero on the punctured coordinate axes. Each axis point has a neighborhood where the absolute logarithmic ratio is larger than two, so this extension is smooth there. The puncture permits the shear amplitude to grow near the origin. Define

$$
\varphi(x,y,z)=\bigl(2x,\ y/2,\ z+g(x,y)\bigr).
\tag{2}
$$

The inverse is \((X,Y,Z)\mapsto(X/2,2Y,Z-g(X/2,2Y))\), and the triangular derivative has determinant one. For \(xy\ne0\) the base dynamics preserve \(s=-\log_2|xy|\), while they advance \(r=\log_2|x/y|\) by \(2\) at each step. Consequently

$$
\varphi^n(x,y,z)=
\left(2^nx,2^{-n}y,\ z+a(s)\sum_{j=0}^{n-1}\eta(r+2j)\right).
\tag{3}
$$

## 2. One common sequence eventually displaces each compact set

Fix a nonempty compact \(K\subset\Omega\). Choose \(M,Z,\delta>0\) so that \(|x|,|y|\leq M\), \(|z|\leq Z\), and \(\max(|x|,|y|)\geq\delta\) on \(K\). Suppose both \((x,y,z)\) and \(\varphi^n(x,y,z)\) belong to \(K\). For \(M2^{-n}<\delta\) this implies

$$
\delta\leq|y|\leq M,\qquad
\delta\leq2^n|x|\leq M .
$$

In particular, \(xy\ne0\). With \(C_K\) depending only on \(M,\delta\) we then have

$$
\left|s-n\right|=\left|\log_2\!\left((2^n|x|)|y|\right)\right|\leq C_K,\qquad
r\leq -n+C_K,\qquad r+2n\geq n-C_K.
\tag{4}
$$

For all sufficiently large \(n\), the progression \(r,r+2,\ldots,r+2(n-1)\) contains a point of \([-1,1]\). For example, take its first term at least \(-1\). The final term is then already greater than \(1\), and the chosen term is less than \(1\) or is an endpoint. Hence the sum in (3) is at least one. Because the endpoint heights both have modulus at most \(Z\), (3) implies \(a(s)\leq2Z\).

Now put \(n_j=j^2+j\). On \([n_j-C_K,n_j+C_K]\), the difference between \(\sqrt t\) and \(j+\tfrac12\) tends to zero uniformly as \(j\to\infty\). This follows by rationalizing the difference, since \(|t-(j+\tfrac12)^2|\leq C_K+\tfrac14\). Thus \(\sin^2(\pi\sqrt t)\) tends uniformly to one there and \(\inf_{|t-n_j|\leq C_K}a(t)\to\infty\). For all sufficiently large \(j\) this contradicts \(a(s)\leq2Z\), proving \(\varphi^{n_j}(K)\cap K=\varnothing\). The map is run-away.

## 3. A fixed compact returns infinitely often

For \(k\geq2\) set \(N_k=k^2\) and

$$
p_k=(2^{-N_k},1,0),\qquad q_k=(1,2^{-N_k},0).
$$

The base invariant on \(p_k\)'s orbit is \(s=N_k\), where \(a(N_k)=0\). Thus \(\varphi^{N_k}p_k=q_k\) exactly. The compact set

$$
K_0=\{p_k,q_k:k\geq 2\}\ \cup\ \{p=(0,1,0),\ q=(1,0,0)\}
$$

lies in \(\Omega\), so its infinitely many returns disprove strong run-away. Applying Bès–Foster Theorem 3 with weight \(1\) gives a supercyclic, nonmixing operator, and their quoted Przestacki criterion (Theorem 1) also gives hypercyclicity. The projection of any compact in a product with extra Euclidean coordinates is compact, so taking an identity map on those coordinates preserves run-away and the witness \(K_0\) at any fixed extra coordinate.

The same witness additionally has a periodic-point obstruction. If \(C_\varphi^\ell f=f\), then on the subsequence with \(k\) divisible by \(\ell\), \(f(p_k)=f(q_k)\), since each \(k^2\) is divisible by \(\ell\). Taking limits gives \(f(p)=f(q)\). Hence every periodic function belongs to a single proper closed evaluation hyperplane, which also gives a negative instance of the adjacent supercyclic-versus-chaotic Question 3. The obstruction here uses periodicity and divisibility of the exhibited return times.

## Source and overlap

The published Bès–Foster Remark 5 supplies an irrational rotation which fails even run-away, while their one-dimensional Theorem 5 gives the positive implication there. The later [Javaheri, arXiv:2611.08320v1, Question 6.5](https://arxiv.org/html/2611.08320v1#S6) asks for natural manifold examples with this same run-away/strong-run-away distinction. Equations (1)–(4) answer that example request too and represent a single symbolic result. The published theorem about smooth functions, the 2026 preprint on continuous functions, the Bès–Foster author dissertation, and related searches for prior run-away yet non-strongly-run-away manifold diffeomorphisms and formalizations gave no same-scope prior construction. This is a record of the closest located work, with priority subject to further checking. The example is in dimension three and higher. The restricted question for dimension two remains open here.
