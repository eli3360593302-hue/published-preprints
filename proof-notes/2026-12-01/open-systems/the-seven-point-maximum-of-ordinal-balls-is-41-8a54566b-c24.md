# The seven-point maximum of ordinal balls is 41

[Research question card](../../../problems/open-systems/the-seven-point-maximum-of-ordinal-balls-is-41-8a54566b-c24.md)

## Original problem

For every integer n >= 1, let (X,L,delta) be an ordinal space with |X|=n, where L is a linearly ordered set with least element 0 and delta:X x X -> L is surjective and symmetric, with delta(x,y)=0 if and only if x=y. For c in X, put Sp(c)={delta(c,x):x in X}; for every cut (A,B) of Sp(c) with nonempty initial segment A, call Bc={x in X:delta(c,x) in A} a ball, and let B_X be the set of all such balls. Is max{|B_X|:|X|=n}=b_n, where b_1=1, b_2=3, b_3=6, b_4=12, b_5=19, b_6=29, b_7=40, ... is OEIS sequence A263511, equivalently described in the paper as the total number of ON cells after n iterations of Rule 155 started from one ON cell?

[Section 6](https://arxiv.org/abs/2412.17391)

## Result

Keller–Petrov, *Ordinal spaces*, [arXiv:2412.17391, Section 6, Conjecture 6.1](https://arxiv.org/html/2412.17391#S6), journal metadata [10.1007/s10474-019-00972-z](https://doi.org/10.1007/s10474-019-00972-z). The conjecture gives $b_7=40$, using its displayed indexing. The exact maximum over every seven-point ordinal space is $41$.

## Proof and verification

**Scope.** Keller–Petrov, *Ordinal spaces*, [arXiv:2412.17391, Section 6, Conjecture 6.1](https://arxiv.org/html/2412.17391#S6), journal metadata [10.1007/s10474-019-00972-z](https://doi.org/10.1007/s10474-019-00972-z). The conjecture gives \(b_7=40\), using its displayed indexing. The exact maximum over every seven-point ordinal space is \(41\).

## Witness

On \(X=\{a,b,c,d,e,f,g\}\), set every diagonal label to zero and rank the unordered positive labels in the following increasing order, every label distinct:
\[
ac,\ bc,\ af,\ bf,\ bg,\ fg,\ cd,\ dg,\ be,\ ag,\ ef,\ de,\ bd,\ ce,\ eg,\ cf,\ ad,\ ab,\ ae,\ df,\ cg .
\]
At any center, nonempty initial cuts of its spectrum give precisely the prefixes formed by putting the center first and then the other points in increasing incident-edge order. The intermediate balls, ordered by size two to six, are below. Concatenated letters denote sets.
\[
\begin{array}{c|ccccc}
a&ac&acf&acfg&acdfg&abcdfg\\
b&bc&bcf&bcfg&bcefg&bcdefg\\
c&ac&abc&abcd&abcde&abcdef\\
d&cd&cdg&cdeg&bcdeg&abcdeg\\
e&be&bef&bdef&bcdef&bcdefg\\
f&af&abf&abfg&abefg&abcefg\\
g&bg&bfg&bdfg&abdfg&abdefg
\end{array}
\]
The only repeats in this table are \(ac\) and \(bcdefg\), each twice. This gives \(35-2=33\) intermediate balls. There are seven singletons and one full set, hence \(41\).

## Matching upper bound, including ties

For any finite ordinal space, first refine equal edge labels to an arbitrary total ordering of unordered off-diagonal pairs, keeping their diagonal labels zero and every previous strict order. A ball cut of the old labels takes each old equal-label group at a center either entirely or not at all, so it remains the same set at an appropriate new prefix. Refinement cannot lower the number of balls. Consequently it suffices to prove the upper bound when every positive edge label is distinct.

There are at most seven balls per intermediate size, plus seven singletons and the whole set. For size two, the globally smallest edge produces the same ball at both endpoints. Hence there are at most six size-two balls. For size six, the ball at center \(v\) is \(X\setminus\{f(v)\}\), where \(f(v)\) is the unique farthest point. A directed cycle of length at least three in \(f\) is impossible: at each vertex its outgoing edge is longer than its incoming edge, creating a strict increase around the cycle. There are no loops, so if \(f\) were bijective it would partition seven points into two-cycles, which is impossible by parity. Thus there are also at most six size-six balls. The upper bound is \(7+6+7+7+7+6+1=41\).

The original Section 6 Example 6.2 uses distinct labels and the same incident-prefix enumeration at \(n=6\); its construction does not determine the \(n=7\) maximum. [OEIS A263511](https://oeis.org/A263511) begins \(1,3,6,12,19,29,40\), and the source explicitly uses the seventh displayed value. A public discussion of the same sequence for triangular-lattice graph spectra addresses a different invariant. Title, source number, exact ball count and repository searches did not locate this witness or bound.
