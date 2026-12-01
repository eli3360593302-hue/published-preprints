# a strictly convex disk whose every orthogonal chord exceeds twice its diameter

[Research question card](../../../problems/graphs-and-geometry/a-strictly-convex-disk-whose-every-orthogonal-chord-exceeds-twice-its-diameter-a7a4eaf1-b39.md)

## Original problem

Does there exist a Riemannian 2-disk M with convex boundary, with diameter d, such that every orthogonal geodesic chord of M—namely, every geodesic segment contained in the interior of M except for its endpoints and meeting the boundary ∂M orthogonally at those endpoints—has length strictly greater than 2d?

Theorem 1 gives four alternatives; in cases (1),(2),(4) some simple index-zero chord has length <= 2d, but case (3) only gives chords of length <= 4d+P and <= 6d+2P (P = boundary ... [full: claude_qdl/session_mathph7/notes.md#arxiv:2507.07797#1]

[Section 1, Introduction, after Theorem 1 and Corollaries 1-2 ('We do not expect this to be possible in all cases ... It seems plausible that a similar example would hold for a shortest orthogonal geodesic chord on a 2-disk')](https://arxiv.org/abs/2507.07797v1)

## Result

Choose $0<\eta<\min(\operatorname{inj}_g(p),T/4)$. For a unit vector $v\in T_pS^2$, let $\gamma_v(t)=\exp_p(tv)$. For $t\in[0,\eta]$, $d_g(p,\gamma_v(t))=t$. For $t\in[T-\eta,T]$, this distance is $T-t$, since $\gamma_v(T)=p,\ \gamma_v'(T)=v$ and the final segment reverses a radial minimizing geodesic. On the compact set of $v$ and $t\in[\eta,T-\eta]$, the distance to $p$ has a strictly positive minimum. Choose $r>0$ below this minimum and below $\eta$. Thus every $\gamma_v$ lies strictly outside the closed ball of radius $r$ during $r<t<T-r$, and crosses the radius-$r$ circle radially outwards and inwards at $t=r$ and $t=T-r$, respectively.

## Proof and verification

**Original question.** Isabel Beach, [arXiv:2507.07797v1, Introduction just after Corollary 2](https://arxiv.org/html/2507.07797v1#S1), asks whether a convex-boundary Riemannian 2-disk can have shortest orthogonal geodesic chord longer than twice its intrinsic diameter. Her [author page](https://ibeach.github.io/) lists the work as accepted in the Journal of Topology and Analysis. We construct a compact smooth Riemannian disk with strictly convex boundary in her sense, such that **every** nonconstant geodesic meeting the boundary orthogonally at both endpoints and nowhere in between has length \(2\pi\), while the diameter is \(<\pi\).

## 1. Common exterior return time on a Zoll sphere

Fix one of the Zoll metrics \(g\) on \(S^2\) given by Balacheff–Croke–Katz, [arXiv:0711.1229v2, Theorem 1.4 and the based-loop consequence immediately below](https://arxiv.org/html/0711.1229v2#S1). Its diameter \(D\) is \(<\pi\), its unit geodesic flow has period \(T=2\pi\), and no geodesic returns to its starting point at a time strictly between \(0\) and \(T\). The last assertion is the based-loop consequence on the very same metrics. Only returns to one fixed point \(p\in S^2\) will be used.

Choose \(0<\eta<\min(\operatorname{inj}_g(p),T/4)\). For a unit vector \(v\in T_pS^2\), let \(\gamma_v(t)=\exp_p(tv)\). For \(t\in[0,\eta]\), \(d_g(p,\gamma_v(t))=t\). For \(t\in[T-\eta,T]\), this distance is \(T-t\), since \(\gamma_v(T)=p,\ \gamma_v'(T)=v\) and the final segment reverses a radial minimizing geodesic. On the compact set of \(v\) and \(t\in[\eta,T-\eta]\), the distance to \(p\) has a strictly positive minimum. Choose \(r>0\) below this minimum and below \(\eta\). Thus every \(\gamma_v\) lies strictly outside the closed ball of radius \(r\) during \(r<t<T-r\), and crosses the radius-\(r\) circle radially outwards and inwards at \(t=r\) and \(t=T-r\), respectively.

## 2. Smooth strictly convex replacement collar

Take the exterior \(S^2\setminus B_r(p)\) and attach to its circle a cylinder \([0,r]\times S^1\) along \(\{r\}\times S^1\). The remaining boundary is \(\{0\}\times S^1\). Write the original polar metric near \(p\) as
\[
dt^2+A(t,\theta)^2d\theta^2
\]
where \(A(t,\theta)>0\) for \(t>0\) and \(A(t,\theta)=t+O(t^3)\) uniformly in angle. Let \(\chi\) be a smooth \([0,1]\)-valued cutoff of \(t/r\), identically zero up to \(1/4\) and one from \(3/4\) onwards. Give the collar the metric \(dt^2+F(t,\theta)^2d\theta^2\) with
\[
F(t,\theta)=(1-\chi(t/r))(r-t/2)+\chi(t/r) A(t,\theta).
\]
It is positive and smooth even at the new boundary (where there is no polar collapse), and agrees with the original metric on an open collar of the gluing interface. The resulting compact smooth surface \(M_r\) is a disk. Its inward normal at \(t=0\) is \(\partial_t\). A unit tangent \(U\) of the boundary has \(\langle\nabla_U U,\partial_t\rangle=-F_t/F=1/(2r)>0\). This is the strict boundary-convexity condition, giving the local uniqueness and interior location of the short connecting geodesic for nearby boundary points as in Beach's Introduction. It also follows directly by extending the collar slightly across \(t=0\): in the portion where \(F_t=-1/2\), a geodesic's \(t\) coordinate satisfies \(t''=F F_t(\theta')^2\), so a short nonconstant geodesic with endpoints at \(t=0\) has \(t>0\) in its interior.

The unit-speed geodesic normal to each boundary point is the fixed-angle curve up the collar, because \(g_{tt}=1\) and \(g_{t\theta}=0\). At time \(r\) it enters the original exterior as the radial \(\gamma_v\) at its time \(r\). It follows exactly the exterior segment of length \(T-2r\) from §1. When it returns to the interface, its velocity is radial towards \(p\), so it traverses the collar straight back to the new boundary in time \(r\), still at unit speed. This first new-boundary return is orthogonal, at total time \(T\). Any admissible nonconstant chord starts on one of these unique inward normals and ends on its first boundary return. Thus all chords have length \(T\), including every shortest chord.

## 3. Intrinsic diameter comparison

For endpoints in the original exterior, take an original minimizing segment of length \(\le D\). If it meets the ball, replace its portion between the first and last radius-\(r\) interface points by the shorter boundary-circle arc on the interface. This replacement stays in the disk and costs at most half the interface circumference, bounded by \(C r\) for a constant \(C\) independent of small \(r\). The initial and final portions stay in the original exterior. For endpoints in the collar, first connect them to the interface along their meridians, at extra total cost at most \(2r\). Hence
\[
\operatorname{diam}(M_r)\le D+(C+2)r.
\]
Shrink \(r\) further so that the right-hand side is strictly less than \(\pi\). This returns the strict original inequality \(2\operatorname{diam}(M_r)<T\).

## 4. Source comparisons and consistency check

The 2009 Balacheff–Croke–Katz result is for a closed sphere (and for based loops there). The new step is to turn a small puncture into a **convex** smooth boundary while preserving the common radial length, and to pay for the intrinsic rather than extrinsic diameter of the remaining disk. Beach's proof of her Theorem 2 uses a convexifying collar to find a chord orthogonal at at least one end. It supplies neither the present radial first-return calculation nor the strict diameter estimate. Her later [co-authored arXiv:2509.19620v1, Theorems 1.1–1.2 and Corollary 4.4](https://arxiv.org/html/2509.19620v1#S4) gives upper bounds under different hypotheses. Rademacher's [arXiv:2407.02905](https://arxiv.org/abs/2407.02905) gives generic simplicity and multiplicity, mostly in \(n\ge3\). Checked these originals, the author page, journal links, preprint successors and public GitHub code, issues, PRs, commits and formalization terms. No same-scope proof or witness was identified.

The construction also exposes an incompatibility with the geometric conclusion of Longa–Piccione–Santos, [Math. Z. 313:78 (2026), Lemma 8(i) and Theorem 16(i)](https://link.springer.com/article/10.1007/s00209-026-04073-w). Under their Definition 1 this disk is Zoll with boundary, since every normal returns orthogonally and there is no intermediate contact, including tangency. Their conclusion would imply that one interior point has distance \(T/2\) from the boundary. The intrinsic diameter comparison rules this out. The precise unsupported inference in Lemma 8 is from \(\Sigma_t=\Sigma_{T-t}\) and minimality of a boundary normal of length \(d\) ending on \(\Sigma_t\) to \(d=t\). Those facts only imply \(\Sigma_d\cap\Sigma_t\ne\varnothing\), and rule out neither other layer intersections nor equal points at differing times. The diameter bound here uses an explicit comparison curve and does not depend on that lemma. This consistency check is not a second original-question claim.
