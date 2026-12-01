# Sharp all-time positivity for one-step delayed scalar feedback

[Research question card](../../../problems/open-systems/sharp-all-time-positivity-for-one-step-delayed-scalar-feedback-d2f661b5-2ed.md)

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

## Proof and verification

**Scope.** Hsieh–Barmish–Gubner 1901.02480v2 Eq. (1) 和 §V All-Time Positivity Conjecture 的全部标量参数。原确定性任意有界收益路径，原相等正初值，两段阈值及闭端点，每个有限时刻严格正。充分性补全源论文，阈值外必要性归原论文。

## Source and statement

[Hsieh, Barmish and Gubner, arXiv:1901.02480v2, §V, Eq. (1)](https://arxiv.org/pdf/1901.02480v2#page=5), published in [IEEE Transactions on Automatic Control 65 (2020), 3143–3149](https://doi.org/10.1109/TAC.2019.2945885), ask whether all-time positivity holds in the closed interval between their sufficient \(\alpha_-\) and necessary \(\alpha_+\). Their initial condition is \(X_0=X_1>0\). With \(a=|v_{\min}|\in(0,1)\), \(b=v_{\max}>0\), \(v_k\in[-a,b]\) arbitrary and \(\alpha\ge0\), the equation is
$$
X_{k+1}=X_k+\alpha(1+v_{k-1})v_k X_{k-1},\qquad k\ge1.
$$
Set \(d=1-a\) and \(r_0=(1+b)^{-1}\). The source defines
$$
\alpha_s=\frac1{4ad},\qquad
\alpha_*=\frac{a+b}{a(1+b)^2},\qquad
\alpha_+=
\begin{cases}
\alpha_* & b>1-2a,\\
\alpha_s & b\le1-2a.
\end{cases}
$$
We prove \(X_k>0\) for every admissible path and every finite \(k\) whenever \(0\le\alpha\le\alpha_+\), including both critical endpoints. The source's Necessity Theorem already proves failure for a path whenever \(\alpha>\alpha_+\).

## A positive ratio that retains the preceding return

The case \(\alpha=0\) is constant. Assume \(\alpha>0\). As long as the two wealth values used in the definition are positive, put
$$
R_k=\frac{X_k}{(1+v_{k-1})X_{k-1}},\qquad
F_v(r)=\frac{1+\alpha v/r}{1+v}.
$$
Dividing the original equation by \(X_k\) gives \(X_{k+1}/X_k=1+\alpha v_k/R_k\), so the next ratio is \(F_{v_k}(R_k)\). The initialization satisfies \(R_1=1/(1+v_0)\ge r_0\).

Whenever \(\alpha\le\alpha_s\), define the positive roots of \(d r^2-r+\alpha a=0\) by
$$
r_\pm=\frac{1\pm\sqrt{1-4\alpha ad}}{2d}.
$$
They are the positive fixed points of \(F_{-a}\), including the double root at \(\alpha_s\). We show \(r_-\le r_0\) throughout the claimed range.

- If \(b\le1-2a\), then \(1+b\le2d\) and \(r_-\le1/(2d)\le r_0\) for \(0<\alpha\le\alpha_s\).
- If \(b>1-2a\), then \(r_0<1/(2d)\). The identity
  $$
  \alpha_*=\frac{r_0-d r_0^2}{a}
  $$
  gives \(\alpha_*<\alpha_s\), because \(r-dr^2\) has its maximum \(1/(4d)\) at \(r=1/(2d)\). At \(\alpha_*\), \(r_0\) is the smaller root. The smaller root is increasing with \(\alpha\) on \([0,\alpha_s]\), so \(r_-\le r_0\) for all \(\alpha\le\alpha_*\).

In particular \(L:=\min(r_0,r_+)\) lies in \([r_-,r_+]\) and is positive. For \(r\ge L\), the map \(F_{-a}(r)=(1-\alpha a/r)/d\) is increasing and
$$
F_{-a}(L)-L=\frac{-(L-r_-)(L-r_+)}{L}\ge0.
$$
The other endpoint satisfies
$$
F_b(r)=\frac{1+\alpha b/r}{1+b}\ge r_0\ge L.
$$
Finally \(F_v(r)\ge L\) is equivalent to
$$
1+\alpha v/r-L(1+v)\ge0.
$$
This is affine in \(v\) and holds at \(-a,b\), so it holds for the full return interval. Since \(R_1\ge L\), induction now proves positivity and \(R_k\ge L\) simultaneously: \(X_{k+1}=(1+v_k)F_{v_k}(R_k)X_k\ge d L X_k>0\). No ratio at a nonpositive wealth is used. Thus even at a double root the finite-step lower bound
$$
X_k\ge(dL)^{k-1}X_1\qquad (k\ge1)
$$
is strictly positive.

The bound \(L\) is the exact infimum of the normalized ratio over all paths and steps. If \(L=r_0\) it is attained at the initial choice \(v_0=b\). If \(L=r_+<r_0\), use the constant loss path \(v_k=-a\). Its starting \(R_1=1/d>r_+\) and \(F_{-a}\) preserves \([r_+,\infty)\) while strictly decreasing a value above \(r_+\). Hence the ratios decrease to the unique fixed point in that interval. At \(\alpha=\alpha_*\) in the branch \(b>1-2a\), the distinguished path \(v_0=b,v_k=-a\ (k\ge1)\) instead starts exactly at the smaller fixed point \(r_0\). Its wealth is \(X_k=(d r_0)^{k-1}X_1>0\), even though it tends to zero. This distinguishes the strict finite-time endpoint from uniform positivity in the limit.

## Priority and input dependence

The original Lemmas 3.1–3.2 solve the distinguished path, and the Necessity Theorem supplies the upper constraint. The proof here retains \(1+v_{k-1}\) in the normalized state so that the arbitrary sequence acts through one contemporaneous variable \(v_k\). The two endpoint comparisons then apply to the same positive half-line without a stochastic assumption. The author follow-up [arXiv:2202.02300, Lemma 2.3](https://arxiv.org/pdf/2202.02300) proves positivity for a different simultaneous long–short product. The later [arXiv:2602.04219, §3.1](https://arxiv.org/html/2602.04219v1) cites the 2020 paper and treats viability for sampled multiplicative growth blocks rather than the present state recurrence with an arbitrary consecutive-symbol product. The checked sources do not supply the missing all-path sufficiency on the stated closed interval.
