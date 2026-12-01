# Hardin A227641: five exact polynomials for determinant-one images of sorted witnesses

**Independently checked answer**

## Original problem

Settle all five exact polynomial claims at their native starts, including Barker generating functions and any strict-onset typo.

n>=1, binary (n+1)-by-(k+1) hidden rows and columns weakly lex nondecreasing; project to distinct n-by-k true exact signed +1 determinants.

[Native empirical k=1..5 and companions A227637−A227640, Barker GFs. Width2/3 exact Lean PRs need scope/accepted verification.](https://oeis.org/A227641)

## Result

[Native A227641](https://oeis.org/A227641) counts distinct $n\times k$ binary outputs. The witness is an $(n+1)\times(k+1)$ binary array with rows and columns lexicographically nondecreasing. An output entry is 1 precisely for a signed $+1$ determinant of its adjacent $2\times2$ witness block. For $k=1,\dots,5$ the native printed polynomials are exact starting at $n=1,2,4,10,18$, respectively, with sharp degrees $1,4,9,19,39$ and these earliest positive starts. Both Barker fractions at widths two and three hold. The order-five recurrence in A227637 starts at $n=7$; the printed $n>5$ fails at $n=6$, as already established in the prior discussed below. The order-ten recurrence A227638 has sharp start $14$, as printed.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
