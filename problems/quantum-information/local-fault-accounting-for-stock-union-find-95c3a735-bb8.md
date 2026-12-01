# local fault accounting for stock union–find

**Result with limited scope**

## Original problem

For the unweighted union-find circuit decoder fixed in v2, either give constants p0,c>0 such that p_L(d,p)≤(p/p0)^{c d} for all sufficiently large d, all 0<p<p0 and all admissible circuit local-stochastic Pauli laws, or disprove this uniform linear effective-distance scaling.

Same Appendix S1 rotated [[d²,1,d]] memory window with d extraction rounds, offline stock UF growth and peeling; physical local-stochastic condition Pr(F⊇S)≤p^{|S|}. No change to weighted or hybrid decoder.

[Yoshida–Lake–Yamasaki v2 immediately after Eq. (1) and end of numerical comparison](https://arxiv.org/html/2602.20238v2)

## Result

There is a direct intrinsic bound that also avoids assuming an approximation ratio of the actual peeling correction. At a growth stage an odd non-boundary UF cluster has odd cut in $N$, so it has an incident $N$-edge to the complement. Such an edge cannot be fully grown. Charge that stage to one such edge. With ideal continuous growth, charge half-edge length while it is being filled; total growth time over all odd-cluster lifetimes in the final $K$ is at most $|N_K|$, since elementary edge capacities are unit and every witness edge already lies in $K$. With simultaneous indivisible half-steps, at most three half-step charges can be made to one unit edge, because it is not charged after it becomes fully grown and there can be coincident charges on its last half. This gives total boundary expansion time at most $3|N_K|/2$ even with that tie convention.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
