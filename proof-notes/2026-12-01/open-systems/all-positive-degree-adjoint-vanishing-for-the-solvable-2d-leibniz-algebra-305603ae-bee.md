# All-positive-degree adjoint vanishing for the solvable 2D Leibniz algebra

[Research question card](../../../problems/open-systems/all-positive-degree-adjoint-vanishing-for-the-solvable-2d-leibniz-algebra-305603ae-bee.md)

## Original problem

Is HL^n(A,A_ad) = 0 for every n>=1?

[Section 4](https://arxiv.org/abs/2304.03116)

## Result

Assign weight $k$ to the $h$ coefficient on a word with $k$ letters $e$, and weight $k-1$ to the $e$ coefficient on that word. This is an integer decomposition of the actual differential even in finite characteristic. The right action just calculated respects it. In weight $k\ge0$ the complex fits into

$$
0\longrightarrow C_e(k+1)\longrightarrow C^\bullet_{\mathrm{weight}\ k}(A,A_{\rm ad})
\longrightarrow C_h(k)\longrightarrow0.
$$

Both ends are acyclic if $k\ge1$. For $k=0$, $C_h(0)$ has one basis coefficient on $h^n$ in every degree $n\ge0$, with zero differential. The connecting map $H^n(C_h(0))\to H^{n+1}(C_e(1))$ sends this basis to $(-1)^{n+1}$ times the coefficient on $h^n e$, by the right action. This is an isomorphism in every degree, so weight zero has no cohomology. Weight $-1$ is $C_e(0)$, giving the claimed degree-zero class and nothing further. There are no other weights. This proves the original all-positive-degree assertion. Exact finite-rank spot checks of the defining differential in characteristics $2,3,5,101$ for degrees 1–8 agreed; the proof is the unit-gap and connecting-map calculation.

## Proof and verification

Feldvoss–Wagemann, *On the cohomology of solvable Leibniz algebras*, [arXiv:2304.03116, §4 Example D](https://arxiv.org/html/2304.03116#S4), [published DOI](https://doi.org/10.1016/j.indag.2023.09.002), Indag. Math. 35 (2024) 87–113, Example D on pp. 107–108.

Let \(A=\mathbb Fh\oplus\mathbb Fe\), \(he=e\) and all other basis products zero. Over every field, \(HL^0(A,A_{\rm ad})=\mathbb Fe\) and \(HL^n(A,A_{\rm ad})=0\) for all \(n>0\).

## Differential for a fixed output

In the left Leibniz coboundary of the source §3, use ordered basis words indexed starting at 1. For fixed output \(b=h\) or \(b=e\), let \(C_b(k)\) be the graded vector space of scalar coefficients for cochains evaluated on words with exactly \(k\) letters \(e\), output along \(b\). Temporarily keep only the differential components preserving \(b\). In a word of length \(n+1\), deleting an \(h\) at position \(i\) gives the signed coefficient
\[
(-1)^{i+1}\left(\mathbf 1_{\{b=e,\ i\le n\}}-\#\{j>i:x_j=e\}\right).
\]
The positive term is the left action on \(e\). Each later \(e\) gives the same reduced word via the bracket \(he=e\) with sign \((-1)^i\). There is no other term preserving the output. The right action sends \(h\)-valued cochains into \(e\)-valued cochains only, evaluated on words ending in \(e\). In degree \(n\) its coefficient is \((-1)^{n+1}\) times the \(h\)-coefficient on the prefix.

Every word with \(k\) letters \(e\) is uniquely \(h^{a_0} e h^{a_1}e\cdots e h^{a_k}\). For nonterminal gap \(j<k\), the displayed signs sum alternately across that gap. Thus the factor differential from \(a_j=m\) to \(m+1\) is multiplication by \((-1)^j(\mathbf 1_{b=e}-(k-j))\) for even \(m\), and zero for odd \(m\). The additional sign \((-1)^{a_0+\cdots+a_{j-1}}\) is the tensor-product Koszul sign. For the terminal gap the bracket count is zero, and the left action omits the very last position, so the factor differential is zero for \(h\) output and is multiplication by \((-1)^k\) for odd \(m\), zero for even \(m\), for \(e\) output. Hence the scalar coefficient complex is the tensor product of these gap factors shifted by the \(k\) copies of \(e\); this statement uses the explicitly displayed signs. There are finitely many tuples per degree.

For \(C_h(k)\) with \(k\ge1\), gap \(k-1\) pairs every even \(m\) with the next odd \(m+1\) by a unit. Thus \(C_h(k)\) is acyclic. For \(C_e(k)\) with \(k\ge2\), the same property holds in gap \(k-2\). This argument works in positive characteristic as well. The terminal gap of \(C_e(k)\) has cohomology supported only at \(a_k=0\), since every positive odd position is paired with the following even position. In particular \(C_e(0)\) has the single degree-zero class \(e\). For \(C_e(1)\) the only nonterminal gap has zero differential, and the cohomology has one basis class in each degree at least one, represented by the coefficient on \(h^{n}e\) in degree \(n+1\).

## Return from the coefficient complexes

Assign weight \(k\) to the \(h\) coefficient on a word with \(k\) letters \(e\), and weight \(k-1\) to the \(e\) coefficient on that word. This is an integer decomposition of the actual differential even in finite characteristic. The right action just calculated respects it. In weight \(k\ge0\) the complex fits into
\[
0\longrightarrow C_e(k+1)\longrightarrow C^\bullet_{\mathrm{weight}\ k}(A,A_{\rm ad})
\longrightarrow C_h(k)\longrightarrow0.
\]
Both ends are acyclic if \(k\ge1\). For \(k=0\), \(C_h(0)\) has one basis coefficient on \(h^n\) in every degree \(n\ge0\), with zero differential. The connecting map \(H^n(C_h(0))\to H^{n+1}(C_e(1))\) sends this basis to \((-1)^{n+1}\) times the coefficient on \(h^n e\), by the right action. This is an isomorphism in every degree, so weight zero has no cohomology. Weight \(-1\) is \(C_e(0)\), giving the claimed degree-zero class and nothing further. There are no other weights. This proves the original all-positive-degree assertion. Exact finite-rank spot checks of the defining differential in characteristics \(2,3,5,101\) for degrees 1–8 agreed; the proof is the unit-gap and connecting-map calculation.

## Source boundaries

Both the public preprint and the journal-formatted author copy reproduce the Example D question. The previous Feldvoss–Wagemann Example D in [*On Leibniz cohomology*](https://arxiv.org/abs/1902.06128) computes trivial coefficients, and its Proposition 2.11 concerns adjoint cohomology for a different, Lie algebra. The original low-degree calculations and rigidity statement do not yield all positive degrees. Exact and equivalent phrase, author, and GitHub/Lean-oriented searches did not expose a proof of this particular all-field adjoint assertion. The adjacent, more general speculative hemi-semidirect-product question is separate.
