# Adjoint Leibniz cohomology of the two-dimensional nilpotent algebra

[Read the full proof](../../proof-notes/2026-12-01/open-systems/adjoint-leibniz-cohomology-of-the-two-dimensional-nilpotent-algebra-5b2ee81b-468.md)

**Independently checked answer**

## Original problem

Let F be a field, and let N=F e⊕F f be the two-dimensional left Leibniz algebra whose only nonzero product on the basis {e,f} is ff=e. Regard N as its adjoint Leibniz bimodule N_ad, with left and right actions x·m=xm and m·x=mx. For every n≥0, let HL^n(N,N_ad) be the cohomology of the left-Leibniz cochain complex C^n=Hom_F(N^{⊗ n},N), with coboundary d^n given by (d^n q)(x_1,...,x_{n+1})=Σ_{j=1}^n(-1)^{j+1}x_j·q(x_1,...,hat{x_j},...,x_{n+1})+(-1)^{n+1}q(x_1,...,x_n)·x_{n+1}+Σ_{1≤i<j≤n+1}(-1)^i q(x_1,...,hat{x_i},...,x_{j-1},x_i x_j,x_{j+1},...,x_{n+1}), where HL^n=ker(d^n)/im(d^{n-1}) and d^{-1}=0. Given that direct computation yields dim_F HL^n(N,N_ad)=1 for n=0,1,2, is dim_F HL^n(N,N_ad)=1 for every n≥0?

[Section 4](https://arxiv.org/abs/2304.03116)

## Result

Let $\phi_n$ be the scalar indicator of the length-$n$ alternating basis word starting with $f$ (for $n=0$ use the empty word). It is a cocycle. In evaluating its coboundary on an input word, fix the later $f$ to be replaced with $e$. After deletion of an earlier $f$, its preceding prefix must be an alternating word starting and ending with $f$, because this replaced letter must occupy an even position. Inserting an $f$ into that alternating prefix always places it next to an $f$, and there is exactly one resulting adjacent $ff$ pair. Deleting either member gives the same required word and the opposite sign, so all such terms cancel. Moreover $\phi_n(z_n)=1$ by choosing the $fe$ summand from every $u$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
