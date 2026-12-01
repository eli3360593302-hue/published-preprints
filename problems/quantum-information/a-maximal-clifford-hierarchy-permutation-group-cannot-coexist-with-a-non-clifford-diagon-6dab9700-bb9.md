# A maximal Clifford-hierarchy permutation group cannot coexist with a non-Clifford diagonal transversal

**Independently checked answer**

## Original problem

For a qubit stabilizer code encoding k>1 logical qubits, does there exist a transversal logical-gate group that contains both (i) a non-Clifford diagonal logical gate and (ii) a maximal permutation subgroup \tilde{\Pi}^k of the logical computational-basis permutation group \Pi^k (the 2^k by 2^k permutation matrices), where every element of \tilde{\Pi}^k belongs to some finite level of the qubit Clifford hierarchy and adjoining any P' in \Pi^k\tilde{\Pi}^k produces a group not wholly contained in the Clifford hierarchy? The baseline is that the 15-qubit Reed-Muller code, encoding one logical qubit, transversally implements X \ltimes \langle T\rangle with X={I,X}; if no such k>1 qubit stabilizer code exists, what additional constraints on transversal logical-gate groups forbid it?

Qubit stabilizer codes; transversal = product of single-qubit gates (source Section 6).

[Section 6, Applications: Transversal Gate Classification](https://arxiv.org/abs/2212.05398)

## Result

**Theorem.** Let a qubit stabilizer code with $k>1$ have a transversal non-Clifford logical operator diagonal in its logical computational basis. Every group $\Pi$ of logical computational permutations realized by transversals and contained in the Clifford hierarchy has a proper permutation supergroup contained in that hierarchy. The supergroup need not be physically realized: Definition 5.1 tests inclusion within the hierarchy itself.

All finite qubit stabilizer codes, all numbers $k>1$ of encoded qubits, all stabilizer logical Pauli frames, and all distances. Every physical transversal used here is a tensor product of single-qubit unitaries on one fixed set of physical sites. Logical permutations are computational-basis permutations, considered projectively. No common bound on the hierarchy level of the proposed supergroups is assumed in advance.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
