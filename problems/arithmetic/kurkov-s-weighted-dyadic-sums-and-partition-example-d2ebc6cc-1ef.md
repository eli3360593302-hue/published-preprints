# Kurkov's weighted dyadic sums and partition example

**Independently checked answer**

## Original problem

For arbitrary f:N0→Z, b(0)=1, b(2^m(2n+1))=sum_{k=0}^m f(m-k)b(2^k n), and s(n,m)=sum_{0<=k<2^n}b(2^m k), establish s(n,m)=s(n+1,m−1)−sum_{k=0}^{m−1}f(m−k−1)s(n,k) for n>=0,m>=1, its equivalent forward recurrence and s(0,m)=1, and the stated recovery formula f(n)=s(1,n)−1−sum_{k<n}f(k). Also resolve the same post's f(j)=j→s(n,0)=A036765(n), and the inverse choice s(n,0)=A000041(n)→f(n)=(-1)^n A176950(n).

All displayed nonnegative indices and arbitrary integer coefficients f, including zeros and negative signs; the backward formula requires m>=1, forward requires n>=1. No monotonicity on s is imposed in the edited MO formulation. Sequence offsets zero.

[https://mathoverflow.net/questions/447317/simplification-of-summation-and-reverse-search](https://mathoverflow.net/questions/447317/simplification-of-summation-and-reverse-search)

## Result

For $f_m=m$ one has $F(u)=u/(1-u)^2$. With $W=zA=U/(1-U)$, equations (2)–(3) give

$$
W=z(1+W)(1+W^2)=z(1+W+W^2+W^3).
$$

Thus $A=1+zA+(zA)^2+(zA)^3$. The [A036765 internal record](https://oeis.org/A036765/internal) gives this exact generating equation, with coefficient at $z^0$ equal to $1$. The solution is unique by coefficient recursion. This proves the stated example for all $n\ge0$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
