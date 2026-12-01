# Exact zeroth-order asynchronous games have geometric last-iterate convergence

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-zeroth-order-asynchronous-games-have-geometric-last-iterate-convergence-14056d4e-fda.md)

**Independently checked answer**

## Original problem

For an N-agent repeated game in which each agent i=1,...,N chooses x_i in a closed convex set X_i subset of R^d that contains the radius-R ball centered at 0 and has bounded diameter D, let X=product_i X_i and let x^* be the unique Nash equilibrium. Assume that, for every i, C_i(x_i,x_-i) is mu_i-strongly convex in x_i for every x_-i, nabla_i C_i is L_ij-Lipschitz in x_j for every j, |C_i(x)|<=U_c for every x in X, and there is r in R_{>0}^N such that r_i mu_i>sum_{j!=i}r_jL_ij for every i. Suppose agents cannot observe other agents' actions, receive only cost evaluations, and follow arbitrary update schedules satisfying: for some B>0, every agent updates at least once in [t,t+B) for every t. What is the optimal dependence on the horizon T of the last-iterate error max_i E||x_i,T-x_i^*||^2 for zeroth-order asynchronous learning in this setting; in particular, can the synchronous optimal tilde-O(T^{-1/2}) rate be attained despite this partial asynchronism, improving the proved O(B^2 ln(T/B)/T^(1/3)) guarantee obtained with delta=B/T^(1/3) and eta=B ln(T/B)/(epsilon T), where epsilon=min_i(mu_i-(1/r_i)sum_{j!=i}r_jL_ij)?

[Section V](https://arxiv.org/abs/2508.09111)

## Result

Let the stored feasible center at epoch $k$ be $z^k$, and choose $\delta_k=(R/4)2^{-k}$. The public program assigns epochs of $H=B[1+N(d+2)]$ rounds, each divided into length-B slots. At the first opportunity of each epoch's initial slot every player parks at $p_i=(1-\delta_k/R) z_i^k$. At that slot's end everybody is parked. Then for each player $i=1,\ldots,N$ in order:
- One slot at base $p_i$ gives one exact value $C_i(p)$, using only the first opportunity.
- In the next $d$ slots that player plays $p_i+\delta_k e_\ell$ at its first opportunity in slot $\ell$ and records the exact value at that opportunity. Every other player keeps its own parked action. Later opportunities of the probing player in the same slot keep the same action.
- In a final parking slot that player resets to $p_i$ at its first opportunity. It stores the next center $z_i^{k+1}=P_{X_i}(z_i^k-\eta_i D_i^k)$, where $D_i^k$ is its vector of forward differences divided by $\delta_k$. This stored center is not yet played.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
