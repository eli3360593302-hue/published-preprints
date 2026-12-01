# CRIM Conjecture 7: finite diagnostics and the remaining boundary issue

**Partial progress**

## Original problem

Decide if every finite ordered meld of losing thick hooks is losing.

CRIM normal play on integer partitions, one arbitrary row or column deletion. Thick hook [c^a,b^(r-a)] with r>a>=2 and c>b>=2, losing iff same parity dimensions by Theorem 9. Meld exact §2.1 ordered associative operation.

[arXiv:2606.16828v1 Conjecture 7 and §§2.1,2.2, Theorem 9 and Theorems 3,16](https://arxiv.org/html/2606.16828v1#S5.SS1)

## Result

[Original Conjecture 7](https://arxiv.org/html/2606.16828v1#S5.SS1). The target is every finite ordered meld of losing thick hooks, all sizes. This is a partial result. The supplied exact Boolean recursion checks all 50,625 ordered pairs of the 225 eligible hook shapes with both dimensions at most 8. It also checks 5,000 lexicographically resolved smallest-area triples from the explicit source universe (factor dimensions at most 7 and area at most 30), whose largest meld area is 89. No counterexample occurred in these ranges. A row deletion removes one entry of a partition; a column deletion at c subtracts 1 from every row whose length is at least c, and removes any resulting zeros. Equal row lengths yield duplicate moves. Column choices are equivalent when the set of rows of length at least c is unchanged, and a representative is a distinct part length. The Boolean recursion marks the empty partition losing and each other position losing exactly when all legal options are winning.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
