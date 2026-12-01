# Hardin A257017: exact four-parity decomposition and the two native recurrences

**Independently checked answer**

## Original problem

Prove or disprove the order 9 and order 27 formulas at all native indices and produce an exact enumeration of the mother. Treat linked k=1,2 predictions as one whole original.

Height n+2, width k+2, fixed numerical entries 0,1,2. In every 3×3 subblock the main diagonal sum must differ from antidiagonal sum. n,k>=1.

[Native column k=1,2, signed vectors A257014 and A257015, table k=3 A257016](https://oeis.org/A257017)

## Result

For the first scalar count, take the tensor product of the two dimension-3 row-mass vectors. Completing each successive original row advances one tensor factor by $M$, according to the alternating row parity, and multiplies by 3 for its free singleton column. Include two phase coordinates, giving a single one-step carrier of dimension 18. For the second scalar count use two copies of the factors for each parity. Advance both copies of the active parity by $M\otimes M$, with two phases, giving dimension $2\cdot3^4=162$. Start at height 3 with the appropriate tensor masses. Reading all coordinates gives exactly the computed coefficients for every $n\ge1$. A finite block of zero residuals of length 18 or 162 occurring after all lags are fully defined thus propagates for all later indices by Cayley–Hamilton.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
