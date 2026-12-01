# Exact alternating minimizers of online permutation-embedding time

**Supplementary result**

## Original problem

For every integer k≥1, prove or disprove that Alt_k is a minimizer of β over all Π_k.

Original irreversible stopped iid Uniform[0,1] host, all targets of each length, minimized expected completion time β. Same Bellman kernel as in Theorem 1.1. Finite exact minimum, not equality of limiting slope.

[§1.3 Conjecture 1.10(3); §5.1 exact minimization recurrence (46).](https://arxiv.org/html/2608.19050v1#S1.SS3)

## Result

For every integer $n\ge1$, $\mathrm{Alt}_n$ minimizes the original online expected completion time over $\Pi_n$. More precisely, for $n\ge3$, an optimal target has root child-subtree sizes $\{1,n-2\}$, and both children must themselves be optimal. At size two either orientation of the unique one-edge tree is optimal. Thus either orientation of the children can be independently chosen along the alternating spine, and a permutation is minimizing exactly when its binary search tree has this recursive shape.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
