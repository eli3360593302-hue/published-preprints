# Sharp all-time positivity for one-step delayed scalar feedback

[Read the full proof](../../proof-notes/2026-12-01/open-systems/sharp-all-time-positivity-for-one-step-delayed-scalar-feedback-d2f661b5-2ed.md)

**Independently checked answer**

## Original problem

For every −1<vmin<0<vmax, positive equal initial states X(0)=X(1), every gain α in [α−,α+], and every arbitrary sequence v(k) in [vmin,vmax], prove strict X(k)>0 for all finite k under X(k+1)=X(k)+α(1+v(k−1))v(k)X(k−1).

α−=1/(1+vmax); α+=α*=(vmax−vmin)/(|vmin|(1+vmax)^2) when vmax>1+2vmin, and α+=αs=1/(4|vmin|(1+vmin)) otherwise; no stochastic assumptions.

[§V All-Time Positivity Conjecture, Eq. (1) and §II Necessity Theorem](https://arxiv.org/pdf/1901.02480v2#page=5)

## Result

[Hsieh, Barmish and Gubner, arXiv:1901.02480v2, §V, Eq. (1)](https://arxiv.org/pdf/1901.02480v2#page=5), published in [IEEE Transactions on Automatic Control 65 (2020), 3143–3149](https://doi.org/10.1109/TAC.2019.2945885), ask whether all-time positivity holds in the closed interval between their sufficient $\alpha_-$ and necessary $\alpha_+$. Their initial condition is $X_0=X_1>0$. With $a=|v_{\min}|\in(0,1)$, $b=v_{\max}>0$, $v_k\in[-a,b]$ arbitrary and $\alpha\ge0$, the equation is
$$
X_{k+1}=X_k+\alpha(1+v_{k-1})v_k X_{k-1},\qquad k\ge1.
$$
Set $d=1-a$ and $r_0=(1+b)^{-1}$. The source defines
$$
\alpha_s=\frac1{4ad},\qquad
\alpha_*=\frac{a+b}{a(1+b)^2},\qquad
\alpha_+=
\begin{cases}
\alpha_* & b>1-2a,\\
\alpha_s & b\le1-2a.
\end{cases}
$$
We prove $X_k>0$ for every admissible path and every finite $k$ whenever $0\le\alpha\le\alpha_+$, including both critical endpoints. The source's Necessity Theorem already proves failure for a path whenever $\alpha>\alpha_+$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
