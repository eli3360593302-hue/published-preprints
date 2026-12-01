# Exact horizontal chords of the initial sine sum

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-horizontal-chords-of-the-initial-sine-sum-cbebbb55-2f5.md)

**Independently checked answer**

## Original problem

For every positive integer n, let g_n:[0,1] -> R be g_n(x)=sum_{r=1}^n sin(2πrx), and let H(g_n)={ell in [0,1] : there exists x in [ell,1] such that g_n(x-ell)=g_n(x)}. Write H(g_n)^*=[0,infinity)\H(g_n). Set J_n=(1/(n+1),1/n), and for k>=1 write kJ_n={a_1+...+a_k : a_1,...,a_k in J_n}; define V_n=union_{k=1}^n kJ_n. Prove that H(g_n)^*∩[0,1]=V_n; equivalently, prove H(g_n)^*=V_n union (1,infinity).

[Section 4](https://arxiv.org/abs/2601.14120)

## Result

For an interior chord take u=πx, v=πy and h=g_n(x)=g_n(y). The telescoping identity gives Nu≡±ψ_h(u) and Nv≡±ψ_h(v) modulo 2π. For 0≤A≤B≤π, the distance of ±B∓A to 2πℤ, for either choice of the two signs, is at least B−A: in the difference case it is B−A, and in the sum case min(A+B,2π−A−B)≥B−A. Therefore every interior chord must satisfy

$$
\operatorname{dist}(N\pi\ell,2\pi\mathbb Z)
 \ \ge\ \psi_h(v)-\psi_h(u)\ \ge\ \pi\ell.
$$

For 0<ℓ<1 the strict reverse of this condition is equivalent to nℓ<k<(n+1)ℓ for some integer k, hence exactly ℓ∈V_n. Thus no interior chord has a length in V_n.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
