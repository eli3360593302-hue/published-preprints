# Sun C50 by the symmetric deformation of the terminating Watson row

[Research question card](../../../problems/arithmetic/sun-c50-by-the-symmetric-deformation-of-the-terminating-watson-row-2cf0a7c4-d66.md)

## Original problem

For P(k)=28k²-18k+3 and Q(k)=28k²+18k+3, sum k>=1 (-64)^k/[k^5 binom(2k,k)^4 binom(3k,k)] [P(k)(2H^(2)_(2k−1)−3H^(2)_(k−1))−2] = −31 ζ(5). For every odd prime p, k=1..p−1 sum binom(2k,k)^4 binom(3k,k)/(-64)^k [Q(k)(2H^(2)_(2k)−3H^(2)_k)+2] ≡−7p³ B_(p−3) mod p^4.

Every odd prime including p=3 with B0=1. The direct sum excludes k=0. Retain all harmonic p-poles before reduction.

[C50 (139)–(140). MO #436279 (6) only aliases the real clause.](https://arxiv.org/html/2210.07238v9#S4)

## Result

Sun arXiv:2210.07238v9 C50 (139)–(140), exact real overlap and the finite sum from $k=1$ to $p-1$ modulo $p^4$ for every odd prime $p$.

## Proof and verification

**Scope.** Sun arXiv:2210.07238v9 C50 (139)–(140), exact real overlap and the finite sum from \(k=1\) to \(p-1\) modulo \(p^4\) for every odd prime \(p\).

The real identity (139) is precisely the third equation of Corollary 4.7 of Au, arXiv:2212.02986v4. Indeed \(27^j(\tfrac13)_j(\tfrac23)_j=(3j)!/j!\) and \(4^j(\tfrac12)_j=(2j)!/j!\) make his \(a_j\) the original carrier, and his harmonic weight and right side match term for term. We prove (140).

## Symmetric rational telescope

Write \(Q(j)=28j^2+18j+3\), \(v=x^2\), and use the rising factorial. Every expression below is even in \(x\), and \([v]\) denotes its quadratic coefficient. For \(j\ge1,\ 0\le t\le j\), set
\[
L(j,t)=
\frac{(-1)^{j+t}(3j+t-2)!(\tfrac12-x)_j(\tfrac12+x)_j(\tfrac12)_{j+t-1}}
{(j-t)!(1+x)_{j-1}(1-x)_{j-1}(j+t-1)!(1-2x)_{j+t-1}(1+2x)_{j+t-1}}.
\]
Put \(L(j,t)=0\) if \(t>j\) and \(L(0,t)=0\). For \(j\ge1,\ 0\le t\le j\), let
\[
\begin{split}
M(j,t)&=j(Q(j)-4v)+(28j^2+12j+4v+1)t+(8j+2)t^2,\\
d(j,t)&=-\frac{M(j,t)(3j+t-1)(j+t-\frac12)}
{4(j^2-v)(j+t)((j+t)^2-4v)},\qquad
D(j,t)=d(j,t)L(j,t).
\end{split}
\]
Set \(D(j,t)=0\) for \(t>j\) and \(D(0,0)=-1/4\). The identity is
\[
D(j,t+1)-D(j,t)=L(j+1,t+1)-L(j,t+1). \tag{1}
\]
For \(j\ge1,\ 0\le t\le j\) the two rational ratios, for \(L(j,t+1)\) and \(L(j+1,t+1)\) divided by \(L(j,t)\), are
\[
r=-\frac{(3j+t-1)(j-t)(j+t-\frac12)}
{(j+t)((j+t)^2-4v)},\qquad
u=\frac{\prod_{i=-1}^2(3j+t+i)(j+t-\frac12)((j+\frac12)^2-v)(j+t+\frac12)}
{(j^2-v)(j+t)((j+t)^2-4v)(j+t+1)((j+t+1)^2-4v)}.
\]
The identity \(r d(j,t+1)-d(j,t)=u-r\) follows by expansion after multiplying by four times the displayed denominator of \(u\). At \(t=j\), \(r=0\) and the displayed \(u\) is the direct factorial ratio, so this also proves (1) where the support ends. At \(t>j\) it is zero. At \(j=t=0\), direct substitution gives \(L(1,1)=(1/4-v)/(1-4v)=1/4\), proving (1), and at \(j=0,t>0\) both sides vanish.

At \(t=0\) and \(j\ge1\) the expression is
\[
D(j,0)=-\frac{(-1)^j(3j)!(\tfrac12-x)_j(\tfrac12+x)_j(\tfrac12)_j}
{12(j!)^2(1+x)_j(1-x)_j(1-2x)_j(1+2x)_j}(Q(j)-4v).
\]
The relative product coefficient is \(-\sum_{r=0}^{j-1}(r+1/2)^{-2}+5H_j^{(2)}=-2(2H_{2j}^{(2)}-3H_j^{(2)})\). Therefore \(6[v]D(j,0)\) is exactly the original finite summand. The separate \(j=0\) boundary has coefficient zero, as required for the original cutoff. Telescoping (1) over \(0\le j,t<p\) gives
\[
\text{left side of (140)}=6[v]\sum_{j=0}^{p-1}D(j,0)
=-6[v]\sum_{t=1}^p L(p,t). \tag{2}
\]

## Watson comparison

Let \(p>3\), \(m=(p-1)/2\), \(B=B_{p-3}\), and \(L_0(v)=L(p,1)\). Use the terminating Watson sum with numerator \(1-p,3p,p+1/2\), denominator \(p+1,2p+1\). If \(W_k\) is its \(k\)-th term including \(1/k!\), then
\[
W=\sum_{k=0}^{p-1}W_k=\left(\frac{(\tfrac12)_m}{(p+1)_m}\right)^2.
\]
This is exactly the zero-parameter Watson row in #27217 v4545. The product defining \(L\) gives the exact comparison
\[
\sum_{t=1}^p L(p,t)=L_0(v)\sum_{k=0}^{p-1}W_k J_k(v),
\qquad
J_k(v)=\frac{k!(2p+1)_k}{(p+1-2x)_k(p+1+2x)_k}.
\]
The denominator factors at \(v=0\) are units, \(J_k(0)\equiv1\bmod p^2\), and \([v]J_k(v)\equiv4H_k^{(2)}\bmod p\). We use the more precise \(J_k(0)\) assertion to control the coefficient of \(L_0\). Also \(p\mid W_k\) for \(k>0\), \(p^2\mid W_k\) for \(k>m\), and \(W_k/p\equiv 3\binom{2k}k/(4^k k)\bmod p\) for \(1\le k\le m\). These follow from the factors \(3p\) and, in the upper range, \(3p/2\) in its numerator.

The relative quadratic coefficient of \(L_0\) has an exact pole cancellation:
\[
\frac{[v]L_0(v)}{L_0(0)}=-4H_{2p}^{(2)}+5H_p^{(2)}+H_{p-1}^{(2)}
=2H_{p-1}^{(2)}-4\sum_{j=1}^{p-1}\frac{1}{(p+j)^2}
\equiv-\frac43 p B\pmod {p^2}.
\]
Indeed the removed poles contribute \(-4(1+1/4)+5=0\) in units of \(1/p^2\). For the last step use \(H_{p-1}^{(2)}\equiv 2pB/3\bmod p^2\) and \(H_{p-1}^{(3)}\equiv0\bmod p\). Moreover \(L_0(0)/p^2\equiv1/4\) by the exact expression \(L_0(0)=p^2\binom{3p}p\binom{2p}p^4/(3\cdot2^{6p})\), and \(W\equiv1\bmod p\) by its terminating product. Hence the contribution \([v]L_0(v)\sum W_k J_k(0)\) is \(-p^3B/3\bmod p^4\).

The shape change contributes \(4L_0(0)\sum_{k=1}^{p-1}W_kH_k^{(2)}\bmod p^4\). As in #27217, the needed half sum is
\[
\sum_{k=1}^m(-1)^k\binom mk\frac{H_k^{(2)}}k
=-\sum_{k=1}^m\frac{H_k}{k^2}\equiv\frac B2\pmod p.
\]
For the equality, take the difference at \(m\) and \(m-1\) and use the binomial transform \(\sum_{k=1}^m(-1)^k\binom mk H_k^{(2)}=-H_m/m\). For the congruence, the full ordered sum \(H_{p-1}(1,2)=B\bmod p\) splits into \(H_m(1,2)-H_m(2,1)\), since \(H_m^{(2)}=0\bmod p\). The stuffle relation gives \(H_m(1,2)+H_m(2,1)=-H_m^{(3)}=2B\bmod p\), with the last evaluation by Faulhaber and Bernoulli duplication. Thus the upper-tail valuations and the lower-range \(W_k/p\) give the shape-change coefficient \(3p^3B/2\bmod p^4\). Adding the two contributions and using (2) gives \(-6(-1/3+3/2)p^3B=-7p^3B\).

For \(p=3\) the original two-term sum is \(-1271025/2048\equiv54\bmod81\), equal to \(-7\cdot27 B_0\bmod81\). This completes the original all-odd-prime scope.

## Sources and reuse

- [Sun C50 (139)–(140)](https://arxiv.org/html/2210.07238v9#S4) and [Au Corollary 4.7](https://arxiv.org/html/2212.02986v4#S4). The [earlier MathOverflow equation (6)](https://mathoverflow.net/questions/436279/new-series-for-zeta5-involving-second-order-harmonic-numbers) repeats the real question.
- [Feng–Hou, Theorem 1.2(5)](https://arxiv.org/pdf/2506.19221#page=11) is the unweighted modulo \(p^2\) antecedent. [Tauraso, preliminary harmonic evaluations](https://arxiv.org/pdf/0906.5150#page=2) and [the harmonic binomial transform](https://cs.uwaterloo.ca/journals/JIS/VOL19/Tauraso/taur31.pdf#page=5) are inherited.
- #27217 v4545 supplies the endpoint geometry, the same Watson comparison at zero, and the same weighted half sum. Here the deformation is symmetric, the \(j=0\) edge has no quadratic coefficient, the derivative's \(p^{-2}\) poles cancel, and the paid discrepancy returns the coefficient \(3/2\) at order \(p^3\).
- Exact original finite residues were checked at all primes from 3 through 113. The independent rational comparison of the two contributions was also checked at all primes from 5 through 37.
