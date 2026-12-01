# A nonexponential reset clock can beat every Poisson rate in finite-time area exploration

[Read the full proof](../../proof-notes/2026-12-01/open-systems/a-nonexponential-reset-clock-can-beat-every-poisson-rate-in-finite-time-area-exploration-c4b431d5-795.md)

**Independently checked answer**

## Original problem

Can a non-exponential waiting-time strategy strictly improve the expected visited area of the same active-particle search, observed until true outer first exit or a finite cutoff? Give a rigorous witness at equal mean and compare against the optimized Poisson family.

Planar disk ABP with strictly positive translational and rotational diffusivities and positive speed. Independent iid waits and independent uniform heading resets to disk center. Actual trajectory footprint coverage, same arena and same fixed finite cutoff for both clocks. No extra feedback or reset state control.

[PRL 137 057102, published End Matter, Temporal cutoff and non-Poissonian strategies, second paragraph and Figure 6(b); model (1), actual outer stop and fixed cutoff.](https://user.thphy.uni-duesseldorf.de/hlowen/doc/op/op0549.pdf)

## Result

For every footprint radius $a>0$, arena radius $R\ge4a$, and speed $v>0$, there are strictly positive translational and angular diffusivities, one finite deterministic observation cutoff, and a gamma renewal clock that strictly beats *every* Poisson reset rate in expected area. The same parameters work for the circular continuum footprint and for the paper's rounded spatial grid $\delta=0.4a$. Uniform waits on a specified interval also give the comparison. All clocks reset to the disk center, redraw their headings independently and uniformly, and stop at true first exit or the common cutoff. The theorem settles the existential question, including at the same mean. It does not select an optimal renewal law or predict a benefit at every set of physical parameters.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
