# The triangular reachability bound through dimension three

**Partial progress**

## Original problem

Do there exist integers n,m >= 1 and a controllable discrete-time switched linear control system x_k = A_{i_k}x_{k-1}+B_{i_k}u_k on R^n, with modes (A_i,B_i) for i in {1,...,m}, such that at least one but not every mode satisfies Im(A_i)+Im(B_i)=R^n, for which every controllable switching sequence has length strictly greater than n(n+1)/2? Here controllable means that every x in R^n is reachable from x_0=0 using some finite switching sequence and compatible controls, and a switching sequence i_1...i_l is controllable when its reachable space at time l is R^n. This asks whether the n(n+1)/2 bound proved when all A_i are invertible, and valid when every mode satisfies Im(A_i)+Im(B_i)=R^n, can be violated in the degenerate case.

[Section 4, The degenerate case](https://arxiv.org/abs/2507.04731v1)

## Result

The bound $n(n+1)/2$ for the length of a shortest full-state reachability word holds for all reachable real discrete-time switched linear systems in dimensions $1,2,3$, even with arbitrary singular transition matrices and any finite number of modes.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
