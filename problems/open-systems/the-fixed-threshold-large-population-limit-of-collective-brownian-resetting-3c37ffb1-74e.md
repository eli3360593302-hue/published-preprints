# The fixed-threshold large-population limit of collective Brownian resetting

**Mathematics checked, prior coverage under review**

## Original problem

Evaluate the precise large-N behavior of the Brownian collective threshold-reset mean for every fixed u=x0/L in (0,1), and determine whether its fixed-u large-population difference from unconfined reset-free search is eventually positive.

N iid Brownian searchers with diffusion constant D>0 start at a=x0 in (0,L), target 0, all reset to a at the first hit of L. Hold a,L,D fixed as N→∞. Benchmark unconfined first target hit.

[§III.2.1 Fig. 3 eventual harm and §III.2.2 fixed-u asymptotic preceding Eq. (39), lines 264–280; Appendix D limits u to the endpoints](https://arxiv.org/html/2603.25338v3#S3.SS2)

## Result

For a searcher moving a distance $x>0$ to a single boundary the reflection principle gives the hitting CDF $F_x(t)=\operatorname{erfc}(\sqrt{C_x/t})$, with Gaussian tail
$
 F_x(t)\sim\frac{\sqrt t}{\sqrt{\pi C_x}}e^{-C_x/t}.
 \tag{3}
$
Write $U_{x,N}$ for the minimum of $N$ independent such times and $Q_x=1-F_x$. For each fixed $0<\epsilon<1$, the survival at $(1-\epsilon)C_x/\log N$ tends to one, by (3) and $1-Q_x^N\le NF_x$. For $t_+=(1+\epsilon)C_x/\log N$, (3) gives $NF_x(t_+)\ge N^{\delta_\epsilon}$ for all sufficiently large $N$, for any $0<\delta_\epsilon<\epsilon/(1+\epsilon)$. Since $\int_0^\infty Q_x(t)^3dt<\infty$ by the error-function expansion at zero and $Q_x$ is decreasing,
$
 \begin{split}
 \mathbb E[U_{x,N}\mathbf 1_{\{U_{x,N}>t_+\}}]
 &=t_+Q_x(t_+)^N+\int_{t_+}^\infty Q_x(t)^N\,dt\\
 &\le t_+Q_x(t_+)^N+
 Q_x(t_+)^{N-3}\int_0^\infty Q_x(t)^3\,dt
 =O\big(e^{-c_\epsilon N^{\delta_\epsilon}}\big). \tag{4}
 \end{split}
$
Consequently $\mathbb E U_{x,N}\sim C_x/\log N$, and $m_N=\mathbb E U_{a,N}$. Also $\mathbb E\tau_N\le\mathbb E U_{\min(a,b),N}$, where either marginal can be used for this upper bound. The union bound over the $2N$ possible boundary hits before $(1-\epsilon)C_*/\log N$ gives
$
 \mathbb P(\tau_N\le(1-\epsilon)C_*/\log N)
 \le N(F_a+F_b)((1-\epsilon)C_*/\log N)=o(1)
$
by (3). Thus $\mathbb E\tau_N\sim C_*/\log N$, even at equal distances.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
