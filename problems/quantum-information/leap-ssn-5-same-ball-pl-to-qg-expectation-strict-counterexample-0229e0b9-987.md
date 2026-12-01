# LeAP–SSN §5 same-ball PL-to-QG expectation — strict counterexample

**Independently checked answer**

## Original problem

Let H be a Hilbert space and consider F=f+psi, where psi:H→R∪{+∞} is proper, convex, and lower semicontinuous, f is continuously Fréchet differentiable on dom f, F is bounded below and has nonempty global solution set S={z∈H:F(z)=F*}. Let x* be an isolated local minimum and let R>0 satisfy F(x)≥F(x*) and dist(x,S)=||x-x*|| for every x∈B_R(x*). Suppose that a symmetric H(x)∈L(H,H*) satisfies ||f'(y)-f'(x)-H(x)(y-x)||*≤L||x-y|| for all x,y∈B_R(x*)∩dom f and some L≥0, that H(x) succeq mu I for every x∈B_R(x*) for some mu>0, and that the local PL inequality F(x)-F(x*)≤(1/(2mu))dist(0,∂F(x))^2 holds for every x∈B_R(x*). Does it follow, under exactly these assumptions, that the local quadratic-growth inequality (mu/2)dist(x,S)^2≤F(x)-F(x*) holds for every x∈B_R(x*)?

Global PL implies QG with the same constant (Karimi-Nutini-Schmidt; Bolte et al. via subgradient flow).

[Section 5, Local linear convergence](https://arxiv.org/abs/2508.16468)

## Result

Alphonse–Dvurechensky–Papadopoulos–Sirotenko, *LeAP-SSN: A semismooth Newton method with global convergence rates*, arXiv:2508.16468v1, §5 Theorem 5.1 and its closing discussion, PDF pp. 19–21, exactly Eq. (52) (solution/distance), (53) (quadratic growth) and (55) (localized PL), with Assumption 2 Eq. (4) and the same $\mu$ in $H\succeq\mu I$. The authors' expectation is that the QG assumption follows from the local PL assumption in this setting. The response below addresses that implication on the original ball. Their algorithmic Theorem 5.1 still assumes QG and is outside the conclusion tested here.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
