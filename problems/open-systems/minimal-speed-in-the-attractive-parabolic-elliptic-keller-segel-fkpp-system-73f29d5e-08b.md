# Minimal speed in the attractive parabolic–elliptic Keller–Segel–FKPP system

**Independently checked answer**

## Original problem

For every d>0 and χ>0, consider on (0,∞)×R the Keller-Segel-FKPP system u_t+χ(uv_x)_x=u_xx+u(1-u) and -d v_xx=u-v. Does there exist a traveling-wave solution (c,U,V) with c=2, where u(t,x)=U(x-ct), v(t,x)=V(x-ct), U∈C^2(R)∩L∞(R) is positive, liminf_{z→-∞}U(z)>0, and lim_{z→∞}U(z)=0? Equivalently, since every such traveling wave has speed c≥2, is the minimal traveling-wave speed equal to 2 for every d>0 and χ>0?

Every such wave has c>=2; c=2 known for |chi| small; source proves existence of waves for all chi (no smallness) and sees a Hopf-type bifurcation to pulsating fronts for chi>(1+sqrt d)^2.

[Section 2, Numerical simulations ('it is tempting to conjecture that c=2 for chi>0')](https://arxiv.org/abs/2304.10024v2)

## Result

There every interior stationary point of $U_a>0$ is a strict maximum, because $U_a''=-B_aU_a<0$ at such a point. Hence there is at most one stationary point in $(L,a)$: every zero of the derivative is a strict crossing from positive to negative, so two such zeros would force a crossing in the other direction between them. If a maximizer $x_a>L$ occurs, $x_a<a$ because $U_a(a)=0$, and $U'_a>0$ on $(L,x_a)$. On any such increasing interval let $r=U'_a/U_a>0$. Expanding the slab ODE gives

$$
r'=-r^2-A_a r-B_a\le-r^2-\tfrac12,\qquad
 (\arctan(\sqrt2 r))'\le-1/\sqrt2 .
$$

Since the angle belongs to $(0,\pi/2)$, $x_a-L\le\pi/\sqrt2$. Thus a maximizer is bounded uniformly in $a$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
