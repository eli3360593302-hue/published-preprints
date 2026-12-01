# Which Lindblad generators give PQ-channel semigroups?

[Read the full proof](../../proof-notes/2026-12-01/open-systems/which-lindblad-generators-give-pq-channel-semigroups-57652bcf-6f1.md)

**Independently checked answer**

## Original problem

Characterize the given finite-dimensional Hamiltonians H and jump operators L_i for which the autonomous master equation (6.3) yields channels described by permutations of diagonal Kraus operators (with formal PQ matrix-block meaning in §3 treated precisely as a distinct reading).

Any finite dimension, fixed coordinate basis, any Hermitian H and finite collection of jump matrices in (6.3), allowed equivalent GKSL representations of the same generator, and all t≥0.

[v4 §6 immediately following Eq. (6.3), with formal §3 PQ definition and following prose](https://arxiv.org/pdf/1402.0483v4#page=16)

## Result

* For formal PQ at every $t\ge0$, the necessary and sufficient condition is $[\mathcal L,\Delta]=0$. In the given data this is exactly $\mathcal L(E_{ij})_{kl}=0$ whenever exactly one of $i=j,\ k=l$ holds.
* For permuted-diagonal Kraus operators at every $t\ge0$, a necessary and sufficient condition is that the generator admit a representation (1) with a diagonal Hamiltonian and with every jump a product $P_\pi D$. An equivalent finite semidefinite feasibility test on the original data is (2) below together with $[\mathcal L,\Delta]=0$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
