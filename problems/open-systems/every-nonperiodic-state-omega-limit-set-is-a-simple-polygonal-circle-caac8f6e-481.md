# Every nonperiodic state omega-limit set is a simple polygonal circle

**Independently checked answer**

## Original problem

For any X∈R⁴ whose orbit under F(x,y,z,w)=(y,z,w,max(0,y,z,w)-x) is nonperiodic, determine whether its omega-limit set in R⁴ is a simple closed curve (or at least connected).

Original arbitrary real seeds, actual four-dimensional orbit and original max(0, ...) recurrence. Include degenerate normalized boundary z=0 or w=x when period remains irrational.

[§5 paragraph following omega_F(gamma) definition before Figures 2–3](https://arxiv.org/abs/2306.12061)

## Result

The piecewise-linear homeomorphism $F$ maps a compact segment, after any finite number of steps, to an embedded polygonal arc with finitely many straight segments. A finite union of such arcs is a finite embedded graph: split segments at intersection points and endpoints of all collinear overlaps. It has more than one point since $I$ has length $d>0$. The points where the graph is not locally an open interval form a finite set $E$, invariant under every graph homeomorphism, in particular $F|_S$. If $E$ were nonempty then any orbit starting there would be finite, contrary to $\omega_F(Y)=S$ for every $Y\in S$. Therefore every vertex has local degree two. A nontrivial connected finite graph all of whose local degrees are two is a circle. The resulting embedded circle is polygonal and simple. The finite join construction is the additional step beyond the earlier scalar limit interval and period results. The reused #19838 block identities pay the actual return coordinates, time residues and weak state comparisons. No extra reduction of the orbit to a scalar observable is used.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
