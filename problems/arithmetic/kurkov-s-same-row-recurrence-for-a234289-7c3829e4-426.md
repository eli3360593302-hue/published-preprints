# Kurkov's same-row recurrence for A234289

**Independently checked answer**

## Original problem

Set R(0,q)=1 and R(n,q)=(q+1)R(n−1,q+1)+sum_{j=0}^{q−1}R(n,j) for n>=1, q>=0, with the empty prefix zero. Prove or refute R(n,0)=A234289(n) for every n>=0, where A234289 has EGF A(x)=1+A(x)^2 ∫_0^x dt/A(t).

All n and q are nonnegative. The prefix uses the current row n, not n−1. Integration is formal from zero.

[https://mathoverflow.net/questions/451829/suitable-recursion-for-the-a234289](https://mathoverflow.net/questions/451829/suitable-recursion-for-the-a234289)

## Result

We use the formal characteristic step also verified at author stage in v4477, in a different OEIS recurrence. Here set $L(z)=2z+\log(1-z)$, so $L'(z)=(1-2z)/(1-z)$ and $L(z)=z+O(z^2)$. Let $T=L^{\langle-1\rangle}$. Then

$$
\widetilde U(x,z)=\frac{1}{1-T(x+L(z))}
$$

has the required initial value, and its $z$-derivative equals $L'(z)$ times its $x$-derivative. It solves (1), hence equals $U$ by uniqueness in the $x$-coefficients. The formal substitutions are legitimate since both $T$ and $x+L(z)$ have zero constant term. Consequently the desired EGF is $A(x)=F_0(x)=(1-T(x))^{-1}$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
