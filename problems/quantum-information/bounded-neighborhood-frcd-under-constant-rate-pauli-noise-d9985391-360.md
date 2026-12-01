# bounded-neighborhood FRCD under constant-rate Pauli noise

**Independently checked answer**

## Original problem

Adapt Find Rows and Columns and Decode (FRCD) to tolerate iid constant-rate Pauli errors as code size grows while retaining linear classical work. Require a success proof on a family where the adversarial radius Theorem 1 alone is sublinear in the number of qubits.

Bounded-degree quantum expander CSS product families of the source. Perfect syndrome as first stochastic target; independent X and Z parts may be decoded separately. For all fixed p small enough, residual acts trivially on logical information with probability tending to one as N→∞. Geometry/algorithm is FRCD, with any adaptation made explicit.

[§4 second open direction and §3.1 Theorem 1](https://arxiv.org/html/2608.27211v1#S4)

## Result

bounded-neighborhood FRCD under constant-rate Pauli noise.

**Answer.** Take a family of biregular bipartite two-sided lossless expanders with fixed degrees at least 2, fixed positive expansion radii γ_A|A| and γ_B|B|, and loss parameters 0<δ_A,δ_B<1/8. In particular one can choose an unbalanced family with fixed nonunit degree ratio, giving quantum codes of constant rate. Their blocklength is N=|A|²+|B|² and Ostrev's adversarial radius (33) is of order √N. The adaptation below runs in O(N) deterministic work including setup, for arbitrary syndrome input. For each sufficiently small positive iid Pauli rate p, logical failure is at most O(N exp(−c√N)). Actual row/column expansion and sparse peeling inverses compute corrections for bounded syndrome probes. The work constant is exponential in the bound on a syndrome neighborhood's size. The result uses the fixed-degree strongly expanding family and perfect syndrome, leaving the whole weaker δ<1/3 regime and measurement noise open.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
