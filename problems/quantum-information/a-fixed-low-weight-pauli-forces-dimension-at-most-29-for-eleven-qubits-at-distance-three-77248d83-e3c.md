# A fixed low-weight Pauli forces dimension at most 29 for eleven qubits at distance three

**Result with limited scope**

## Original problem

Does a rank-33 projector P on (C²)^{⊗11} exist with PEP=(Tr(PE)/33)P for all Paulis of weight 1–2 (exact single-error correction, arbitrary complex subspace)?

Arbitrary (non-stabilizer, degenerate allowed) codes; no entanglement assistance. Known: K=32 from [[11,5,3]]; rational SDP upper bound 42; pure-code bound 41.

[QIQCOP record; AMH26 Table 1 (n=11, d=3)](https://qiqc-op.com/problem/op_0ace432292929e70/)

## Result

For a CWS code in graph standard form, a Pauli maps each graph-basis codeword to another by a fixed label translation, up to phase. If the translation is nonzero, scalar compression forces zero diagonal and zero compressed operator. If the translation is zero, the Pauli is diagonal with entries of sign $\pm1$, and scalar compression forces one common sign. This proves the claimed elimination of all degenerate CWS codes, using the original operator definition of degeneracy. For arbitrary codes scalar compressions in $(-1,1)$ can coexist with degeneracy in the statistical sense and are outside this exclusion.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
