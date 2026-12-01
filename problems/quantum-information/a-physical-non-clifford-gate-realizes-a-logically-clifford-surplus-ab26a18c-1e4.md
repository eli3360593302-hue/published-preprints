# A physical non-Clifford gate realizes a logically Clifford surplus

**Independently checked answer**

## Original problem

Can one produce a stabilizer quantum code in some prime dimension, k≥2 and nontrivial error detection, and a logical Clifford action realizable by a gadget once non-Clifford physical gates are allowed, but unavailable to all Clifford physical gadgets in the same original architecture on that code?

Use one of the source's fixed physical partition or local-plus-permutation architectures without enlarging the comparison architecture. Both implementations act on one and the same stabilizer code in the same frame, with the same block size and no auxiliary logical input or code switching. The original asks existence of an extra Clifford action, not existence of the full logical Clifford group.

[Zhan–Ye–Deng 2611.29430v1 Discussion last sentence, arXiv HTML line 138 / p.5, using the gadget definitions preceding Theorems 1–2](https://arxiv.org/html/2611.29430v1)

## Result

A physical non-Clifford gate realizes a logically Clifford surplus.

**Answer to Zhan–Ye–Deng, Discussion question 3.** On one binary CSS $[[36,6,2]]$ code, a product of single-qubit $T$-powers realizes the logical Clifford $\mathrm{CZ}_{12}\mathrm{CZ}_{34}\mathrm{CZ}_{56}$. No product of single-qubit physical Cliffords realizes that logical gate on the code, even with any permutation of the physical sites. Both comparisons use the identical code and logical Pauli frame.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
