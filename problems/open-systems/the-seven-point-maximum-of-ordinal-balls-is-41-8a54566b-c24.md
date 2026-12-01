# The seven-point maximum of ordinal balls is 41

[Read the full proof](../../proof-notes/2026-12-01/open-systems/the-seven-point-maximum-of-ordinal-balls-is-41-8a54566b-c24.md)

**Independently checked answer**

## Original problem

For every integer n >= 1, let (X,L,delta) be an ordinal space with |X|=n, where L is a linearly ordered set with least element 0 and delta:X x X -> L is surjective and symmetric, with delta(x,y)=0 if and only if x=y. For c in X, put Sp(c)={delta(c,x):x in X}; for every cut (A,B) of Sp(c) with nonempty initial segment A, call Bc={x in X:delta(c,x) in A} a ball, and let B_X be the set of all such balls. Is max{|B_X|:|X|=n}=b_n, where b_1=1, b_2=3, b_3=6, b_4=12, b_5=19, b_6=29, b_7=40, ... is OEIS sequence A263511, equivalently described in the paper as the total number of ON cells after n iterations of Rule 155 started from one ON cell?

[Section 6](https://arxiv.org/abs/2412.17391)

## Result

Keller–Petrov, *Ordinal spaces*, [arXiv:2412.17391, Section 6, Conjecture 6.1](https://arxiv.org/html/2412.17391#S6), journal metadata [10.1007/s10474-019-00972-z](https://doi.org/10.1007/s10474-019-00972-z). The conjecture gives $b_7=40$, using its displayed indexing. The exact maximum over every seven-point ordinal space is $41$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
