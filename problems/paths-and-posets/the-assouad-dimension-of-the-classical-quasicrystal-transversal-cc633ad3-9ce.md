# The Assouad dimension of the classical quasicrystal transversal

**Independently checked answer**

## Original problem

For each classical quasicrystalline tiling listed here—the Penrose tiling, the octagonal tiling, and each of the three classes of icosahedral tilings used to model quasicrystalline metallic alloys—equip its tiling space with the combinatorial metric, and let d be the physical dimension of that tiling. Writing dim_A(X) for the infimum of all s >= 0 such that there is a constant C > 0 for which every discrete Y subset X with a <= d_X(x,y) <= b for all distinct x,y in Y satisfies #Y <= C(b/a)^s for all a,b > 0, is the Assouad dimension of this tiling space exactly d, given the established bounds d <= dim_A < d+1?

[Section 1](https://arxiv.org/abs/1202.4330)

## Result

**Separation.** There is $c>0$ such that distinct occurrences of any $r$-patch are at least $cr$ apart for $r\ge r_0$. In fact suppose equal $r$-patches occur at $x,x+t$, with $t\ne0$. By aperiodicity there is $z\in X$ with the label at $z+t$ absent or different, or such a $z$ for $-t$. In the latter case one can exchange $x$ and $x+t$; write $t$ for the resulting signed vector. The witness is in the rooted radius $s=\max(r_0,|t|)$ patch at $z$. By the hypothesis there is a copy at $y\in B(x,Ls)$. If $(L+1)s\le r$, both $y$ and $y+t$ lie in the applicable balls, and equality of the two $r$-patches asserts that the label at $y+t$ agrees with that at $y$, a contradiction. For $r\ge (L+1)r_0$ this gives $|t|>r/(L+1)$; in the remaining bounded range use uniform puncture separation.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
