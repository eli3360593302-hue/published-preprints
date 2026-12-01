# Strict exact improvement over Grassl in the twenty-qubit flagged-erasure test

**Result with limited scope**

## Original problem

Among binary stabilizer [[20,4]] codes under iid receiver-flagged qubit erasure p=1/10, maximize the probability that the realized erasure set is perfectly correctable, or exhibit a strict improvement over Grassl’s [[20,4,6]] benchmark.

One fixed twenty-qubit stabilizer code of rank 16, no adaptive encoding/window allocation. Each of 2²⁰ erasure subsets is weighted by p^|E|(1−p)^(20−|E|); a pattern contributes 1 exactly when no logical Pauli is supported on E, regardless of partial fidelity on uncorrectable patterns.

[QArena em-20-4-p10 and Grassl additive bounds \[\[20,4,6\]\]](https://qarena.ai/b/erasure/leaderboard?i=em-20-4-p10)

## Result

One fixed rank-16 twenty-qubit stabilizer code, optimal flagged-erasure correction of the entire four-qubit logical subsystem, independent erasure of each qubit. It strictly improves the published Grassl benchmark at $p=1/10$, and in fact for every $0<p<1$.

Evidence · Proof checked independently within the stated scope.

#6669 improves the [20,4] erasure base rate; global optimum open.

[Browse topics](../README.md)
