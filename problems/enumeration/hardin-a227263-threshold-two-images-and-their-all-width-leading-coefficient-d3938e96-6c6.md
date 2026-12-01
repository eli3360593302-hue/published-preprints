# Hardin A227263: threshold-two images and their all-width leading coefficient

**Independently checked answer**

## Original problem

Settle all five printed polynomial laws at exact starts and Barker/Martin width2 where applicable. Derive general eventual degree if possible.

Distinct n×k output masks from lex-weakly ordered binary witnesses; mark a local block iff its sum is at most two.

[Native k1..5 empirical, A227259 Barker/Martin equivalence, exact A227260/A227261 and linked A227262.](https://oeis.org/A227263)

## Result

**Exact state and polynomiality.** Keep the last hidden row and unresolved adjacent column comparisons. For a specified output row, take the union of all successors in that label satisfying lex row order and the first unequal column comparisons. Start from all allowed first rows with their exact unresolved flags. This is deterministic on output prefixes and every nonempty subset is terminal. In the hidden graph a row either increases or stays the same together with its unresolved flags. A deterministic cycle must use the hold symbol of its smallest hidden end state, since a witness ending there cannot increase at any step. Repeated use of a single symbol becomes inclusion-monotone once its repetitions exceed the hidden state count: a path of at least that length contains a loop, and can be lengthened with its endpoint unchanged. Thus a deterministic cycle cannot be nontrivial and each deterministic state has at most one loop label. Stripping loops gives a finite DAG and a generating function which is a finite sum of $x^\ell/(1-x)^r$, with $\ell$ the DAG path length and $r$ its loop sites. The counts are eventually polynomial.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
