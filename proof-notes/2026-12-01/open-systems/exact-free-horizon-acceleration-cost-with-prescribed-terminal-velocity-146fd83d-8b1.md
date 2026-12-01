# Exact free-horizon acceleration cost with prescribed terminal velocity

[Research question card](../../../problems/open-systems/exact-free-horizon-acceleration-cost-with-prescribed-terminal-velocity-146fd83d-8b1.md)

## Original problem

Let q in (1,infinity) with q != 2, let T>0 and c>0, and let (x_i,v_i)_{i in N} satisfy x_i<0, v_i>0, |x_i|/v_i -> 0, and v_i^(2q-1)/|x_i|^(q-1)>c for every i. For theta in (0,T] and w in [0,v_i), define K_{i,theta,w} as the set of eta in W^{1,q}(0,theta;R) such that eta(0)=v_i, eta(theta)=w, eta(s)>=w for every s in [0,theta], and x_i+integral_0^theta eta(s) ds<=0, and define I_i(theta,w)=inf_{eta in K_{i,theta,w}} (1/q) integral_0^theta |eta'(s)|^q ds. Prove that, for every sequence (w_i)_{i in N} with 0<=w_i<=v_i and w_i/v_i -> 0, as i->infinity, inf_{theta in (0,T)} I_i(theta,w_i)=q^(q-1)/(2q-1)^q * v_i^(2q-1)/|x_i|^(q-1)+O(v_i^(2q-2)w_i/|x_i|^(q-1)).

[Section 2.1, Remark 2.2](https://arxiv.org/abs/2510.07332)

## Result

This trajectory decreases from $v$ to $w$ and is $C^1$, also for $w=0$ since $1/\beta>1$. It satisfies $\eta_*'=-k\eta_*^{1/q}$. Consequently $(\eta_*^h)'=-hk\eta_*$, and integration gives $\int_0^{\theta_*}\eta_*=(v^h-w^h)/(hk)=a$. This proves admissibility including the full position constraint. Its cost is $k^q a/q$, so it attains (2). Writing $r=w/v\in[0,1)$,

## Proof and verification

**Scope.** Achdou 的 Remark 2.2 中全部 \(1<q<\infty\) 与全部容许序列。更一般地，对 \(a>0\)、\(0\le w<v\) 和 \(T>(2q-1)a/((q-1)v)\)，给出精确最小值和达到它的轨道。

## 1. Original question and result

[Achdou, arXiv:2510.07332v1, §2.1, Proposition 2.1 and Remark 2.2, printed pp. 6–7](https://arxiv.org/pdf/2510.07332v1#page=7) sets \(a=|x|=-x>0\). For \(\theta\in(0,T)\), let \(I(\theta,w)\) be the infimum of \(q^{-1}\int_0^\theta|\eta'|^q\) over \(\eta\in W^{1,q}(0,\theta)\) with \(\eta(0)=v\), \(\eta(\theta)=w\), \(\eta\ge w\) and \(\int_0^\theta\eta\le a\). The infimum is \(+\infty\) for an empty admissible set. Each admissible path satisfies \(x+\int_0^s\eta\le0\) at every \(s\in[0,\theta]\), since \(\eta\ge0\).

Write \(\beta=(q-1)/q\) and \(h=1+\beta=(2q-1)/q\). Then

$$
\inf_{0<\theta<T} I(\theta,w)
=\frac{(v^h-w^h)^q}{q h^q a^{q-1}}
\qquad\text{if } T>\frac{h}{\beta}\frac{a}{v}.
\tag{1}
$$

The same formula holds under the weaker sufficient condition \(T>\theta_*\), with \(\theta_*\) defined in (3) below.

## 2. A lower bound simultaneous in all horizons

For every admissible \(\eta\), the continuous Sobolev representative is bounded and nonnegative. Applying the absolutely continuous chain rule to \(s\mapsto \eta(s)^h/h\), followed by Hölder with exponents \(1/\beta\) and \(q\), gives

$$
\frac{v^h-w^h}{h}
=-\int_0^\theta\eta^\beta\eta'\,ds
\le\int_0^\theta\eta^\beta|\eta'|\,ds
\le\left(\int_0^\theta\eta\,ds\right)^\beta
   \left(\int_0^\theta|\eta'|^q\,ds\right)^{1/q}.
\tag{2}
$$

Use \(\int\eta\le a\), raise to the power \(q\), and divide by \(q\). The resulting bound has the same value in every horizon, including horizons with empty admissible set.

## 3. Equality on an admissible trajectory

Set

$$
k=\frac{v^h-w^h}{h a}>0,\qquad
\theta_*=\frac{v^\beta-w^\beta}{\beta k},\qquad
\eta_*(s)=(v^\beta-\beta k s)^{1/\beta}
\quad(0\le s\le\theta_*).
\tag{3}
$$

This trajectory decreases from \(v\) to \(w\) and is \(C^1\), also for \(w=0\) since \(1/\beta>1\). It satisfies \(\eta_*'=-k\eta_*^{1/q}\). Consequently \((\eta_*^h)'=-hk\eta_*\), and integration gives \(\int_0^{\theta_*}\eta_*=(v^h-w^h)/(hk)=a\). This proves admissibility including the full position constraint. Its cost is \(k^q a/q\), so it attains (2). Writing \(r=w/v\in[0,1)\),

$$
\theta_*=\frac{h}{\beta}\frac av
\frac{1-r^\beta}{1-r^h}
\le\frac{h}{\beta}\frac av,
$$

because \(r^\beta\ge r^h\). Thus (3) supplies a genuinely interior horizon under the hypothesis of (1).

## 4. Original remainder

Let \(a_i=|x_i|>0\), \(v_i>0\), \(a_i/v_i\to0\) and \(0\le w_i\le v_i\) with \(r_i=w_i/v_i\to0\), as in the remark. Eventually \(w_i<v_i\) and \((h/\beta)a_i/v_i<T\). Equation (1) yields, for all such \(i\),

$$
\inf_{0<\theta<T} I_i(\theta,w_i)
=\frac{q^{q-1}}{(2q-1)^q}
 \frac{v_i^{2q-1}}{a_i^{q-1}}(1-r_i^h)^q .
$$

The mean value theorem gives \(0\le 1-(1-r^h)^q\le q r^h\le q r\) on \([0,1]\). This proves exactly the conjectured \(O(v_i^{2q-2}w_i/a_i^{q-1})\) remainder, with a constant depending only on \(q\). The actual bound carries the higher power \(r_i^h\) and vanishes identically at \(w_i=0\). The inequality \(v_i^{2q-1}/a_i^{q-1}>c\) is allowed but is unnecessary for this argument.

## Source comparison

The original Proposition 2.1 treats fixed \(\theta\), with a general implicit middle branch. Proposition 2.4(i) gives the all-\(q\) equivalence and part (ii) gives the stated error only in the quadratic case under a further smallness hypothesis. The original zero-terminal-speed value already appears in Theorem 2.5, Eq. (2.17). The extra comparison paid here is the positive prescribed terminal speed with a free interior horizon. Searches against the author, identifier, remark and free-time variational formulation found the primary statement and the authors' earlier quadratic treatment, with no exact later coverage identified in that check.
