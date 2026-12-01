# Direct path bijections for $(231,\boxed{123})$-avoiders

[Read the full proof](../../proof-notes/2026-12-01/enumeration/direct-path-bijections-for-231-boxed-123-avoiders-e901115e-e34.md)

**Independently checked answer**

## Original problem

Construct direct combinatorial bijections to the named A004148 families for the (231, boxed 123)-avoiding permutations of Theorem 5, with the exact index shift; peakless Motzkin paths and Dyck paths with neither UUU nor DDD.

Classical unrestricted 231 avoidance and 123 occurrence whose enclosing rectangle has no other permutation point. Arbitrary finite size; empty cases and source shift included. No extra statistic demanded.

[§5 paragraph beginning “Another open problem”; Theorem 5 enumeration and following proof (author PDF physical pp.10–13 https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/mesh.pdf#page=13)](https://doi.org/10.1016/j.dam.2012.08.015)

## Result

Finally the assembled words avoid mixed boxed occurrences. If two chosen entries $u<v$ are from $L$ and the top is $N$ or in $R$, use the terminal consecutive descent $a+1,a$ in $L$. For $v=a$, the unused $a+1$ blocks the rectangle. For $v\ne a$, necessarily $u<a$, since otherwise $u,v,a$ is $231$ in $L$; the unused $a$ blocks. If there is one chosen entry in $L$ and an increasing chosen pair in $R$, the later of that pair must occur after $x+1,x$ (the minimum of $R$ and its predecessor). It cannot be either member of the descent, and if it were before this descent, the pair followed by $x$ would form $231$. So at least one of $x+1,x$ is an unused blocker between the chosen entry of $L$ and the top entry. The remaining mixed option with $N$ as a nonfinal entry cannot be increasing. For $231$, different blocks cannot contribute a forbidden triple because the left interval is smaller than the right one, and $N$ has no descending pair that crosses this split. This proves the table and both reconstruction rules.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
