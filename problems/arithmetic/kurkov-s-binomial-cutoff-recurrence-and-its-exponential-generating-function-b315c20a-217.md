# Kurkov's binomial-cutoff recurrence and its exponential generating function

**Independently checked answer**

## Original problem

Let R(0,q,m)=1 and R(n,q,m)=R(n−1,q+1,m)+sum_{j=0}^{q−m} binom(q+1,j) R(n−1,j,m), with empty sums zero. Prove or refute for all n>=0 both R(n,0,0)=(n+1)! and R(n,0,1)=a(n+1), where a is A266328, with EGF A=exp(integral B), B=exp(−x)exp(integral A), formal integrals at 0. The further original question requests an EGF for b(0,m)=1, b(n,m)=R(n−1,0,m), for arbitrary natural m.

All n,q,m nonnegative, formal EGFs over Q. Repeat the branch m=0 even if N in the final sentence is read to start at 1. The optional general-m item is part of this investigation but originally the author permits answering the first two branches alone.

[https://mathoverflow.net/questions/450717/recursion-for-the-a266328-by-analogy-with-non-standard-recursion-for-factorials](https://mathoverflow.net/questions/450717/recursion-for-the-a266328-by-analogy-with-non-standard-recursion-for-factorials)

## Result

For $m=1$, $K_1(t)=e^t-t$. Equation (1) is exactly the series reversion formula in the [A266328 internal record, rev. 53](https://oeis.org/A266328/internal). It also gives the original pair of equations directly. Put $t(x)=L_1^{\langle-1\rangle}(x)$, $A=e^t$, and $C=t'$. Differentiating $L_1(t)=x$ gives $C=e^t-t$, hence $C'=(A-1)C$. The constants are $t(0)=0$, $C(0)=1$. Therefore $A=\exp(\int_0^x C)$ and $C=\exp(-x)\exp(\int_0^x A)$. These equations uniquely determine the pair by coefficient recursion. This proves $R(n,0,1)=a(n+1)$ for all $n\ge0$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
