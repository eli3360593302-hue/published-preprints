# exact shortening tests on the 95-qubit transversal-T code

**Result with limited scope**

## Original problem

Does any binary CSS code of length n≤94 encode one qubit, have both d_X,d_Z≥7, and implement logical T exactly by ⊗_j T^{a_j} with all a_j∈{1,3,5,7}? Determine the minimum n.

Positive-sign CSS stabilizers in the board's computational logical frame: |0_L⟩ uniform on C and |1_L⟩ on g_0+C. Independent basis of C and g_0 outside C; diagonal phases 0 and 1 mod 8 on the two respective cosets. Distance requires arbitrary Pauli detection below 7.

[QArena tt-d7 versioned rules; Sullivan 2307.14425 doubled Golay construction](https://qarena.ai/b/transt/leaderboard?i=tt-d7)

## Result

For this pinned 95-qubit code, no deletion of one or two coordinate pairs by the exact weighted T shortening operation below preserves distance 7. A separate family of 1,200 phase-preserving affine trades also fails. The standard outer doubling of a smaller odd-length symmetric self-dual CSS code cannot replace the $[[23,1,7]]$ Golay outer block. These are partial results for the public question.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
