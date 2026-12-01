# Full spatial integrability for the wide stable ridge network

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/full-spatial-integrability-for-the-wide-stable-ridge-network-97506a93-bef.md)

**Independently checked answer**

## Original problem

Let U be a bounded domain in R^d with C-infinity boundary (an open interval if d=1), let alpha be in (d/(d+lambda),2), and let phi:R->R satisfy |phi(x)-phi(y)|<=c_phi|x-y|^lambda for |x-y|<1 and |phi(x)-phi(y)|<=c'_phi|x-y|^beta for |x-y|>=1, for lambda in (0,1], beta in [0,1), and finite c_phi,c'_phi. For the alpha-stable finite-dimensional limit f^{infinity} of the shallow networks f^H(x)=H^{-1/alpha} sum_{i=1}^H v_i phi(u_i^T x+a_i)+b, whose weights and biases are independent symmetric alpha-stable variables, fix s in (0,lambda). Theorem 1.1 gives a version of f^{infinity} with sample functions in W^{s,p}(U)={f: ||f||_{L^p(U)}+(integral_{U x U}|f(x)-f(y)|^p/|x-y|^{sp+d} dx dy)^{1/p}<infinity} for every p in (d/(d+lambda),alpha) satisfying p>d/(d+s). What is the maximal range of p>d/(d+s) for which f^{infinity} has such a W^{s,p}(U)-valued version: is the restriction p<alpha necessary for a fixed s, or can it be extended beyond alpha (while, in general, not beyond the anticipated constraint ps<=alpha lambda)?

[Section 1.3, Remark 1.4(ii)](https://arxiv.org/abs/2407.03909)

## Result

Under every hypothesis of Theorem 1.1, one continuous version of the original shallow limit on the domain closure belongs almost surely to $C^\eta$ for every $0<\eta<\lambda$, hence to the original $W^{s,p}$ for every $0<s<\lambda$ and every finite $p>d/(d+s)$, without an upper restriction on $p$ or $ps$. The integral expression (3) holds even for $0<p\le d/(d+s)$ on those continuous functions. The width-$H$ laws also converge in $W^{s,p}$ throughout this range. In particular, $d=\alpha=\lambda=1$ gives locally Hölder-continuous Cauchy-network paths of every exponent less than 1. All integrability exponents here are spatial.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
