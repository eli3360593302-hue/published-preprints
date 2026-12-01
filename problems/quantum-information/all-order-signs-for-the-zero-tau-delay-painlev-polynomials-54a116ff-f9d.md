# All-order signs for the zero-$\tau$ delay Painlevé polynomials

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/all-order-signs-for-the-zero-tau-delay-painlev-polynomials-54a116ff-f9d.md)

**Independently checked answer**

## Original problem

Let T act on polynomials by (Tg)(z)=g(z+1). Define polynomials Phi_n(z) recursively by Phi_0(z)=0 and, for each n>=1, by (T+1)Phi_n=Psi_n, with Psi_1'(z)=2 and Psi_n'(z)=(T-1)sum_{i=1}^{n-1} Phi_i(z)Phi_{n-i}(z) for n>=2, and with the integration constants Psi_n(0)=0 for all n>=1. Prove or disprove that, for every integer k>=0, Phi_{2k+1}(0) is nonzero and Phi_{2k+1}(0)Phi_{2k+3}(0)<0.

Exact recursion as stated (unique polynomial solutions since T+1 is invertible on polynomials).

[Section 4.2, Polynomials Φ_n(z) with all τ_i=0](https://arxiv.org/abs/2401.08343v2)

## Result

With every $\tau_n=0$ and $\Phi_0=0$, $(-1)^{k+1}\Phi_{2k+1}(0)>0$ for every $k\ge0$. This is the absolute sign starting at $\Phi_1(0)=-1/2$, and proves the strict alternating products in the original conjecture. The proof gives a coefficientwise sign statement in $z(1-z)$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
