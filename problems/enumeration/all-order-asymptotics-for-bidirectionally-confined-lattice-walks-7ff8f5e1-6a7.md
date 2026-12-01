# All-order asymptotics for bidirectionally confined lattice walks

[Read the full proof](../../proof-notes/2026-12-01/enumeration/all-order-asymptotics-for-bidirectionally-confined-lattice-walks-7ff8f5e1-6a7.md)

**Independently checked answer**

## Original problem

Determine the asymptotic expansion of C_{d,n}/(2d)^n for every fixed positive integer dimension d, where C_{d,n} counts nearest-neighbor lattice walks starting at the coordinate-wise minimum and ending at the coordinate-wise maximum.

Coordinate repetitions are weak extrema. Each of 2d steps equiprobable, d fixed as n→∞. The first one-dimensional expression of Question 6.3 is an antecedent to clarify, not a separately counted target.

[§6 Question 6.3, PDF page 22, second expression; §5 Proposition 5.3 and Theorem 5.2 fix the model.](https://yufeizhao.com/research/bidirectional_ballot.pdf#page=22)

## Result

Every fixed positive integer $d$, every fixed truncation precision, and both parities of the walk length, for the actual weak endpoint extremum event in Zhao §5. In particular,

$$
\frac{C_{d,n}}{(2d)^n}
=\left(\frac dn\right)^d
\left(1-\frac{d(5d+3)}{6n}+O_d(n^{-2})\right).
\tag{1}
$$

Equations (5) and (9) below specify all higher coefficients by finite calculations.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
