# Sun C37: two Gauss directions and finite Hermite interpolation

**Independently checked answer**

## Original problem

For A_k=(42k+5)*binom(2k,k)^3/4096^k and J_k=H_{2k}^{(2)}-(25/92)H_k^{(2)}, (107) sum k>=0 A_k J_k=2π/69, (108) p>3,p≠23, sum k=0..(p−1)/2 A_k J_k ≡ (−1/p)*(3/20)*(p^4 B_(p−5)−5H_(p−1)) mod p^5, (109) following 'Also', sum k=0..p−1 A_k J_k ≡ −p E_(p−3) mod p² under the p>3 paragraph.

p>3 with p=23 explicitly excluded in (108); the 'Also' sentence of (109) follows, with no repeated exclusion. Preserve both scope readings if needed. Bernoulli and Euler in the source conventions.

[arXiv:2210.07238v9 p.25 C37 (107)-(109).](https://arxiv.org/pdf/2210.07238v9#page=25)

## Result

The infinite sum of $G(n,0)$ is

$$
\frac{\Gamma(1+u_0)\Gamma(C)}{\Gamma(C-A)\Gamma(C-B)}.
\tag{1}
$$

Indeed begin with real $A,B$ close to $1/2$, $C$ close to $1$, with $u_0>0$, and sum the WZ relation in $n$. For fixed $k$ the summands have an exponential $64^{-n}$ times at most a polynomial factor in $n$. To take $k\to\infty$ after summing, for $n\ge1$ the product $L(n,k)/L(n,0)$ is bounded by $(n+A)(n+B)/((n+A+k)(n+B+k))$ by comparing each lower parameter to its corresponding upper parameter plus $1$. The bracket of $G$ is $O(n+k+1)$ there. This proves the fixed-$n$ limit is zero and bounds the terms by $O((n+1)L(n,0))$, independently of $k$. For $n=0$, the limit is zero by the gamma ratio $L(0,k)=O(k^{-1-u_0})$ and the bracket $O(k+1)$. The remaining sum is $u_0\,{}_2F_1(A,B;C;1)$, giving (1) by Gauss. The identity continues analytically to the two parameter lines below away from their poles. On compact subsets off the poles the $k=0$ series converges locally uniformly by the gamma-ratio bound $O(64^{-n}n^K)$, with $K$ depending on the compact set. The bound persists at terminating parameters by the entire reciprocal Gamma factors. In particular the sum is analytic near every nonnegative half-integer on either line.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
