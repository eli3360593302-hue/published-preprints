# Chaotic smooth weighted composition operators are mixing

[Research question card](../../../problems/open-systems/chaotic-smooth-weighted-composition-operators-are-mixing-b0b749dd-c38.md)

## Original problem

For every open Ω⊂R^d with d≥2, is every chaotic weighted composition operator on C∞(Ω,K) also mixing?

Smooth weight and symbol over K=R or C, arbitrary open Ω (no connectedness or invertibility assumption), chaotic = hypercyclic with dense periodic points in the smooth topology; input is the original weighted class.

[Bès–Foster Mathematics 13 (2025), #2944 §5 Question 4, Theorems 1/3/4, arXiv:2507.16425v1 §5](https://www.mdpi.com/2227-7390/13/18/2944)

## Result

For every open $\Omega\subset\mathbb R^d$, $d\geq1$, and for real or complex scalars, a chaotic weighted composition operator $Tf=\omega(f\circ\varphi)$ on $C^\infty(\Omega,\mathbb K)$ is mixing. The original operator class allows all smooth symbols and weights, and the proof requires neither a surjective symbol nor a connected domain. The same argument gives the symbolic implication for continuous scalar-valued functions on locally compact, locally connected metrizable spaces.

## Proof and verification

**Scope.** For every open \(\Omega\subset\mathbb R^d\), \(d\geq1\), and for real or complex scalars, a chaotic weighted composition operator \(Tf=\omega(f\circ\varphi)\) on \(C^\infty(\Omega,\mathbb K)\) is mixing. The original operator class allows all smooth symbols and weights, and the proof requires neither a surjective symbol nor a connected domain. The same argument gives the symbolic implication for continuous scalar-valued functions on locally compact, locally connected metrizable spaces.

**Original question.** Bès and Foster, [*Supercyclic Weighted Composition Operators on the Space of Smooth Functions*, Mathematics 13 (2025), no. 18, 2944, §5 Question 4](https://www.mdpi.com/2227-7390/13/18/2944), ask whether chaotic implies mixing for their smooth weighted operators in dimensions \(d\geq2\). The answer is yes. Their Theorem 4 proves the reverse implication. Their Theorem 3 characterizes mixing through strong run-away of the symbol together with the nonvanishing weight and smooth embedding conditions.

## 1. Finite periodic coordinates remove the weight

Chaoticity gives hypercyclicity and density of periodic functions. Theorem 1 of Bès–Foster, quoting Przestacki, yields that \(\omega\) is nowhere zero, \(\varphi\) is injective and has nonsingular derivative, and \(\varphi\) is run-away. Thus each compact \(K\subset\Omega\) has an iterate disjoint from itself. The only remaining claim needed for mixing is strong run-away, meaning eventual disjointness for every such \(K\).

Suppose strong run-away fails. Compactness gives a sequence \(x_j\to x\), integers \(n_j\to\infty\) strictly increasing, and \(y_j=\varphi^{n_j}(x_j)\to y\), all with \(x,y\in\Omega\). Indeed, one compact set contains both endpoints of such pairs before taking subsequences.

Choose a closed Euclidean ball \(B\subset\Omega\) with \(y\) in its interior. Let \(f_0,f_1\) be periodic functions which uniformly approximate, respectively, the constant one and a smooth bump equal to one at \(y\) and zero on \(\partial B\). Using errors strictly less than \(1/8\) on \(B\) gives \(f_0\ne0\) there and

$$
\left|\frac{f_1(y)}{f_0(y)}\right|>\frac12,\qquad
\left|\frac{f_1}{f_0}\right|<\frac12\quad\text{on }\partial B.
\tag{1}
$$

Pick another periodic function \(h\) with \(h(x)\ne0\), with period \(p\geq1\). Let \(F:\Omega\to\mathbb K^{p+2}\) have entries \(f_0,f_1,h,Th,\ldots,T^{p-1}h\). Each entry is periodic. Further, for every \(r\geq0\) at least one of the last \(p\) entries of \(F(\varphi^r x)\) is nonzero. To see this, choose \(t\in\{0,\ldots,p-1\}\) with \(r+t\) divisible by \(p\). With the nonzero cocycle \(W_k(\zeta)=\prod_{i=0}^{k-1}\omega(\varphi^i\zeta)\), the equality \(T^{r+t}h(x)=h(x)\ne0\) implies \(h(\varphi^{r+t}x)\ne0\), and then

$$
(T^{t}h)(\varphi^r x)=W_t(\varphi^r x)\,h(\varphi^{r+t}x)\ne0 .
$$

Let \(\ell\) be a common period of all entries of \(F\). For every \(\zeta\in\Omega\) the weighted equations give

$$
F(\varphi^\ell\zeta)=W_\ell(\zeta)^{-1}F(\zeta).
\tag{2}
$$

Where \(F\ne0\), the projective coordinate \([F]\in\mathbb P(\mathbb K^{p+2})\) is continuous and invariant under \(\varphi^\ell\). In particular, define the open set

$$
H=\left\{\zeta:\ F(\zeta)\ne0,\ [F(\zeta)]\in \mathcal U\right\},\qquad
\mathcal U=\{[v]:v_0\ne0,\ |v_1/v_0|>1/2\}.
\tag{3}
$$

Then \(\varphi^\ell(H)\subset H\), \(y\in H\), and \(H\cap\partial B=\varnothing\). The component \(D\) of \(H\) containing \(y\) is contained in \(\operatorname{int}B\), since its connectedness and the excluded boundary prevent it meeting both \(\operatorname{int}B\) and \(\Omega\setminus B\).

## 2. Repeated passages trap an actual symbol orbit

Pass to a subsequence with \(n_j\equiv r\pmod\ell\) for one fixed \(0\leq r<\ell\). For sufficiently large \(j\), (2) and the fact that \(\varphi^{n_j}x_j\) is close to \(y\) give

$$
[F(\varphi^r x_j)]=[F(\varphi^{n_j}x_j)]\longrightarrow[F(y)].
$$

The common nonzero phase property above implies \(F(\varphi^r x)\ne0\). By continuity \([F(\varphi^r x)]=[F(y)]\), hence \(\varphi^r x\in H\). Choose an open connected ball \(A\) around \(x\) small enough that \(\varphi^r(A)\subset H\). It follows from (2) that \(\varphi^{n_j}(A)\subset H\). For all sufficiently large \(j\), this image contains \(y_j\), which belongs to \(D\) because a sufficiently small open ball about \(y\) is connected and contained in \(H\). The image \(\varphi^{n_j}(A)\) is connected, so it lies in the same component \(D\). In particular \(\varphi^{n_j}x\in D\).

Take two such indices \(j<k\) and write \(N=n_k-n_j\), a positive multiple of \(\ell\). The connected set \(\varphi^N(D)\) is contained in \(H\) by (2) and meets \(D\), because it sends \(\varphi^{n_j}x\) to \(\varphi^{n_k}x\). Hence \(\varphi^N(D)\subset D\). The forward orbit of \(\varphi^{n_j}x\) under \(\varphi^N\) stays in \(B\). Its full forward orbit under \(\varphi\) is contained in the compact set

$$
K'=\bigcup_{a=0}^{N-1}\varphi^a(B).
$$

For every \(m\geq1\), the initial orbit point belongs to \(K'\) and its \(m\)-th image belongs to \(K'\cap\varphi^m(K')\). This contradicts run-away. The symbol is therefore strongly run-away, and Bès–Foster Theorem 3 gives mixing.

## Source difference and reuse

Questions 1 and 4 of Bès–Foster have different premises. The run-away example in #2138 refutes the first question but its periodic functions are not dense. In the present proof, the same endpoint notion of a long compact return becomes an input to (2), and a fixed residue class forces a trapped orbit using the new dense-periodic-functions hypothesis. Both dimensions and both scalar fields use the same projective identity. Combining the result here with Theorem 4 also gives the chaos characterization asked in their Question 2, via Theorem 3. This is one equivalence.

The proof only needs compact-open approximation of the two test functions and the reference, and connected neighborhoods at \(x,y\), so it also applies on locally compact, locally connected metrizable spaces with continuous weights and symbols under the stated symbolic hypotheses. Javaheri [arXiv:2611.08320v1](https://arxiv.org/html/2611.08320v1#S6) treats unweighted continuous functions on a general locally compact metric space and proves the reverse direction under open injective symbols. The strong implication above uses local connectedness and does not address his separate removal-of-openness question for arbitrary spaces. Source checks also included Kalmes [arXiv:1712.06110](https://arxiv.org/abs/1712.06110), the Bès–Foster versions and associated searches for an exact higher-dimensional weighted converse or formalization. The closest sources located provide the criteria or the reverse implication used here, with the projective trapping argument supplying the forward step.
