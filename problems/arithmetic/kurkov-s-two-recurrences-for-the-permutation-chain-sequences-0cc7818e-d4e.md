# Kurkov's two recurrences for the permutation-chain sequences

**Independently checked answer**

## Original problem

With A375837 T(n,k) and a(n)=sum_k T(n,k) in A375838, prove or refute both R(n,0)=a(n) and P(n,0)=sum_{k=0}^n T(n,k)x^(n-k). Here P(0,0)=1, P(n,n)=x^n, P(n,k)=(k+1)(sum_{i=0}^{n-1}P(n-1,i)+x sum_{j=0}^{k-1}P(n-1,j)) for 0<=k<n. R is the specified x=1 recurrence with R(0,0)=R(n,n)=1.

Every n>=0 with the original base terms and every coefficient in the indeterminate x. Use the A375837 unsigned Stirling-chain definition, including T(0,0)=1, T(n,0)=0 for n>0, and T(n,1)=1 for n>=1 as displayed by the actual table.

[https://mathoverflow.net/questions/496310/recursion-for-a375838](https://mathoverflow.net/questions/496310/recursion-for-a375838)

## Result

Since the boundary rule gives $F_0=1=G_0$, uniqueness in the triangular recurrence (1) proves $P(n,0)=G_n$ for every $n$. Specialization at $x=1$ gives $P(n,k)(1)=R(n,k)$ by induction on rows, including $R(n,n)=1$. Consequently $R(n,0)=G_n(1)=a(n)$ for every $n$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
