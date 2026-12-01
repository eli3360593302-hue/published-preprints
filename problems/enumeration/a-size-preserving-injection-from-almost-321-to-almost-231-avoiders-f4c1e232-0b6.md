# A size-preserving injection from almost-321 to almost-231 avoiders

**Independently checked answer**

## Original problem

Construct a length-preserving injection from Av(321)^{+1} to Av(231)^{+1}.

Classical pattern avoiders after deleting at most one entry and standardizing, no multiplicity for choice of deleted entry. All lengths.

[Brignall–Ekhad–Smith–Vatter, Almost avoiding permutations, Discrete Math. 309 (2009), 6626–6631, §4 Problem 10. Original journal DOI https://doi.org/10.1016/j.disc.2009.06.027.](https://arxiv.org/pdf/2007.15111v1#page=8)

## Result

For pure avoiders, use the classical RSK bijection to a pair of two-row tableaux, join their row words into a Dyck path as below, and use the ordinary maximum decomposition to decode a 231-avoider. This gives a bijection on the pure avoiders. Now consider a permutation that contains 321 and almost avoids it. By Brignall et al., Proposition 3 (Greene's theorem gives the same equivalence), its two tableaux have common shape $(a,b,1)$. Read each tableau by listing the row of each label in increasing label order. Erase its one symbol 3. Each remaining row word is ballot, with $a$ upsteps, $b$ downsteps, and length $N=a+b$. Store the erased symbol's gap as the number of remaining symbols before it. The gap may be any index from the first downstep through $N$, inclusively: this is exactly the requirement that the third-row cell have its second-row predecessor. The condition on the first row already follows from the ballot word.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
