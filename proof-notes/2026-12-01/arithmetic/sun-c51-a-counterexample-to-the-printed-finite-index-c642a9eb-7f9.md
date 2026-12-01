# Sun C51, a counterexample to the printed finite index

[Research question card](../../../problems/arithmetic/sun-c51-a-counterexample-to-the-printed-finite-index-c642a9eb-7f9.md)

## Original problem

Put Q(k)=20k²+8k+1, W(k)=binom(2k,k)^5/(-4096)^k. Real k>=0 sum W(k)(Q(k)H_k−6k−1) = −16 log(2)/π² and sum W(k)(5Q(k)H_{2k}−10k−1)=−32 log(2)/π². For each p>3 truncate at m=(p−1)/2; first sum ≡−p−2p²q_p(2)+p³q_p(2)²−(2/3)p⁴q_p(2)³ mod p⁵. As printed in (144), sum W(k)(5Q(k) H_k−10k−1) ≡−p−4p²q_p(2)+2p³q_p(2)² mod p⁴.

All p>3, include both k=0 and m. Printed (144) uses H_k, with H_{2k} in preceding real (142). q_p(2)=(2^(p−1)−1)/p.

[C51 (141)–(144), source read as v9 literal.](https://arxiv.org/html/2210.07238v9#S4)

## Result

the printed fourth clause (144) of Sun arXiv:2210.07238v9 C51, and the same clause (4.18) in v8, fails at the admissible prime $p=5$. This refutes the four-clause conjunction exactly as printed.

## Proof and verification

**Scope.** the printed fourth clause (144) of Sun arXiv:2210.07238v9 C51, and the same clause (4.18) in v8, fails at the admissible prime \(p=5\). This refutes the four-clause conjunction exactly as printed.

The arithmetic argument uses the \(H_k\) in the finite clause itself. In the immediately preceding real clause (142) the weight uses \(H_{2k}\). Both the author PDF and the HTML of v9 retain that distinction. Earlier v8 C4.7 has the same distinction between (4.16) and (4.18).

For \(p=5\) the prescribed cutoff is \(k=0,1,2\), and \(q_5(2)=(2^4-1)/5=3\). The three terms on the printed left side are
\[
-1,\qquad
-\frac{1}{128}\big(5\cdot29-11\big)=-\frac{67}{64},\qquad
\frac{243}{524288}\left(5\cdot97\cdot\frac32-21\right)
=\frac{343359}{1048576}.
\]
Their sum is \(-1802945/1048576\equiv430\bmod625\). All denominators are powers of two. The printed right side is
\[
-5-4\cdot25\cdot3+2\cdot125\cdot3^2=1945\equiv70\pmod{625}.
\]
The residues already differ modulo \(25\). Thus the original universal fourth clause is false.

Replacing only \(H_k\) by \(H_{2k}\) gives \(-4518735/2097152\equiv70\bmod625\) at this prime. This is a check of the possible index correction at one prime. The two real clauses, the other finite clause (143), and the modified universal (144) are outside this counterexample's scope.

- [Sun v9 §4, (141)–(144)](https://arxiv.org/html/2210.07238v9#S4), [v9 author PDF, printed p. 30](https://arxiv.org/pdf/2210.07238v9#page=30), [v8 §4, C4.7 (4.15)–(4.18)](https://arxiv.org/html/2210.07238v8#S4).
