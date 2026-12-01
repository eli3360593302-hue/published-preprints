# Exact free-horizon acceleration cost with prescribed terminal velocity

[Read the full proof](../../proof-notes/2026-12-01/open-systems/exact-free-horizon-acceleration-cost-with-prescribed-terminal-velocity-146fd83d-8b1.md)

**Independently checked answer**

## Original problem

Let q in (1,infinity) with q != 2, let T>0 and c>0, and let (x_i,v_i)_{i in N} satisfy x_i<0, v_i>0, |x_i|/v_i -> 0, and v_i^(2q-1)/|x_i|^(q-1)>c for every i. For theta in (0,T] and w in [0,v_i), define K_{i,theta,w} as the set of eta in W^{1,q}(0,theta;R) such that eta(0)=v_i, eta(theta)=w, eta(s)>=w for every s in [0,theta], and x_i+integral_0^theta eta(s) ds<=0, and define I_i(theta,w)=inf_{eta in K_{i,theta,w}} (1/q) integral_0^theta |eta'(s)|^q ds. Prove that, for every sequence (w_i)_{i in N} with 0<=w_i<=v_i and w_i/v_i -> 0, as i->infinity, inf_{theta in (0,T)} I_i(theta,w_i)=q^(q-1)/(2q-1)^q * v_i^(2q-1)/|x_i|^(q-1)+O(v_i^(2q-2)w_i/|x_i|^(q-1)).

[Section 2.1, Remark 2.2](https://arxiv.org/abs/2510.07332)

## Result

This trajectory decreases from $v$ to $w$ and is $C^1$, also for $w=0$ since $1/\beta>1$. It satisfies $\eta_*'=-k\eta_*^{1/q}$. Consequently $(\eta_*^h)'=-hk\eta_*$, and integration gives $\int_0^{\theta_*}\eta_*=(v^h-w^h)/(hk)=a$. This proves admissibility including the full position constraint. Its cost is $k^q a/q$, so it attains (2). Writing $r=w/v\in[0,1)$,

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
