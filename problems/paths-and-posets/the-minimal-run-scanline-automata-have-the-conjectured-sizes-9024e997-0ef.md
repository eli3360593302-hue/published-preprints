# The minimal run-scanline automata have the conjectured sizes

**Independently checked answer**

## Original problem

For each k≥1, let b_k be the number of states in the minimal deterministic complete automaton recognizing the nonempty run scanline words over [k] which, for each adjacent pair j,j+1, contain both orders j before j+1 and j+1 before j as subsequences. Prove b_k=3 b_{k−1}−b_{k−2}−b_{k−3}, k≥4, b_1=2,b_2=6,b_3=16, equivalently A293004(k+1).

Scattered ordered pairs, no adjacency-in-word requirement. The full reachable/minimal recognition state space, rather than the unminimized L,C automaton of Theorem 7. For k=1 nonempty words are mandatory, as in source b1=2. No empty word ambiguities for k≥2.

[Asinowski–Banderier–Hackl, DMTCS 22:2, printed p.10, Remark after Theorem 7; Theorem 6 defines A_k. Earlier same claim Asinowski–Banderier–Billey–Hackl–Linusson, Eurocomb 2019 p.6. OEIS A293004 via a(k+1).](https://dmtcs.episciences.org/7411/pdf#page=10)

## Result

For every $k\ge1$, the minimal complete deterministic automaton of Asinowski–Banderier–Hackl's original pop-stacked run-scanline language has state-count generating function

$$
\sum_{k\ge1} b_k z^k=\frac{2z}{(1-z)(1-2z-z^2)}.
$$

Thus $b_1=2,b_2=6,b_3=16$, $b_k=3b_{k-1}-b_{k-2}-b_{k-3}$ for $k\ge4$, and $b_k=\mathrm{A293004}(k+1)$ with the offset used by OEIS. This answers the [Remark after Theorem 7 in DMTCS](https://dmtcs.episciences.org/7411/pdf#page=10) and the equivalent [2019 Remark after Theorem 5](https://lipn.fr/~banderier/Papers/popstack.pdf#page=6). The classification below also works for the analogous ordered-subsequence language on any finite tree.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
