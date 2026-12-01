# Difference-of-convex functions can amplify a uniform subgradient selection error

[Read the full proof](../../proof-notes/2026-12-01/open-systems/difference-of-convex-functions-can-amplify-a-uniform-subgradient-selection-error-a1b789b1-88a.md)

**Independently checked answer**

## Original problem

Let Ω⊆R^d be open. Theorem 1 proves that if f_1,f_2:Ω→R are locally weakly convex—meaning that for every x∈Ω and each i∈{1,2}, there are ε>0 and λ<∞ such that y↦f_i(y)+(λ/2)||y||^2 is convex on B(x;ε)—then, for every pair of pointwise selections g_i(x)∈∂f_i(x) of their Fréchet subdifferentials, sup_{x∈Ω} H(∂f_1(x),∂f_2(x))≤sup_{x∈Ω}||g_1(x)-g_2(x)||, where H is Hausdorff distance. Does this same inequality hold for real-valued difference-of-convex functions f_1,f_2:Ω→R (with their Fréchet subdifferentials) whenever pointwise selections g_i(x)∈∂f_i(x) exist for every x∈Ω?

[Section 7](https://arxiv.org/abs/2405.10289)

## Result

, Feng Ruan [arXiv:2405.10289v6](https://arxiv.org/html/2405.10289v6), Theorem 1 and §7's opening question. Its deterministic bound fails for differences of convex functions with everywhere nonempty Fréchet subdifferentials, even on the whole plane. No finite universal linear factor is possible.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
