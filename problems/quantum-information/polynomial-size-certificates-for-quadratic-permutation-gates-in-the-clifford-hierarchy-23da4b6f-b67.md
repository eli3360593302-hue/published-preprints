# Polynomial-size certificates for quadratic permutation gates in the Clifford hierarchy

**Result with limited scope**

## Original problem

For every fixed degree d≥2, find a deterministic polynomial-time algorithm on n variables with the degree≤d coordinate ANFs of a permutation π and π⁻¹ supplied, returning the least exact Clifford-hierarchy level of U_π or nonmembership.

No ancillas; Pauli phases ±1,±i; input O(n∑_{j≤d} binom(n,j)) polynomial-size coefficients.

[QIQCOP op_422d240a5f2cb7da rev1; Xu–Wang arXiv:2602.22201v1 §5 Open Problem 3 (both normal forms specialization).](https://qiqc-op.com/problem/op_422d240a5f2cb7da/)

## Result

A common Sylow 2-subgroup containing the translation group $T$ and $fTf^{-1}$ suffices for membership: the first projected commutators lie there and the lower central series of a finite 2-group terminates. The remaining diagonal phase has finite hierarchy level. This gives a constructive sufficient branch, but derivation above does not show it necessary. The local permutation enumeration and the five-bit multiplexed census are supplementary tests of this hypothesis only. They are not used in the proof. Computing one branch costs polynomial time. The universal maximization over the direction branches is the precise missing deterministic polynomial-time step at $d=2$. For $d\ge3$, substitution of the inverse after differentiation can amplify degree, so the same bounded tensor state has not been justified.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
