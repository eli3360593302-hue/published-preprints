# Sun C29: Bauer parameter and exact three-block reduction

**Partial progress**

## Original problem

For each of the four binomial weights B_k in (78)–(81), set Hstar_k successively to 6(H_(2k)−H_k), 3H_(3k)+2H_(2k)−5H_k, 4(H_(4k)−H_k), 3(2H_(6k)−H_(3k)−H_k). For every a,b,m integer with am≠0, c nonzero rational and d positive squarefree such that sum k>=0 B_k(ak+b)/m^k=c√d/pi, prove sum k>=0 B_k[(ak+b)Hstar_k+a]/m^k=(c√d/pi)log|m|; and for each odd prime p∤dm, the same weighted sum over k=0..p−1 is ≡ (−d/p)[a+b(m^(p−1)−1)] mod p².

All a,b,m ∈ Z, am≠0, c∈Q nonzero, d squarefree positive. Exact real antecedent; odd primes p∤dm, k starts at zero.

[arXiv:2210.07238v9 pp.19–20, General Conjecture 29 (82)–(89), antecedents (78)–(81).](https://arxiv.org/pdf/2210.07238v9#page=19)

## Result

Write $M=m^{p-1}$, $\chi=(-d/p)$ and $D_\nu=T_{\nu p}-\chi pT_\nu$ for $\nu=0,1,2,3$. The quadratic term cancels in the numerator $4S_p(p)-S_p(2p)-3S_p(0)\equiv2pS'_p(0)\pmod{p^3}$. Inserting the block identity and $W_j/W_{jp}\equiv M^j\pmod{p^2}$ gives

$$
2p\left(S_p'(0)-\chi[a+b(M-1)]\right)
 \equiv -3 D_1+\frac{4(D_2-D_1)}{W_p}
                -\frac{D_3-D_2}{W_{2p}}\pmod {p^3}.        \tag{2}
$$

Here $4(a+b)M-(2a+b)M^2-3b\equiv2a+2b(M-1)\pmod{p^2}$. Thus the vanishing of the exhibited single combination is equivalent to the original congruence at $p\ge13$. In particular the three individual congruences $D_\nu\equiv0\pmod{p^3}$ suffice. The general vanishing of the combination remains to prove. For $p=3,5,7,11$ this reduction is limited by the unit conditions, while the companion replay includes every such legal prime in the table.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
