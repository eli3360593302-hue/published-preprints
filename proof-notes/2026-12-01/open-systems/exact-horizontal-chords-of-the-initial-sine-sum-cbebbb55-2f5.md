# Exact horizontal chords of the initial sine sum

[Research question card](../../../problems/open-systems/exact-horizontal-chords-of-the-initial-sine-sum-cbebbb55-2f5.md)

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

## Proof and verification

Ion Ciudin and Eugen J. Ionascu, [arXiv:2601.14120v2, §4, Conjecture K](https://arxiv.org/html/2601.14120v2#S4), also stated in v1. For n≥1 and g_n(x)=∑_{r=1}^n sin(2πrx) on [0,1], the non-chord lengths in [0,1] are exactly
\[
 V_n=\bigcup_{k=1}^{n}\left(\frac{k}{n+1},\frac{k}{n}\right).
\]
Here length ℓ is a chord if there are x,y∈[0,1] with y−x=ℓ and g_n(x)=g_n(y). The paper's unrestricted complement adds (1,∞) automatically.

## Every chord has a separation constraint on the circle

Let N=2n+1. The difference-of-cosines identity for each summand telescopes to
\[
 2\sin u\, g_n(u/\pi)=\cos u-\cos(Nu), \qquad 0<u<\pi.
\]
Fix a real height h. Write
\[
 I_h=\{0<u<\pi:\ |\cos u-2h\sin u|\le 1\},\qquad
 \psi_h(u)=\arccos(\cos u-2h\sin u),\ u\in I_h.
\]
This is an interval because membership is exactly −tan(u/2)≤2h≤cot(u/2). When h>0 it starts at 0 (excluded) and when h<0 it ends at π (excluded). For h=0, ψ_h(u)=u. At interior points of I_h where h≠0 its derivative is
\[
 \psi'_h(u)=\frac{\sin u+2h\cos u}{\sqrt{1-(\cos u-2h\sin u)^2}}.
\]
The numerator squared exceeds the denominator squared by 4h². The sign of the numerator is positive, since it is continuous and nonzero on the interior of I_h and is positive near 0 for h>0 and near π for h<0. Thus ψ_h(v)−ψ_h(u)≥v−u for u≤v in I_h, including by continuity at endpoints where arccos reaches 0 or π.

For an interior chord take u=πx, v=πy and h=g_n(x)=g_n(y). The telescoping identity gives Nu≡±ψ_h(u) and Nv≡±ψ_h(v) modulo 2π. For 0≤A≤B≤π, the distance of ±B∓A to 2πℤ, for either choice of the two signs, is at least B−A: in the difference case it is B−A, and in the sum case min(A+B,2π−A−B)≥B−A. Therefore every interior chord must satisfy
\[
 \operatorname{dist}(N\pi\ell,2\pi\mathbb Z)
 \ \ge\ \psi_h(v)-\psi_h(u)\ \ge\ \pi\ell.
\]
For 0<ℓ<1 the strict reverse of this condition is equivalent to nℓ<k<(n+1)ℓ for some integer k, hence exactly ℓ∈V_n. Thus no interior chord has a length in V_n.

A chord with x=0 or y=1 requires g_n(ℓ)=0 because g_n(1−ℓ)=−g_n(ℓ). On (0,1),
\[
 g_n(\ell)=\frac{\sin(n\pi\ell)\sin((n+1)\pi\ell)}{\sin(\pi\ell)}.
\]
Its zeros occur exactly at the endpoints of the intervals in V_n, other than the length 0 (which is already a chord); none are in V_n. This also excludes endpoint-realized chords in V_n.

## All remaining lengths occur

The boundary lengths 0, 1 and the interior zeros just described are chords based at 0. Every other length in [0,1]\V_n has 1−ℓ∈V_n: the intervals between successive boundary lengths, besides the intervals in V_n, are ((k−1)/n,k/(n+1)) for 1≤k≤n, and these are precisely the reflections of V_n.

For completeness, any continuous f:[0,1]→ℝ with f(0)=f(1) has a chord at at least one of a and 1−a, for 0<a<1. Extend f periodically. If neither length is a chord, the continuous functions f(x+a)−f(x) on [0,1−a] and f(x+1−a)−f(x) on [0,a] have strict constant signs. Their signs are opposite by evaluating the first at 0 and the second at a. For x>1−a the increment of the periodic extension under a equals −[f((x+a−1)+(1−a))−f(x+a−1)], with the same strict sign as on [0,1−a]. The integral of the periodic increment over [0,1] is zero by translation, a contradiction. Applying this to g_n and the proved absence of the reflected lengths gives every remaining chord.

## Source and priority

The v1/v2 formulation calls for V_n, with the complement on the domain of feasible lengths; the trivial tail (1,∞) follows if the ambient complement is used. The substantially rewritten v3 retains the conull Hopf sets U_n(1) and the classical additive-complement theorem but removes the explicit sine-sum realization question. It does not give the realization by g_n or the equal-level phase bound proved here. Searches of exact title, author, the withdrawn wording, trigonometric chord literature and code/Lean found no same-scope answer on this pass. This is a resolution of the publicly stated v1/v2 problem.
