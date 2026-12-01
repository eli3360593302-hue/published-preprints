# Cost policy iteration need not cover the uniformly feasible policy set

[Read the full proof](../../proof-notes/2026-12-01/open-systems/cost-policy-iteration-need-not-cover-the-uniformly-feasible-policy-set-aa38b3b3-142.md)

**Independently checked answer**

## Original problem

Let (X,A,P,R,C) be a discounted CMDP with finite state set X, finite action set A, nonempty admissible-action sets A(x), and deterministic stationary policies Π. For π∈Π, let J^π(x)=E[∑_{k=0}^∞ β^k C(X_k,π(X_k))|X_0=x], with β∈(0,1), and fix a threshold policy π_c∈Π; define Φ(π_c)={g∈Π:J^g(x)≤J^{π_c}(x) for every x∈X}. Generate π_1=π_c,π_2,...,π_n by policy iteration applied to the cost MDP (X,A,P,C), so that J^{π_c}≥J^{π_2}≥...≥J^{π_n} pointwise. For each π_t, set α_{π_t}(x)={a∈A(x):C(x,a)+β∑_{y∈X}P_{xy}^aJ^{π_t}(y)≤J^{π_c}(x)} and Π_{π_t}={g∈Π:g(x)∈α_{π_t}(x) for every x∈X}. Does ∪_{t=1}^n Π_{π_t}=Φ(π_c), i.e. do these induced policy sets cover all uniformly π_c-feasible policies?

[Section III.A](https://arxiv.org/abs/2308.03297)

## Result

Cost policy iteration need not cover the uniformly feasible policy set.

With the source's own two slack choices, neither induced union need cover all uniformly feasible deterministic stationary policies, even when exact cost policy iteration reaches the optimum in one strict improvement. The induced sets can also miss the unique constrained reward optimum by an arbitrary reward gap. With the card's fixed-threshold rule, complete exact cost policy iteration does guarantee coverage as an inclusion, but the union can strictly contain the feasible set.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
