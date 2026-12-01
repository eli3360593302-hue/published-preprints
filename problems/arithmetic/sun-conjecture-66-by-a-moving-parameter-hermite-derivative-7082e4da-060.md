# Sun Conjecture 66 by a moving-parameter Hermite derivative

**Independently checked answer**

## Original problem

w(k)=binom(2k,k)^7/2^(20k), P(k)=168k³+76k²+14k+1, g=w(k)[7P(k)(H_{2k}−H_k)+252k²+76k+7]. Infinite k≥0 equals 320 log(2)/π³. For every prime p>5 half k=0..(p−1)/2 equals Legendre(−1,p)(7p²+10p³q−5p⁴q²+10p⁵q³/3−5p⁶q⁴/2) mod p⁷; q=q_p(2).

Original half endpoint m, p>5, all signs and p^7.

[Sun v9 Conjecture 66, (181)–(182)](https://arxiv.org/html/2210.07238v9#S4)

## Result

Both original equations, with the finite modulus $p^7$, the half endpoint, and both signs for every $p>5$. Au's Example V explicitly contains the real identity. The arithmetic proof uses the same central quadruple node as #27326. A moving differential operator preserves fourth-order vanishing of the tail at this node. A separate reduction modulo $p$ shows that the noncentral part cannot contribute at the target precision. The Lean proof of the unweighted Gourevitch series does not include this finite clause.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
