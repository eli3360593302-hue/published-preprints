# Entropy-optimal beta priors give asymptotically minimax Bernoulli estimators

[Research question card](../../../problems/graphs-and-geometry/entropy-optimal-beta-priors-give-asymptotically-minimax-bernoulli-estimators-18664838-24a.md)

## Original problem

For each integer n >= 1, let X_1,...,X_n be independent Bernoulli(theta) variables with theta in (0,1), let S_n=sum_{i=1}^n X_i, and, within the Beta(alpha,beta) conjugate family with alpha,beta>0 under logarithmic scoring, let Beta(alpha_n,alpha_n) be a symmetric Bayesimax prior maximizing the prior-predictive expected posterior differential Shannon entropy H(Theta|X^(n)). Its posterior-mean estimator is delta_n(S_n)=(S_n+alpha_n)/(n+2alpha_n); the numerical Bayesimax solutions satisfy alpha_n approximately sqrt(n/4), the value for which the Beta(sqrt(n/4),sqrt(n/4)) posterior mean has constant MSE in theta. Does delta_n asymptotically attain the squared-error minimax risk, i.e., does [sup_{theta in (0,1)} E_theta{(delta_n(S_n)-theta)^2}]/R_n^* tend to 1 as n tends to infinity, where R_n^*=inf_T sup_{theta in (0,1)} E_theta{(T(X^(n))-theta)^2} and the infimum is over all estimators T based on X^(n)?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 6.2, Beta-Bernoulli; quote: "suggesting that the Bayesimax point estimator approximates asymptotic minimaxity with respect to squared-error loss."](https://arxiv.org/abs/2508.15976)

## Result

For every $n\ge1$ an expected posterior Shannon-entropy maximizer exists in the positive Beta family and in its symmetric subfamily. For any sequence of maximizing $(\alpha_n,\beta_n)$ in either class,

$$
\alpha_n/\sqrt n\longrightarrow1/2,\qquad
 \beta_n/\sqrt n\longrightarrow1/2.
$$

The posterior mean based on any such sequence has worst-case squared-error risk divided by the exact minimax risk tending to $1$. The unrestricted asymptotic assertion allows the optimizers to be asymmetric at finite $n$.

## Proof and verification

Original: Sitaram Vangala, [Bayesimax Theory, arXiv:2508.15976v2](https://arxiv.org/html/2508.15976v2#S6.SS2), §6.2 equation (11), Figure 1 and the paragraph following Figure 2 (squared-error asymptotic minimaxity).

**Scope.** For every $n\ge1$ an expected posterior Shannon-entropy maximizer exists in the positive Beta family and in its symmetric subfamily. For any sequence of maximizing $(\alpha_n,\beta_n)$ in either class,
$$
 \alpha_n/\sqrt n\longrightarrow1/2,\qquad
 \beta_n/\sqrt n\longrightarrow1/2.
$$
The posterior mean based on any such sequence has worst-case squared-error risk divided by the exact minimax risk tending to $1$. The unrestricted asymptotic assertion allows the optimizers to be asymmetric at finite $n$.

## An entropy upper envelope over the entire parameter domain

Let $S=\sum X_i$ and take the prior $\Theta\sim\mathrm{Beta}(\alpha,\beta)$, $\alpha,\beta>0$. Put $t=\alpha+\beta$, $p=\alpha/t$, $N=n+t$, $A=\alpha+S$, $B=\beta+n-S$. The posterior is $\mathrm{Beta}(A,B)$. Write $v_S=\operatorname{Var}(\Theta\mid S)$. The beta identity $E[\Theta(1-\Theta)\mid S]=Nv_S$ and the tower property give
$$
 E v_S=\frac{E[\Theta(1-\Theta)]}{N}
       =\frac{t p(1-p)}{(t+1)(n+t)}
       =\frac{p(1-p)}{n+1+t+n/t}.
$$
Because the posterior is the same given $S$ or the full sample, the objective is $F_n(\alpha,\beta)=E[h(\mathrm{Beta}(A,B))]$. Gaussian maximum entropy and Jensen imply
$$
 F_n(\alpha,\beta)\le U_n(t,p)
 =\tfrac12\log\left(\frac{2\pi e\,p(1-p)}{n+1+t+n/t}\right).
$$
Its unique envelope maximizer is $t_0=\sqrt n,\ p_0=1/2$, by $t+n/t\ge2\sqrt n$ and $p(1-p)\le1/4$. The envelope tends to minus infinity when $t\to0$ or $t\to\infty$, uniformly over $p$, and when $p\to0,1$, uniformly over $t$. The objective is continuous by its finite sum over Beta-binomial outcomes. It is finite at the reference pair, so in either parameter class it attains its maximum on a nonempty compact upper level set.

## The reference prior nearly attains the envelope

For positive real $A,B\ge1$ and $N=A+B$, the exact Beta entropy (11) and standard log gamma and digamma estimates [DLMF (5.11.1)–(5.11.2)](https://dlmf.nist.gov/5.11) give
$$
 h(\mathrm{Beta}(A,B))
 =\tfrac12\log(2\pi e\,v_S)+O(A^{-1}+B^{-1}).
$$
In detail, substitute $\log\Gamma(x)=(x-\tfrac12)\log x-x+\frac12\log(2\pi)+O(x^{-1})$ and $\psi(x)=\log x-\frac1{2x}+O(x^{-2})$. The net logarithmic terms are $\frac12\log A+\frac12\log B-\frac32\log N$, and the constant is $\frac12\log(2\pi e)$. The variance is $AB/[N^2(N+1)]$, so replacing $AB/N^3$ costs $O(N^{-1})$. The constants in these estimates are uniform on $x\ge1$, by the stated asymptotics and continuity over bounded positive intervals.

Now take the symmetric pair $\alpha_0=\beta_0=\sqrt n/2$ and $\widehat p=A/N=E[\Theta\mid S]$. Let $W=(2\widehat p-1)^2$. Conditional Jensen and a beta integral give
$$
 EW^2 \le E(2\Theta-1)^4
  = \frac{3}{(t_0+1)(t_0+3)}
  = O(n^{-1}).
$$
For the integral, $Y=2\Theta-1$ has a density proportional to $(1-y^2)^{\alpha_0-1}$ on $[-1,1]$; the moment is $B(5/2,\alpha_0)/B(1/2,\alpha_0)$. Thus $P(W>1/4)=O(n^{-1})$, and on $W\le1/4$ we have $A,B\ge N/4$. On the complementary event $A,B\ge\alpha_0$. The expected remainder in the entropy expansion is therefore $O(n^{-1})$.


At the reference pair, $4(N+1)v_S=1-W$, and
$1-W=4\widehat p(1-\widehat p)\ge2\alpha_0/N=1/(\sqrt n+1)$.
The Taylor bound $|\log(1-W)+W|\le C W^2$ applies on $W\le1/4$. On the other event its left side is $O(\log(n+2))$, so
$$
 E\log(1-W)=-EW+O(\log(n+2)/n).
$$
Also $EW=O(n^{-1/2})$ by Cauchy–Schwarz, so $\log(1-EW)=-EW+O(n^{-1})$. The corresponding gap between $\log(Ev_S)$ and $E\log v_S$ is $O(\log(n+2)/n)$. Combining it with the expected Beta entropy expansion proves
$$
 0\le U_n(t_0,p_0)-F_n(\alpha_0,\beta_0)
       =O(\log(n+2)/n).
$$

## Localization of every entropy optimizer

Let $t_n,p_n$ be associated with any maximizing pair. The symmetric reference belongs to both parameter classes. Thus $0\le U_n(t_0,p_0)-U_n(t_n,p_n)\le O(\log(n+2)/n)$. Twice this envelope gap is exactly the sum of the two nonnegative terms
$$
 -\log(4p_n(1-p_n))+
 \log\!\left(\frac{n+1+t_n+n/t_n}{n+1+2\sqrt n}\right).
$$
Consequently $p_n\to1/2$ and $t_n+n/t_n-2\sqrt n=O(\log(n+2))$. Dividing by $\sqrt n$ gives $x_n+x_n^{-1}\to2$ for $x_n=t_n/\sqrt n>0$, which forces $x_n\to1$. In particular $\alpha_n,\beta_n\sim\sqrt n/2$. This argument does not assume uniqueness of the maximizer or use a stationary-point approximation outside the reference prior.

## Squared-error risk

The posterior mean for $(\alpha,\beta)$ is $(S+\alpha)/(n+t)$. Its risk at $\theta\in(0,1)$ is
$$
 R_{\alpha,\beta,n}(\theta)=
 \frac{n\theta(1-\theta)+(\alpha-t\theta)^2}{(n+t)^2}.
$$
At $(\sqrt n/2,\sqrt n/2)$ the risk is the constant $n/(4(n+\sqrt n)^2)$. This estimator is Bayes under its proper Beta prior on $(0,1)$; a constant Bayes risk over the parameter space equals the minimax risk, since any rule's worst risk bounds its Bayes risk below. For every entropy-maximizing sequence just proved, $n R_{\alpha_n,\beta_n,n}(\theta)$ converges uniformly for $\theta\in(0,1)$ to $\theta(1-\theta)+(1/2-\theta)^2=1/4$, by the coefficient limits. The exact minimax risk has the same limit after multiplication by $n$.

## Prior scope and reusable estimate

The source's Proposition 5.1 and Remark 5.2 discuss fixed-prior large-$n$ entropy and suggest concentration at minimum Fisher information. They do not provide the $o(n^{-1/2})$ error comparison for the optimizing $n$-dependent beta family. Figure 1 and the paragraphs following Figure 2 report numerical maximization and the classical equalizer rule (Wasserman, 2004). The equalizer calculation alone does not locate the entropy maximizer. Bounded searches by title, author, criterion and the exact binomial/Beta shape scaling in journals, preprint services and indexed GitHub/Lean found no same-scope proof. Reusable estimate: if the exact mean posterior variance gives a globally optimized entropy envelope, it suffices to bound its deficit at one legal reference prior below the first scale at which the envelope distinguishes competing parameter regimes. Here the deficit is $O(\log n/n)$ and the concentration tradeoff is of order $n^{-1/2}$.
