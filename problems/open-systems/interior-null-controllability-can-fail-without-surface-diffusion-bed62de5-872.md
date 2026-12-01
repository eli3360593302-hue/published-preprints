# Interior null controllability can fail without surface diffusion

[Read the full proof](../../proof-notes/2026-12-01/open-systems/interior-null-controllability-can-fail-without-surface-diffusion-bed62de5-872.md)

**Independently checked answer**

## Original problem

Let T>0, let Omega be a bounded smooth domain in R^N with N>=2 and boundary Gamma=partial Omega, and let omega be any nonempty open set with closure(omega) contained in Omega. For every initial datum (y_0,y_{0,Gamma}) in L^2(Omega) x L^2(Gamma), does there exist a distributed control v in L^2((0,T)xomega) such that the solution of partial_t y-Delta y=1_omega v in (0,T)xOmega, partial_t y_Gamma+partial_nu y=0 on (0,T)xGamma, y_Gamma=y|_Gamma on (0,T)xGamma, and (y,y_Gamma)|_{t=0}=(y_0,y_{0,Gamma}), satisfies y(T)=0 in Omega and y_Gamma(T)=0 on Gamma? This is the no-surface-diffusion analogue of the established delta>0 result and is known for this system when N=1.

[Section 4, Open problem 4.1 (The case \delta = 0)](https://arxiv.org/abs/2409.10302v1)

## Result

The distributed null-controllability question in Chorfi–Maniar, arXiv:2409.10302v1, Open Problem 4.1 and Eq. (4.1), has a negative answer. In every dimension $N\ge2$, take the unit ball $B\subset\mathbb R^N$. For every $0<r_0<1$, every nonempty observation region $\omega\subseteq B(0,r_0)$, and every $0<T\le\log(1/r_0)$, there is an initial state in $L^2(B)\oplus L^2(\partial B)$ that no distributed $L^2$ control on $(0,T)\times\omega$ can drive to zero.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
