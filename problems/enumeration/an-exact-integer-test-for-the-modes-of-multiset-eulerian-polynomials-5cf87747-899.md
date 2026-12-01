# An exact integer test for the modes of multiset Eulerian polynomials

**Independently checked answer**

## Original problem

Characterize the exact mode location of the multiset Eulerian polynomial for every profile, including whether both adjacent positions tie, in terms of the profile. Determine whether total size and the first two power sums suffice; ideally give a local criterion without constructing the full coefficient sequence.

All finite multiplicity vectors m with nonnegative coordinates and positive sum N; original polynomial records strict descents with terminal 0, so index is one plus the interior-ascent/descent count. Handle zeros, singleton alphabet and ties.

[Ma–Qi–Yeh–Yeh, Commuting Eulerian operators, Discrete Appl. Math. 342 (2024) 355–361, p.356 Problem 2.](https://doi.org/10.1016/j.dam.2023.09.014)

## Result

For positive multiplicities $m_i$ put $N=\sum_i m_i$, $Q=\sum_i m_i^2$ and $b=\lfloor(N^2-Q)/(2N)\rfloor$. Count descents with the terminal descent to zero included, as in the source. If $(N^2-Q)/(2N)$ is integral, the only mode is $b+1$. Otherwise put $q=b+1$ and compute

$$
D=\sum_{u=0}^q(-1)^{q-u}\binom{N+2}{q-u}\prod_i\binom{u+m_i}{m_i}.
$$

The mode is $b+1$ for $D<0$, $b+2$ for $D>0$, and both for $D=0$. This test uses the multiplicities alone and includes all ties. The empty profile has mode 1 in the source convention.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
