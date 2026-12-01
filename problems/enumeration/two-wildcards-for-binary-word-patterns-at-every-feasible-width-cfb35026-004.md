# Two wildcards for binary word-patterns at every feasible width

**Independently checked answer**

## Original problem

Do binary word-pattern upwords always exist with exactly two wildcard letters? Determine the complete threshold in width, with existence for all n>=3 in particular.

Finite linear upword over {0,1,*}, independent context-free wildcard completions, each of the 2^n−1 words except 1^n occurs exactly once and each completion is admissible. The two wildcards may occur anywhere.

[https://numdam.org/item/10.1051/ita/2020004.pdf#page=6 Remark 2.4 followed by Problem 2.5.](https://numdam.org/item/10.1051/ita/2020004.pdf#page=6)

## Result

A linear universal partial word for the binary word-patterns of length $n$ with exactly two context-free wildcards exists if and only if $n\ge3$. This settles Chen–Kitaev Remark 2.4, with explicit small witnesses and a uniform all-width construction. For $n\ge6$ the construction starts with the prefix below, with wildcard positions $1,n+1$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
