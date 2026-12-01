# A third independent first integral for the fourth-order max recurrence

[Research question card](../../../problems/open-systems/a-third-independent-first-integral-for-the-fourth-order-max-recurrence-e0ab6aa0-32d.md)

## Original problem

For arbitrary real initial data, let F:R^4 -> R^4 be F(x,y,z,w)=(y,z,w,max(0,y,z,w)-x). Two first integrals are V1(x,y,z,w)=max(0,x,y,z,w)+max(0,-x)+max(0,-y)+max(0,-z)+max(0,-w) and V2(x,y,z,w)=max(0,x,y,z,w,x+w)+max(0,x,y)+max(0,y,z)+max(0,z,w)-x-y-z-w; they are functionally independent on a nonempty open set. Given that four functionally independent first integrals are excluded for F, does there exist a nonconstant real-valued first integral V3, defined on a nonempty open subset of R^4 and satisfying V3(F(X))=V3(X) wherever both sides are defined, such that V1, V2, and V3 are functionally independent on a common nonempty open subset?

Four independent integrals excluded (non-periodic bounded orbits exist, accumulating on compact intervals); the source finds V2 and suggests a third from numerics.

[Section 5, Conclusions and other future directions](https://arxiv.org/abs/2306.12061)

## Result

For explicit verification, the scalar lists after the four seed terms, including all new terms through the new seed, are

$$
\begin{array}{ll}
1:&(w-x,w-y,d,-z,x-z,x+y-w-z,x-w,x,z,w+z-y,w),\\
2:&(w-x,d,w-v,-z,x-z,x-w,x-z-w+v,x,z,w,w+z-v),\\
3:&(w-x,d,-z,d-s,x-z,x-w,x,x+s-d,z,w),\\
4:&(w-x,d,s-w,d-s,x-z,x-w,x+d-s,x,z,w,s-d),\\
5:&(u-x,w-u,d,-z,d+x-u,x-z,x-w,x,u-d,z,w).
\end{array}
$$

For instance, in the third and fourth rows the third new value is $\max\{s,d\}-w$, and the fourth is $d-s$; this gives the displayed two cases. The weak boundary cases $y=z$, $y=w$, $s=d$ use the displayed valid iterates at equality with no appeal to irrationality.

## Proof and verification

**Original question.** Linero Bas, Mañosa and Nieves Roldán, [§5 of arXiv:2306.12061v1](https://arxiv.org/html/2306.12061#S5) and [JMAA 531 (2024), 127895, author-accepted copy p. 28](https://upcommons.upc.edu/bitstreams/58dc6507-4044-4cbb-b6ed-7010f14a1e05/download#page=29), ask for a third real first integral of \(F(x,y,z,w)=(y,z,w,\max(0,y,z,w)-x)\), independent of their \(V_1,V_2\) on a common nonempty open set. Define the following globally:
\[
 V_3(X)=-\liminf_{n\to\infty}\pi_1 F^n(X).
\]
This is real because the given positive-part integral \(V_1\) bounds the absolute value of every coordinate, and is invariant since discarding finitely many terms leaves the liminf unchanged. The following formula holds on the original normalization cell, including the rational as well as irrational rotation parameters:
\[
 V_3(x,y,z,w)=\max\{x-w,z\}\quad\text{if }0<z\le y\le w<x,\quad z<w. \tag{1}
\]
In particular this is a continuous piecewise-linear first integral on the full invariant open saturation of \(0<z<y<w<x\). No regularity on the rest of the global liminf extension is needed.

## Calculation of the liminf on the whole normalization cell

Fix \(x,w,z\) as in (1) and let \(d=w-z>0\). We use the five normalized blocks in the source's Table 1, with their short signatures below independently checked by applying the recurrence. The last column lists exactly the possibly negative new values during the indicated block step (some are zero on boundaries), with repeated values omitted. A block step of length \(j\) means \(j\) new scalar terms and the new four-consecutive-term seed.

| Seed and condition | Length | New seed | Possibly negative new values |
| --- | ---: | --- | --- |
| \((x,y,z,w),\ z\le y\le w\) | 11 | \((x,z,w+z-y,w)\) | \(w-x,-z\) |
| \((x,z,v,w),\ z\le v\le w\) | 11 | \((x,z,w,w+z-v)\) | \(w-x,-z\) |
| \((x,z,w,s),\ 0\le s\le d\) | 10 | \((x,x+s-d,z,w)\) | \(w-x,-z\) |
| \((x,z,w,s),\ d<s\le w\) | 11 | \((x,z,w,s-d)\) | \(w-x,s-w,d-s\) |
| \((x,u,z,w),\ w<u\le x\) | 11 | \((x,u-d,z,w)\) | \(u-x,w-u,-z\) |

For explicit verification, the scalar lists after the four seed terms, including all new terms through the new seed, are
\[
\begin{array}{ll}
1:&(w-x,w-y,d,-z,x-z,x+y-w-z,x-w,x,z,w+z-y,w),\\
2:&(w-x,d,w-v,-z,x-z,x-w,x-z-w+v,x,z,w,w+z-v),\\
3:&(w-x,d,-z,d-s,x-z,x-w,x,x+s-d,z,w),\\
4:&(w-x,d,s-w,d-s,x-z,x-w,x+d-s,x,z,w,s-d),\\
5:&(u-x,w-u,d,-z,d+x-u,x-z,x-w,x,u-d,z,w).
\end{array}
\]
For instance, in the third and fourth rows the third new value is \(\max\{s,d\}-w\), and the fourth is \(d-s\); this gives the displayed two cases. The weak boundary cases \(y=z\), \(y=w\), \(s=d\) use the displayed valid iterates at equality with no appeal to irrationality.

Rows 1 and 2 bring \((x,y,z,w)\) to \((x,z,w,y)\). Apply row 4 repeatedly until the last entry lies in \([0,d]\), then apply row 3. This gives \(u=x+s-d\in[x-d,x]\), with \(x-d\ge z\). If \(u>w\), apply row 5 until \(u\le w\); each last subtraction preserves \(u\ge w-d=z\). This returns to row 1 in finite time with exactly the same \(x,z,w\), so it can repeat forever. In row 4 the two extra nonpositive values each belong to \([-z,0]\); in row 5 they belong to \([w-x,0]\). Thus no ensuing term drops below \(\min(w-x,-z)\). Both \(w-x\) and \(-z\) occur in row 1 of every return. Their infinite recurrence proves (1) even for periodic orbits arbitrarily close to the nonperiodic ones. It also explains why invoking only the source's nonperiodic Theorem A would be insufficient for the open-set independence argument.

The map \(F\) is a piecewise-linear homeomorphism with inverse \((a,b,c,e)\mapsto(\max(0,a,b,c)-e,a,b,c)\). Hence the saturation just described is open, and \(V_3\) is there locally the composition of (1) with a finite iterate of \(F\) or \(F^{-1}\). On the open subcell \(0<z<y<w<x\), \(x-w>z\), the three integral components are exactly
\[
 (V_1,V_2,V_3)=(x,\ x+w-z,\ x-w).
\]
The minor in variables \(x,z,w\) has determinant 1. Consequently the joint map has rank three on that subcell. This proves the required functional independence on an actual open set, with no exclusions based on rational or irrational ratios.

## Prior work and scope

[Linero Bas and Nieves Roldán, *Periods of a max-type equation*, arXiv:2111.01651, Proposition 12 and §3](https://arxiv.org/abs/2111.01651) give the return itinerary and periodic classifications. The present source's Theorem A identifies the interval endpoint for nonperiodic inputs and its Table 1 supplies the itinerary; these ingredients are credited, and there is no novelty claim for the nonperiodic interval formula. The explicit invariant with the open-cell calculation for both period types and its independence addresses the question still asked at the end of the accepted copy. Searches by authors, both article IDs, alternative exact recurrence/third invariant wording, crossrefs and GitHub/Lean did not locate a subsequent same-scope resolution. This calculation makes no assertion about the topology of individual level sets or orbit closures.
