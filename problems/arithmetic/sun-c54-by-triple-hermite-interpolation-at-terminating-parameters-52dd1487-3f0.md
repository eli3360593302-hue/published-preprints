# Sun C54 by triple Hermite interpolation at terminating parameters

**Independently checked answer**

## Original problem

Let W(k)=binom(2k,k)^5/(-2^20)^k, P(k)=820k²+180k+13, T(k)=W(k)[P(k)(11 H_{2k}^{(2)}−3 H_k^{(2)})+43]. Then sum k=1..infinity equals −1/3. For each p>3, sum k=1..p−1 ≡−(77/6)p³B_{p−3} mod p⁴. For each p>5, sum k=1..(p−1)/2 ≡−(11/4)pH_{p−1} mod p⁵.

The full p>3 and half p>5 ranges differ. Both finite sums start at k=1.

[Conjecture 54 (150)–(152)](https://arxiv.org/html/2210.07238v9#S4)

## Result

For (r=0,ldots,N), put (a_r=(r+h)^2). When (n>r) the numerator in (1) vanishes to order three at (a_r), while its denominator is a product of factors with integer-square nodes. By (2), (S_N(y)) at (a_r) has Taylor data
[
 S_N(y)=-64(y-a_r)-16(y-a_r)^2/a_r+O((y-a_r)^3).
	ag{3}
]
This follows from (cot(pi(r+h+delta))=-pidelta+O(delta^3)) and (y-a_r=2(r+h)delta+delta^2). Normal convergence justifies the differentiation of the omitted tail.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
