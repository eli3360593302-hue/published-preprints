# WNT 024:18, subquestion 1. An early maximal non-coprime window for odd thin moduli

[Read the full proof](../../proof-notes/2026-12-01/arithmetic/wnt-024-18-subquestion-1-an-early-maximal-non-coprime-window-for-odd-thin-moduli-0dffc070-396.md)

**Independently checked answer**

## Original problem

Let L(n) be the maximal count of consecutive integers each individually having a nontrivial common factor with n>1. For squarefree thin n with k=omega(n) odd and k less than the least prime divisor, L(n)=k. The source uses centered additive permutations to put the first positive witness for k=3 before n/3, and asks in subquestion 1 to compute an improved bound for odd k.

All squarefree n>1 with positive odd k and all prime divisors exceeding k. Positive witness means a length-k interval of non-coprimes in the first period, with its smallest member positive. Report center and first member separately; k=1 is a boundary.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=6](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=6)

## Result

For $k\ge3$, every $C(a)$ is nonzero modulo $n$, since a nonzero offset has magnitude at most $j<p_i$. The set $\mathcal C$ is closed under negation, by replacing $a$ with $-a$. If $h$ is the least positive center, $h$ thus equals the minimum circular distance of $\mathcal C$ from zero, measured in integer units. Also $h\ge j+2$. Indeed if $1\le h\le j+1$ then the witness interval contains 1. In particular $s(n)=h-j$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
