# No least-letter greedy universal partition word at width eight

**Independently checked answer**

## Original problem

For every n, can some initial word of length n−1 produce a linear universal word for set partitions of [n] by repeatedly appending the least positive integer giving a previously unseen equality pattern?

Actual integers have given order; each pattern is a set partition induced by equal symbols. Seed arbitrary, including repeated and large labels. Outcome linear length B_n+n−1 with no repeated window partition.

[§1.3 accepted p313 and preprint physical p5 lines 154–176](https://arxiv.org/pdf/2408.05984v1#page=5)

## Result

No least-letter greedy universal partition word at width eight.

**Answer.** At $n=8$, the largest possible number of visited window patterns is exactly $4139$, whereas $B_8=4140$. The allowed initial word may contain repeated symbols and arbitrarily large positive integers. Thus the all-width linear existence proposal is false. The finite proof below has $10{,}240{,}869$ normalized seed instances, coalescing after 16 steps to only $4138$ live exact states.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
