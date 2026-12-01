# Conditional first-passage frontiers under non-Poisson renewal resetting

[Read the full proof](../../proof-notes/2026-12-01/open-systems/conditional-first-passage-frontiers-under-non-poisson-renewal-resetting-4e4c537e-f0e.md)

**Independently checked answer**

## Original problem

For the external non-Poisson renewal clock extension of selective first-passage time optimization, determine the exact optimum of conditional mean time at a prescribed outcome splitting probability and the exact optimal conditional variance at prescribed splitting probability and conditional mean.

Each fresh attempt starts in the same state and draws the same arbitrary independent completion-time/outcome law and an independent iid reset deadline; restarting regenerates the actual attempt. Outcomes may include two absorbing CTRW exits. Use finite indicated conditional moments and positive desired splitting probability. Deadline law may have atoms or a no-deadline value.

[Das–Basu–Pal arXiv:2604.01986, concluding paragraph (HTML lines 122–127) explicitly proposing non-Markovian reset clocks. The current renewal is Eq. (2) and the two measured conditional quantities are Eqs. (6) and (7).](https://arxiv.org/html/2604.01986)

## Result

**Result.** At any feasible prescribed positive probability of the specified terminal outcome, minimizing the conditional mean over every external iid deadline law is exactly a minimization over laws with at most **two** deterministic deadline values. At fixed prescribed outcome probability and conditional mean, minimizing the conditional variance is exactly a minimization over laws with at most **three** deadline values. These are equalities of infima without a compactness assumption, and an attained finite optimum has a version with the stated support. The formulas respect clocks whose deadlines sometimes cannot produce even one successful attempt. In a continuous-time marked example an ordinary mixture of two deadlines has conditional mean strictly below every deterministic deadline, even without prescribing the outcome probability.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
