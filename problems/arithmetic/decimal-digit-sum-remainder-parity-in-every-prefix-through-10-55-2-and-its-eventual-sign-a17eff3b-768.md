# Decimal digit-sum remainder parity in every prefix through $10^{55}-2$, and its eventual sign

**Partial progress**

## Original problem

For each positive integer N, more of the positive integers n up to N give an even remainder than an odd remainder when dividing n by the sum of its decimal digits.

Ordinary base 10. Zero remainder is even. The bound N is arbitrary and inclusive. Conjectures 2 and 3 and the stronger asymptotic are separate author items.

[https://math.stackexchange.com/questions/5156408/a-conjecture-on-the-parity-of-remainders-when-dividing-integers-by-their-digit-s](https://math.stackexchange.com/questions/5156408/a-conjecture-on-the-parity-of-remainders-when-dividing-integers-by-their-digit-s)

## Result

For the difference $B(N)$ between the even and odd remainder counts in MSE #5156408, $B(N)>0$ for every integer $1\le N\le 10^{55}-2$. Also, with $\alpha=\log_5 2$,

$$
B(N)=\frac{7N}{27\log_{10}N}
 +O\!\left(\frac{N}{(\log_{10}N)^{1+\alpha}}\right)
\qquad(N\longrightarrow\infty).
$$

In particular there exists $N_0$ such that $B(N)>0$ for all $N\ge N_0$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
