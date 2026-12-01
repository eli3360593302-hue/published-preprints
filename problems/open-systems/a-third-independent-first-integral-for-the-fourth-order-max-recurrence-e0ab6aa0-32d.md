# A third independent first integral for the fourth-order max recurrence

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-third-independent-first-integral-for-the-fourth-order-max-recurrence-e0ab6aa0-32d.md)

**Independently checked answer**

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

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
