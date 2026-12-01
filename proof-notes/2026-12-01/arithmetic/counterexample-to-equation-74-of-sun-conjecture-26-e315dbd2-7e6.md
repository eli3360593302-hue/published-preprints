# Counterexample to equation (74) of Sun Conjecture 26

[Research question card](../../../problems/arithmetic/counterexample-to-equation-74-of-sun-conjecture-26-e315dbd2-7e6.md)

## Original problem

Let H_m=sum_{j=1}^m 1/j and H_0=0, W_k=binom(2k,k)^2 binom(3k,k)/64^k. Prove (71) sum k>=1 [(11k−3)(2H_(2k−1)+H_(k−1))−4]/(64 k^3 W_k)=7 zeta(3)/2 and (72) sum k>=1 [(11k−3)(3H_(3k−1)−6H_(k−1))−7]/(64 k^3 W_k)=6 pi^2 log2−21 zeta(3)/8. For every odd prime p, prove (73) sum k=1..p−1 W_k[(11k+3)(2H_(2k)+H_k)+4] ≡ 21 p³ B_(p−3) mod p⁴ and (74) sum k=1..p−1 W_k[(11k+3)(3H_(3k)−6H_k)+7] ≡18p q_p(2)+9p² q_p(2)² mod p³.

Real k≥1, both finite branches all odd primes (including 3); H denominators handled rationally rather than deleting multiples of p.

[arXiv:2210.07238v9 PDF p.18, Conjecture 26 equations (71)–(74), originally numbered 3.9.](https://arxiv.org/pdf/2210.07238v9#page=18)

## Result

Equation (74) of Sun, arXiv:2210.07238v9, Conjecture 26, is false for the admissible prime $p=5$. This refutes the conjunction (71)–(74). The three other clauses remain open here.

## Proof and verification

**Scope.** Equation (74) of Sun, arXiv:2210.07238v9, Conjecture 26, is false for the admissible prime \(p=5\). This refutes the conjunction (71)–(74). The three other clauses remain open here.

For \(H_m=\sum_{j=1}^m1/j\), write \(T_k=64^{-k}\binom{2k}k^2\binom{3k}k\big((11k+3)(3H_{3k}-6H_k)+7\big)\). The original equation (74) claims
\[
 \sum_{k=1}^{p-1}T_k\equiv18p q_p(2)+9p^2q_p(2)^2\pmod{p^3},
 \qquad q_p(2)=(2^{p-1}-1)/p
\]
for every odd prime \(p\). At \(p=5\) the four summands can be calculated in \(\mathbb Q\) before reduction, so that even the harmonic terms with a denominator divisible by five are included.

| \(k\) | \(64^{-k}\binom{2k}k^2\binom{3k}k\) | \((11k+3)(3H_{3k}-6H_k)+7\) | \(T_k\) | \(T_k\bmod125\) |
|---:|---:|---:|---:|---:|
| 1 | 3/16 | 0 | 0 | 0 |
| 2 | 135/1024 | −137/4 | −18495/4096 | 30 |
| 3 | 525/4096 | −5843/70 | −87645/8192 | 65 |
| 4 | 606375/4194304 | −1320833/9240 | −693437325/33554432 | 25 |

All simplified denominators in the summands are powers of two and invertible modulo 125. The sum is \(-1203942285/33554432\equiv120\pmod{125}\). The Fermat quotient is \(q_5(2)=3\), so the right side is \(270+2025=2295\equiv45\pmod{125}\). The two residues differ by 75 and the original congruence fails.

The computation also indicates a possible sign correction. At \(p=5\) changing the plus to a minus yields 120. No all-prime version of that change is used in this counterexample.
