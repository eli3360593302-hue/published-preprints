# Unrefined Cayley equivalence determines the maximum and the number of singleton ranks

**Independently checked answer**

## Original problem

Show that unrefined Cayley-Wilf equivalence determines the maximum symbol.

Let p,q be any two Cayley patterns of equal positive length. All length-n avoidance counts agree, with the original order-and-equality containment. A Cayley word with maximum k has alphabet 1..k.

[Published AJC 94(2), printed p.296, Conjecture 8.7; arXiv:2407.19583v1 §8.](https://ajc.maths.uq.edu.au/pdf/94/ajc_v94_p267.pdf#page=30)

## Result

For every nonempty Cayley pattern $p=p_1\cdots p_m$, the number $G(p)$ of Cayley words of length $m+1$ containing p is

$$
G(p)=(2k+1)(m+1)-m-2s,
\qquad k=\max(p),\quad s=\#\{x:\text{$x$ occurs exactly once in $p$}\}.
\tag{1}
$$

Consequently the single ordinary avoidance count $\lvert\operatorname{Cay}(p)[m+1]\rvert$, with known m, determines both k and s. This proves the full [Cerbai–Claesson–Ernst–Golab Conjecture 8.7, AJC 94(2), p.296](https://ajc.maths.uq.edu.au/pdf/94/ajc_v94_p267.pdf#page=30).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
