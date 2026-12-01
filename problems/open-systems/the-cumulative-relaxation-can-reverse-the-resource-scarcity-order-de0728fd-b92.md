# The cumulative relaxation can reverse the resource scarcity order

**Mathematics checked, prior coverage under review**

## Original problem

For every RCPSP instance with activities N, precedence arcs A, nonpreemptive integer processing times p_j, renewable resource types k in K of constant integer capacities R_k, and constant activity demands r_jk satisfying 0 <= r_jk <= R_k, consider the original feasibility constraints sum_{j: s_j < t <= s_j+p_j} r_jk <= R_k for every k in K and integer t=1,...,T_hat, together with s_i+p_i <= s_j for every (i,j) in A. In the cumulative-resource relaxation obtained by replacing each per-period constraint with sum_{t'=1}^t sum_{j: s_j < t' <= s_j+p_j} r_jk <= t R_k for every k in K and t=1,...,T_hat, rank resources by the remaining unused cumulative balances returned by the relaxed-problem solution, with a smaller balance meaning a more scarce resource. Is this ordering conserved as the ordering of resource scarcity in the original RCPSP; equivalently, whenever the relaxation ranks resource k as scarcer than resource l, is k also scarcer than l in the original problem?

[Section 3](https://arxiv.org/abs/2502.18330)

## Result

For all schedules completing the same jobs by time $T$, the difference of the two balances is

$$
(5T-10m)-(2T-3m)=3T-7m .
$$

It is negative for every relaxed schedule having $T<7m/3$, and positive at the optimal original makespan $3m$. An asymptotically exact relaxed algorithm returning $T=2m+o(m)$ on these instances therefore also returns the wrong original order for every sufficiently large $m$. In particular this result is independent of tie-breaking and of release ordering within a module.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
