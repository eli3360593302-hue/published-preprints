# Exact support classification for Lu–Brown single-qubit transversal CCZ

**Independently checked answer**

## Original problem

Characterize which projective subspace-complement supports of Cor.2.4, with n=2^{p+q}-2^p≥48, admit a completion to a three-logical-qubit CSS code with a single-qubit T/T†-only transversal logical CCZ exactly as in Definition 3.4.

Keep the specific given X-stabilizer support and code, uncorrected physical ±T layer, no entangling or separate Clifford correction, exactly three logicals. Address the p=0 algebraic convention separately if the projective notation implicitly uses p>0. Include all viable q and all lengths in range. No need to enumerate all logical completions up to equivalence because the original asks which supports admit any.

[Lu and Brown, arXiv:2610.09341v2 §5 L473 and Corollary 2.4, Definition 3.4 and Eq. (19); §3.3 Table 3](https://arxiv.org/html/2610.09341v2#S5)

## Result

**Classification.** For nonempty complement supports with $q\ge1$, $n=2^p(2^q-1)\ge48$, and positive deleted-subspace dimension $p$, a completion exists exactly when $p\ge4$. If one allows the zero vector subspace $p=0$, the entire simplex support is also admissible. It is the puncture of a construction at a zero column, so the $p=0$ supplement is relevant if Corollary 2.4 is read with that algebraic convention. Both ranges use exactly the given stabilizer columns, three logicals and physical $T$ or $T^\dagger$ on every qubit alone, with $d_X\ge16$ and $d_Z\ge3$. For $q=1$, the lower bound on $d_Z$ is four. This decides which supports admit a completion. Different completions on a given support may have different distances and were not classified in the original existence question.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
