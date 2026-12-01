# A binary $2\times3$ uptorus and bounded exclusions for $3\times3$

**Partial progress**

## Original problem

For which of the explicitly unresolved binary target sizes 2×3 and 3×3 does a nontrivial universal partial torus exist?

Binary alphabet, two independent cyclic axes and at least one wildcard; every ordinary target rectangle is matched exactly once over all torus starting points. Ambient sizes can be arbitrary, with the strict width/height lower bounds forced by Lemma 2.5.

[https://link.springer.com/article/10.1007/s10623-025-01609-9#Sec5, §5 immediately below Remark 5.1; definitions in §2.](https://link.springer.com/article/10.1007/s10623-025-01609-9#Sec5)

## Result

For a remaining mask, each two distinct $3\times3$ windows have disjoint completions if and only if some common literal position has opposite bits. This gives a disjunction of XORs of pairs of literal ambient cells. An empty disjunction rejects the mask. All disjunctions must hold. The checker fixes the first nonstar bit to 0 by alphabet complement. It then propagates a final unresolved XOR if one endpoint is already assigned, rejects an empty disjunction, and otherwise branches on both values of a still-unassigned endpoint of a shortest unresolved disjunction. This terminates since each propagation or branch assigns a previously unset bit. A leaf may assign any remaining bits once all disjunctions have a satisfied term. With the exact total volume, pairwise disjointness is equivalent to covering every target exactly once.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
