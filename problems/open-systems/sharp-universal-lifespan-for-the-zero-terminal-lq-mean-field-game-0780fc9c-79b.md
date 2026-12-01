# Sharp universal lifespan for the zero-terminal LQ mean field game

**Result with limited scope**

## Original problem

Fix dimension d=2 and an invertible constant diffusion matrix η. For symmetric matrices R,Q,Q̄ in R^{2×2}, with R positive definite, a matrix S in R^{2×2}, and any square-integrable initial state ξ, consider dX_s=v_s ds+η dW_s on [0,T]. Given a measure flow m_s with mean μ_s, a player minimizes E∫_0^T [X_s·QX_s/2+v_s·Rv_s/2+(X_s−Sμ_s)·Q̄(X_s−Sμ_s)/2] ds, with zero terminal cost; an equilibrium requires m_s=Law(X_s) under the optimal control. Put a=−λ_min(Q)−λ_min(Q̄)+||Q̄S||, assume a>0, and set T_c=sqrt(2λ_min(R)/a). The sufficient condition for a unique equilibrium is T<T_c. Is this lifespan bound sharp within this quadratic family: for every ε>0, can matrices as above be chosen, with Lasry–Lions and displacement monotonicity both violated, so that the first loss of equilibrium well-posedness occurs at some T_* satisfying T_c<T_*<(1+ε)T_c, while λ_min(R)−max(0,−λ_min(Q)−λ_min(Q̄))T_*²/2>0 still ensures strict convexity of each player's problem for a fixed measure flow?

[Section 1.2](https://arxiv.org/abs/2402.01639)

## Result

, Bensoussan–Tai–Wong–Yam arXiv:2402.01639v2 §1.2 and §3.4 with $Q_T=0$. There is a unique equilibrium throughout the original quadratic class whenever $T<(\pi/(2\sqrt2))T_c$. The multiplier is sharp, even with both monotonicities violated and individual strict convexity maintained at first loss of well-posedness. Thus loss of equilibrium arbitrarily near the smaller $T_c$ as posed in the card is impossible.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
