# Hardin A226870: exact full signed determinant image polynomials

**Independently checked answer**

## Original problem

Prove all five exact source polynomials and any signed Barker onsets, plus all-width degree and sharp leading coefficient whenever derived.

Output records exact signed determinant in {-1,0,1} from globally weak lex-sorted binary (n+1)×(k+1) witness. Count distinct n×k outputs.

[Native columns k1..5 degree3*2^(k−1)-1, printed poly companions A226866–A226869 and Barker k2/3.](https://oeis.org/A226870)

## Result

Consequently at an even noninitial prefix there are two possible distinct nonzero segments, using the rows $1,2,3$ or $0,1,2,3$; these differ in the last signed coordinate of the incoming mask, while the zero step $0\to1$ is omitted from the nonzero word. At an odd prefix these two are possible and so is $0,2,3$, which has an incoming mask like the second choice but distinguishes itself from it by the last coordinate of the first internal mask (0 instead of $-1$). The prefix-zero block has one nonzero segment because any legal two-edge choice uses $1\to2\to3$. Its optional starting $0$ changes only zero positions. These alternatives exhaust the maximal nonzero words by the preceding internal analysis. They are independent across blocks: the previous block always ends at rank 3, and in the first block choose $1,2,3$ to resolve the two low comparisons as soon as possible. For higher comparisons, the earliest power-of-two prefix block is present and suffix changes do not alter the first difference between its high columns. This gives legal lex-sorted witnesses for all listed combinations.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
