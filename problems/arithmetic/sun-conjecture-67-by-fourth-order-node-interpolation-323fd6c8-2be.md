# Sun Conjecture 67 by fourth-order node interpolation

**Independently checked answer**

## Original problem

W(k)=binom(2k,k)^7/2^(20k), P(k)=168k³+76k²+14k+1. g=W(k)[P(k)(16 H^(2)_{2k}−5H^(2)_k)+8(6k+1)]. Infinite sum k≥0 is 80/(3π); for every prime p>5 half sum k=0..(p−1)/2 is (−1/p)8p mod p^6.

Zero term included in both branches, all p>5, Legendre sign; neither p3 nor p5 required.

[Sun v9 Conjecture 67, (183)–(184)](https://arxiv.org/html/2210.07238v9#S4)

## Result

Both original equations, including every prime $p>5$ in the half truncation and both Legendre signs. The real equation is explicitly proved by Au in Example V of arXiv:2602.08721v4. The arithmetic proof here uses the same rational interpolation return as #27316, with four matching Taylor coefficients at each node. The unweighted Gourevitch identity, including its independent Lean formalization, is a different statement.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
