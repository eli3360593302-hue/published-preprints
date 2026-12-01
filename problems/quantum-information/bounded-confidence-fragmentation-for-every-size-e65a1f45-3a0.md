# Bounded-confidence fragmentation for every size

**Result with limited scope**

## Original problem

For the synchronous 1-D HK model with confidence ε and connected initial confidence graph G(0), let S(n) be the maximum, over n-agent processes, of the number of connected components of the frozen influence graph. Does S(n)/n → 1/2?

Synchronous updates, closed neighbourhoods |x_j−x_i|≤ε, real opinions.

[Section 5, Conjecture 2](https://arxiv.org/abs/2512.18016v2)

## Result

Suppose the periodic process at one finite time T has c > 0 consecutive gaps strictly larger than 1 per period, with all updates synchronous and ties counted on the confidence ball. Select a finite prefix of n ordered agents and retain only gaps whose two adjacent indices are in the exact interior at time T; only O(1) periods are lost as n→∞. Each gap keeps those ordered indices in the finite truncation and is permanent. The finite system therefore gives S(n) ≥ (c/p)n−O(1) for all large n. In particular a single strict periodic witness c > p/2 would refute Conjecture 2 in the original finite initial model for all large n. The argument requires exact gap verification and does not require the periodic process itself to be frozen.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
