# Hardin A226992: full numerical subblock-sum images

**Independently checked answer**

## Original problem

Prove all four exact source polynomials, including full width3/4 linked data and additional general width leading count, with Barker width2 attribution.

Binary (n+1)×(k+1) witness with weak lex row/column order, output each full local 2×2 sum in alphabet {0,1,2,3,4}, count distinct output arrays.

[Native empirical columns k1..4 with A226988 Barker and A226989/A226990 exact high-degree polys.](https://oeis.org/A226992)

## Result

For eventual polynomiality and exact source coefficients, keep the last hidden row and unresolved adjacent column comparisons as before, and condition on the exact numeric image row rather than a Boolean predicate. Each such row determines the union of all possible hidden successors with that emitted symbol, preserving column comparisons on each witness. Distinct image words thus use one deterministic walk per word. The finite alphabet has a unique hold symbol per hidden state, and along a witness every edge strictly increases the row or is a hold that preserves the flags. A cycle of subsets forces its least hidden state to stay unchanged throughout, forcing a single label along the cycle. A sufficiently long constant-label hidden path must use a hold loop which can be repeated once more without changing its endpoint, so constant-symbol iteration eventually becomes inclusion-monotone. This excludes every nontrivial cycle, and the least state also forces at most one loop label per subset. Erasing loops gives a finite DAG whose paths contribute $x^\ell/(1-x)^r$ for their length $\ell$ and loop count $r$. The coefficients are eventually polynomial, so the matching witness bounds determine degree and leading coefficient in every width.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
