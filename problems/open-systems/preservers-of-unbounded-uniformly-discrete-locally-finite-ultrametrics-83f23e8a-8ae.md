# Preservers of unbounded uniformly discrete locally finite ultrametrics

**Independently checked answer**

## Original problem

For the class B of uniformly discrete unbounded locally finite ultrametric spaces, is its preserver class P_B precisely the class of all ultrametric-preserving functions f from [0,infinity) to itself with f(t) tending to infinity?

Full source class B, and f acts by composition with the metric. All original conditions are part of the conclusion.

[§5, Conjecture 39 and Eq. (70), Topol. Appl. 351 (2024) 108931](https://arxiv.org/html/2401.15922v2#S5)

## Result

**Sufficiency.** Suppose $f\in P_{\mathrm U}$ and $f(t)\to\infty$. The 1-, 2-, and 3-point tests show that $f(0)=0$, $f(t)>0$ for every $t>0$, and $f$ is nondecreasing, using a three-point ultrametric with distances $(s,t,t)$ for $0<s<t$. Take $(X,d)\in\mathcal B$. The transformed metric is ultrametric by the assumed $P_{\mathrm U}$ property, and if the input uniform separation is $\delta>0$, its transformed separation is at least $f(\delta)>0$. Arbitrarily large input distances have arbitrarily large images. Finally, every transformed bounded subset $S$ is $d$-bounded, because from $f(d(s,x))\le M$ for any fixed $s\in S$ and all $x\in S$, divergence of $f$ bounds all input distances $d(s,x)$. It follows that $S$ is finite. Thus all three defining properties of $\mathcal B$ are preserved.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
