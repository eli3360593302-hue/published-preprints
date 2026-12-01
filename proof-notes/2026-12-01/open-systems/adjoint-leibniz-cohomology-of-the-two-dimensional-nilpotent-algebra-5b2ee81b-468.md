# Adjoint Leibniz cohomology of the two-dimensional nilpotent algebra

[Research question card](../../../problems/open-systems/adjoint-leibniz-cohomology-of-the-two-dimensional-nilpotent-algebra-5b2ee81b-468.md)

## Original problem

Let F be a field, and let N=F e⊕F f be the two-dimensional left Leibniz algebra whose only nonzero product on the basis {e,f} is ff=e. Regard N as its adjoint Leibniz bimodule N_ad, with left and right actions x·m=xm and m·x=mx. For every n≥0, let HL^n(N,N_ad) be the cohomology of the left-Leibniz cochain complex C^n=Hom_F(N^{⊗ n},N), with coboundary d^n given by (d^n q)(x_1,...,x_{n+1})=Σ_{j=1}^n(-1)^{j+1}x_j·q(x_1,...,hat{x_j},...,x_{n+1})+(-1)^{n+1}q(x_1,...,x_n)·x_{n+1}+Σ_{1≤i<j≤n+1}(-1)^i q(x_1,...,hat{x_i},...,x_{j-1},x_i x_j,x_{j+1},...,x_{n+1}), where HL^n=ker(d^n)/im(d^{n-1}) and d^{-1}=0. Given that direct computation yields dim_F HL^n(N,N_ad)=1 for n=0,1,2, is dim_F HL^n(N,N_ad)=1 for every n≥0?

[Section 4](https://arxiv.org/abs/2304.03116)

## Result

Let $\phi_n$ be the scalar indicator of the length-$n$ alternating basis word starting with $f$ (for $n=0$ use the empty word). It is a cocycle. In evaluating its coboundary on an input word, fix the later $f$ to be replaced with $e$. After deletion of an earlier $f$, its preceding prefix must be an alternating word starting and ending with $f$, because this replaced letter must occupy an even position. Inserting an $f$ into that alternating prefix always places it next to an $f$, and there is exactly one resulting adjacent $ff$ pair. Deleting either member gives the same required word and the opposite sign, so all such terms cancel. Moreover $\phi_n(z_n)=1$ by choosing the $fe$ summand from every $u$.

## Proof and verification

Feldvoss–Wagemann, [arXiv:2304.03116, §4 Example C](https://arxiv.org/html/2304.03116#S4), [published DOI](https://doi.org/10.1016/j.indag.2023.09.002), Indag. Math. 35 (2024), 87–113, pp. 105–106. For every field \(\mathbb F\) and every \(n\ge0\),
\[
\dim_{\mathbb F}HL^n(N,N_{\rm ad})=1,\qquad N=\mathbb Fe\oplus\mathbb Ff,\quad ff=e,
\]
with all other basis products zero. Both the public preprint and journal-formatted text ask this precise assertion.

## Trivial coefficients with representatives

Write \(C_n=N^{\otimes n}\) for the trivial-coefficient chain complex dual to the source's §3 coboundary. A bracket term in a basis word removes an \(f\) at position \(i\) and replaces a subsequent \(f\) by \(e\), with sign \((-1)^i\) and indices starting at 1. Put \(i_f(w)=\sum_{j:w_j=f}(-1)^{j-1}(w\setminus w_j)\), and let \(D\) sum the single replacements \(f\mapsto e\) with no deletion. For words \(x,y\) and \(|x|=p\), the bracket positions give
\[
\partial(xy)=(\partial x)y+(-1)^p x\partial y-i_f(x)D(y).
\]
Also \(i_f(xy)=i_f(x)y+(-1)^p x i_f(y)\). For \(u=fe+ef\) we have \(\partial u=i_f(u)=0\), so \(z_{2m}=u^m\) and \(z_{2m+1}=u^mf\) are cycles, and
\(i_f(z_{2m})=0,\ i_f(z_{2m+1})=z_{2m}\).

Let \(\phi_n\) be the scalar indicator of the length-\(n\) alternating basis word starting with \(f\) (for \(n=0\) use the empty word). It is a cocycle. In evaluating its coboundary on an input word, fix the later \(f\) to be replaced with \(e\). After deletion of an earlier \(f\), its preceding prefix must be an alternating word starting and ending with \(f\), because this replaced letter must occupy an even position. Inserting an \(f\) into that alternating prefix always places it next to an \(f\), and there is exactly one resulting adjacent \(ff\) pair. Deleting either member gives the same required word and the opposite sign, so all such terms cancel. Moreover \(\phi_n(z_n)=1\) by choosing the \(fe\) summand from every \(u\).

For completeness, these cycles span homology over every field. Positive-length chains ending in \(e\) form a subcomplex, identified degreewise with \(C_{n-1}\) by deleting the last letter, since \(\partial(we)=(\partial w)e\). The quotient is similarly identified with chains ending in \(f\), using \(\partial(wf)=(\partial w)f-i_f(w)e\). A homological shift may change signs in the identifications, with no effect on the ensuing kernels and images. The connecting map is \(\pm i_f\), so
\[
\dim H_n(C)=\dim\operatorname{coker}\bigl(i_f:H_n(C)\to H_{n-1}(C)\bigr)
+\dim\ker\bigl(i_f:H_{n-1}(C)\to H_{n-2}(C)\bigr),\quad n\ge1.
\]
Here \(H_{-1}(C)=0\) and the positive-length complex has the same \(H_n\) as \(C\) for \(n\ge1\). Induct from the empty word in degree zero. For even \(n\), the second summand vanishes by the known odd-to-even map and the first is at most one. The pairing \(\phi_n(z_n)=1\) gives the lower bound. For odd \(n\), \(i_f[z_n]=[z_{n-1}]\) makes the first summand zero, and by induction the second is one. Thus the trivial-coefficient cohomology has basis \([\phi_n]\) in each degree, with internal input weight \(3m\) for \(n=2m\) and \(3m+1\) for \(n=2m+1\), where \(e\) has weight 2 and \(f\) weight 1. The trivial differential preserves this weight.

## Connecting homomorphisms for the adjoint bimodule

The adjoint bimodule sits in \(0\to\mathbb Fe\to N_{\rm ad}\to\mathbb F[f]\to0\), with both outer terms trivial. To obtain the connecting map \(\delta_n\), lift a scalar cocycle to \(f\)-valued cochains; only the left and right action terms of its coboundary remain, now \(e\)-valued. For a cycle in degree \(n+1\), its value is the evaluation of the scalar cocycle on the sum of signed deletions of earlier \(f\)'s, together with \((-1)^{n+1}\) times deletion of a terminal \(f\) when present. This increases the input weight by one. If \(n\) is odd, the target cohomology weight exceeds the source by two, so \(\delta_n=0\). If \(n=2m\), evaluate on \(z_{2m+1}=u^mf\). The earlier deletions give \(i_f(u^m)f=0\); the right action contributes \(-\phi_{2m}(u^m)=-1\). Hence \(\delta_{2m}\) is an isomorphism, even in characteristic two and for \(m=0\).

The long exact sequence gives \(\dim HL^n(N,N_{\rm ad})=\dim\operatorname{coker}(\delta_{n-1})+\dim\ker(\delta_n)=1\) in every positive degree. For \(n=0\) the injection of the left trivial summand spans the cohomology, since \(\delta_0\) is an isomorphism. The alternating vanishing and isomorphism of the connecting maps give the complete answer.

## Exact prior scope

The source attributes the dimension of the trivial-coefficient groups in all degrees to Gnedbaye's thesis (1995), §4.2 p. 22, and computes the adjoint groups only through degree two. The argument here supplies both the trivial representatives used in all characteristics and the adjoint connecting maps. The paper's §4.4 criterion about right-invariants gives nonvanishing when it applies and does not determine these dimensions. The all-field argument has no reliance on the calculation in the same paper for its different solvable Example D, except for reuse of the source differential and the use of a one-dimensional coefficient exact sequence. Exact topic, equivalent keywords, author, and public GitHub/Lean checks returned no same-range adjoint solution in the inspected results.
