# DiMuro Conjecture 1 follows from the first surviving mark

**Independently checked answer**

## Original problem

For every k,m,n with n>=m, and every forbidden word gamma in [k]^m containing at least one symbol a<=k-2, does preferred-smallest greedy starting at k^n visit every cyclic gamma-avoiding length-n word exactly once?

Literal cyclic occurrences, no relabeling of gamma or host. Single-coordinate increases may jump over symbols, per DiMuro Theorem 1; source greedy stops on returning to its n-letter seed.

[https://arxiv.org/pdf/1805.11641v1#page=14 §4.6 Conjecture 1; Theorem 1 on physical p3.](https://arxiv.org/pdf/1805.11641v1#page=14)

## Result

Call a start $j$ eligible if its mask agrees with the forbidden mask everywhere except at one position, where the host has a mark and $\gamma$ is unmarked. That differing position gives a unique host mark $p$, the only one whose removal could turn this near occurrence into an exact mask match. Map the eligible start to the host site $j+a(\gamma)$ modulo $n$. This site is a surviving mark: it agrees with the marked position of $\gamma$, so it cannot be $p$. Its position determines $j$ uniquely. Thus, if $w$ has $M$ marked sites, there are at most $M$ eligible starts for each $\gamma$. The argument works for $m=n$ because a window visits each host coordinate only once.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
