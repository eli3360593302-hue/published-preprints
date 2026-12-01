# Exact Gaussian mixture NPMLE also misses the parametric chi-square rate at an infinite-support truth

[Research question card](../../../problems/open-systems/exact-gaussian-mixture-npmle-also-misses-the-parametric-chi-square-rate-at-an-infinite-s-14604b17-da0.md)

## Original problem

Fix integers d >= 1 and b in {0,...,d}, a bounded parameter set Theta subseteq R^b x (0,infinity)^(d-b), and the product Gaussian/Poisson mixture model p_theta(x)=product_{l=1}^d p_{theta_l}(x_l), where p_{theta_l}(x_l)=(2pi)^(-1/2)exp(-(x_l-theta_l)^2/2) for 1 <= l <= b and p_{theta_l}(x_l)=theta_l^{x_l}exp(-theta_l)/x_l! for b+1 <= l <= d, with the corresponding product Lebesgue/counting base measure. For every probability measure g_0 supported on Theta that is not discrete with finitely many support points, if X_1,...,X_n are i.i.d. from f_{g_0}(x)=integral_Theta p_theta(x) dg_0(theta) and hat g is an exact maximizer over all probability measures g supported on Theta of ell_n(f_g)=sum_{i=1}^n log f_g(X_i), does the exact NPMLE satisfy n chi^2(f_{hat g},f_{g_0})=O_P(1), where chi^2(f,f_{g_0})=integral (f/f_{g_0}-1)^2 f_{g_0} dmu?

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Remark 2.3 (Nonparametric behavior when g0 is not finitely discrete); quote: "However, this statement does not preclude the possibility that the NPMLE itself may still achieve a parametric rate."](https://arxiv.org/abs/2604.12087)

## Result

Let $B_n(x)=\sqrt n(\mathbb P_n((-\infty,x])-P_0((-\infty,x]))$ and $F_0$ be the true cdf. Integration by parts applies pathwise to differences of these bounded $C^1$ scores, with boundary terms zero. Moreover

$$
\mathbb E|B_n(x)|\le\sqrt{F_0(x)(1-F_0(x))},
$$

whose integral over $\mathbb R$ is finite by Gaussian tails and the bounded shift. Hence on a fixed compact interval the product of the uniform derivative difference and the tight random variable $\int |B_n|$ tends to zero in probability. Outside large compact intervals the uniform derivative bound times the integral of $|B_n|$ has uniformly small expectation. This proves

$$
\sqrt n(\mathbb P_n-P_0)\big[s_a(\hat g,\cdot)-s_a(g_0,\cdot)\big]=o_{\mathbb P}(1). \tag{2}
$$

## Proof and verification

Original public question: [Zhang–Volgushev, arXiv:2604.12087v1, Remark 2.3](https://arxiv.org/html/2604.12087v1#S2). They distinguish the existence of high-likelihood nonparametric-rate fits from the possibility of a parametric rate at the *exact* maximizer. For the univariate unit-variance Gaussian location family constrained to $[-1,1]$, for every fixed $g_0$ on that interval with infinite support,
$$
 n\,\chi^2(f_{\hat g_n},f_{g_0})\ \longrightarrow\ \infty
 \quad\text{in probability}
$$
for every measurable choice of exact maximizers. In particular take the uniform distribution on $[-1,1]$ to contradict the universal parametric-rate possibility in the original Gaussian/Poisson class.

## Exact score identity at any maximizer

Write $f_{a g}(x)=\int a(t)\varphi(x-t)\,dg(t)$, $f_g=f_{1g}$, $P_0=f_{g_0}\,dx$, $\mathbb P_n=n^{-1}\sum_{i=1}^n\delta_{X_i}$. For continuous bounded $a$ on the parameter interval let
$$
 s_a(g,x)=f_{a g}(x)/f_g(x).
$$
For each optimizer $\hat g$, the submodel $dg_u=(1+u(a-\hat g(a)))d\hat g$ is feasible for both signs of sufficiently small $u$ and has total mass one. Differentiating its finite sample log likelihood at zero gives
$$
 \mathbb P_n s_a(\hat g,\cdot)=\hat g(a)
 =\int s_a(\hat g,x) f_{\hat g}(x)\,dx. \tag{1}
$$
This follows from perturbing the weights actually present at the optimizer, for every bounded continuous $a$; it does not assume the estimate carries the true support.

The set of mixing probabilities on $[-1,1]$ is weakly compact and $g\mapsto f_g(x)>0$ is continuous. The likelihood is continuous, so exact maxima exist. Uniformly in $g$, $|\log f_g(x)|\le C(1+x^2)$, by the pointwise upper and lower bounds from the minimum and maximum of $\varphi(x-t)$ on the interval. Thus $\log f_g$ obeys a uniform strong law: for a shrinking weak neighborhood of any $g$, the pointwise supremum of the difference from $\log f_g$ tends to zero by continuity, with integrable envelope. Use finite covers from compactness and the strong law on the upper/lower envelopes at each of countably many required accuracies. The unique population maximizer is $g_0$, by KL and injectivity of Gaussian convolution (the characteristic function of the Gaussian never vanishes). It follows that all exact maximizers converge weakly to $g_0$, almost surely.

## Replace the random score in the empirical process

For each fixed $a$, $s_a(g,\cdot)$ is uniformly bounded by $\|a\|_\infty$, and its derivative is the covariance of $a(t)$ and $t$ under the tilted mixing probability with density proportional to $\varphi(x-t)$ relative to $g$. Its absolute value is at most $2\|a\|_\infty$, uniformly in $g,x$. Pointwise $s_a(\hat g,x)\to s_a(g_0,x)$ by weak mixing consistency, so the convergence also holds in $L^2(P_0)$ by boundedness. The same quotient-of-integrals formula for the derivative gives uniform derivative convergence on each compact $x$-interval from joint continuity in $(g,x)$ and the positive denominator.

Let $B_n(x)=\sqrt n(\mathbb P_n((-\infty,x])-P_0((-\infty,x]))$ and $F_0$ be the true cdf. Integration by parts applies pathwise to differences of these bounded $C^1$ scores, with boundary terms zero. Moreover
$$
 \mathbb E|B_n(x)|\le\sqrt{F_0(x)(1-F_0(x))},
$$
whose integral over $\mathbb R$ is finite by Gaussian tails and the bounded shift. Hence on a fixed compact interval the product of the uniform derivative difference and the tight random variable $\int |B_n|$ tends to zero in probability. Outside large compact intervals the uniform derivative bound times the integral of $|B_n|$ has uniformly small expectation. This proves
$$
 \sqrt n(\mathbb P_n-P_0)\big[s_a(\hat g,\cdot)-s_a(g_0,\cdot)\big]=o_{\mathbb P}(1). \tag{2}
$$

## Arbitrarily many empirical Gaussian coordinates are forced into the chi-square error

For any $k$, the centered first $k$ nonconstant polynomials on $[-1,1]$ are linearly independent in $L^2(g_0)$, since $g_0$ has infinite support. Signed Gaussian convolution is injective, so their $s_a(g_0,\cdot)$ are also linearly independent in $L^2(P_0)$. They have zero means. Choose linear combinations $a_1,\ldots,a_k$ giving centered orthonormal scores $s_{a_j}(g_0,\cdot)$.

Let $v_n=\sqrt n(f_{\hat g}/f_{g_0}-1)$ in $L^2(P_0)$. This norm is finite since the ratio is bounded by $e^{2|x|+1/2}$ for mixing on $[-1,1]$. By (1)–(2) and the multivariate CLT the vector
$$
 Y_{nj}=\langle v_n,s_{a_j}(\hat g,\cdot)\rangle
       =\sqrt n(\mathbb P_n-P_0)s_{a_j}(\hat g,\cdot)
 \quad(j=1,\ldots,k)
$$
converges in law to $N_k(0,I)$. The Gram matrix $G_n$ of the $k$ estimated scores in $L^2(P_0)$ converges to $I_k$. On the event it is invertible, the squared norm of the projection of $v_n$ onto their span is $Y_n^{\mathsf T}G_n^{-1}Y_n\le\|v_n\|_2^2$. The event has probability tending to one, and this projected squared norm (zero on the exceptional event) converges to $\chi^2_k$. Thus for every $C>0$ and every $k$,
$$
 \liminf_n\mathbb P\big(n\chi^2(f_{\hat g},f_{g_0})>C\big)\ge\mathbb P(\chi^2_k>C).
$$
Let $k\to\infty$; the last probability tends to one, proving the claim.

## Range and related work

The source’s Theorem 2.1(2) controls a supremum over high-likelihood fits and does not bound the exact optimizing fit from below. The new obligation here is the estimator-specific identity (1) and stochastic replacement (2) for each of arbitrarily many tilt scores. [Lambert–Tierney (1984)](https://doi.org/10.1214/aos/1176346726), as discussed in the source’s Remark 2.5, proves efficiency for finite coordinates in a mixed-Poisson setting with additional assumptions. [Van de Geer (1997)](https://www.cambridge.org/core/journals/esaim-probability-and-statistics/article/abs/asymptotic-normality-in-mixture-models/51227355F8BAFB2C7EB9436323BCB4EC) develops efficiency of suitable NPMLE linear functionals. The proof here uses the full family of bounded polynomial tilts in the univariate Gaussian model and a direct empirical cdf bound. The later [arXiv:2610.40566](https://arxiv.org/abs/2610.40566) concerns fitted component counts and cites the known parametric regime for a finitely supported truth; this is a different statistic.
