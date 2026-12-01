# Rounded four-fifths backward trees have density-zero survival

**Partial progress**

## Original problem

For f(x)=round(4x/5) and each positive integer root x0>=3 with 5 not dividing x0, is the tree of increasing backward paths avoiding multiples of 5 always finite? Can the critical branching heuristic be made rigorous, what happens for multiplying by (q-1)/q and forbidding multiples of q, and what explains the difference from floor?

Positive integer nodes and every child y>v with f(y)=v and 5 not dividing y (generalization: q not dividing y). At 4/5 no tie. For a general even q a rounding tie convention must be specified. Keep universal extinction and randomized-root statements distinct.

[https://math.stackexchange.com/questions/5154747/extinction-of-the-backward-tree-of-x-to-operatornameround0-8x-avoiding-m](https://math.stackexchange.com/questions/5154747/extinction-of-the-backward-tree-of-x-to-operatornameround0-8x-avoiding-m)

## Result

Rounded four-fifths backward trees have density-zero survival.

For the original nearest-integer map $x\mapsto\operatorname{round}(4x/5)$ with strictly increasing backward paths avoiding multiples of 5, roots with infinite trees have relative natural density zero among $x\ge3,\ 5\nmid x$. Their fixed-depth width has exact mean 1 and is a martingale under the corresponding 4-adic Haar law. For general $q\ge4$ with multiples of $q$ forbidden, the same conclusions hold for rounding $(q-1)x/q$ with fixed up or down decisions at ties. Ties to even (even $q$) give a decaying mean instead. Floor and the critical $q=3$ case admit explicit infinite paths.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
