# prime-support reduction for a solvable group with 59 subgroups

**Result with limited scope**

## Original problem

For every finite solvable group G, let Sub(G) denote the total number of subgroups of G, including {e} and G. If Sub(G) = 59, must G be nilpotent?

[Section 6, Conclusion and Open Issues](https://arxiv.org/abs/2403.01262)

## Result

There is no cyclic normal Sylow $P$. For $p=2$ its automorphism group is a 2-group and the coprime action is trivial. For $p$ odd write $P=C_{p^a}$, and $K=\ker(H\to\operatorname{Aut}(P))$. Any nontrivial coprime action on a cyclic $p$-group acts nontrivially on every nontrivial quotient, with no fixed nonidentity elements on such quotients. For each $T\le H$, all $a+1$ choices $W\le P$ are invariant. In the quotient by $W$, the complements for $T$ are counted by one if $T\le K$ and by $[P:W]$ if $T\nleq K$. Hence

$$
59=(a+1)u+(1+p+\cdots+p^a)v,\qquad
u=s(K),\quad v=\#\{T\le H:T\nleq K\}.
\tag{2}
$$

Because $p$ is odd, 59 odd implies even $a$. Both $u,v\ge1$, so $a\ge4$ and $p\ge7$ are separately impossible. The remaining kernel orders are 9 and 25. For 25, (2) is $3u+31v=59$, impossible. For 9 the coprime action has image $C_2$, and $3u+13v=59$ forces $u=11,v=2$. Then $H$ is cyclic: otherwise every element outside $K$ generates a proper subgroup outside $K$, which would have to be the same unique proper subgroup $D$ outside $K$. It cannot contain all $|H|/2$ such elements since $|D\setminus K|=|D|/2$. For cyclic $H$ of order $2^e m$ with $m$ odd, $v=\tau(m)=2$ gives $u=e\tau(m)=2e$, contradiction.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
