# Sun Conjecture 58 by two squared dual Dougall shifts

**Independently checked answer**

## Original problem

W(k)=binom(2k,k)^4 binom(4k,2k)/65536^k, P(k)=120k²+34k+3. g=W(k)[P(k)(23 H^(2)_{2k}−7 H^(2)_k)+24]. Infinite sum k≥1 equals 16/3. Full k=1..p−1 is (161/2) p³ B_{p−3} mod p⁴ for every odd p. Half k=1..(p−1)/2 is −23p H_{p−1} mod p⁵ for each odd p≠5.

Both finite branches include p=3; only half branch excludes p=5.

[Sun v9 Conjecture 58, (163)–(165)](https://arxiv.org/html/2210.07238v9#S4)

## Result

For $s=-1/2,+1/2$ the two values of $16P_s/s^2$ are $36,-60$. Therefore (11) summed over the two nodes and over $j$ gives

$$
K(0)R(0)\equiv p^2\left[-24H_m^{(2)}+
     p\sum_{j=1}^m\frac{-96H_m-96L_j+120/j}{j^2}\right]\equiv 40p^3B\pmod{p^4}.
$$

In the last step $L_j\equiv H_j-H_m-2O_j-1/(4j)$ by partial fractions and reflection, and (4) gives the weighted coefficient $96B$ while the $-24H_m^{(2)}$ term contributes $-56pB$. Multiplying by the prefactor $-u/4$ at zero, the noncentral contribution to $Z_{p-1}=t_{p-1}(0)$ is $-5p^5B/2$. Consequently

$$
Z_{p-1}\equiv3p^2+\tfrac72p^5B,\qquad
 Z_{p-1}-Z_m\equiv\tfrac{19}{6}p^5B\pmod{p^6}.
\tag{12}
$$

This applies to the original full sum because for every $m<n\le p-1$, the factor $\binom{2n}{n}^4$ gives $w_n\in p^4\mathbb Z_p$. There is exactly one nonunit summand $1/p^2$ in $H_{2n}^{(2)}$, and $H_n^{(2)}$ is integral at $p$. Thus the full sum minus the half sum is $23(Z_{p-1}-Z_m)/p^2\bmod p^4$. From (4)–(5), $H_{p-1}\equiv-p^2 B/3\bmod p^3$, so the half sum is $(23/3)p^3B\bmod p^4$. Adding $23\cdot19p^3B/6$ gives $161p^3B/2\bmod p^4$, which is (164) for $p>5$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
