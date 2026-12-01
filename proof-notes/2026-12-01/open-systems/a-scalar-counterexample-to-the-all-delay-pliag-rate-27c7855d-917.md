# A scalar counterexample to the all-delay PLIAG rate

[Research question card](../../../problems/open-systems/a-scalar-counterexample-to-the-all-delay-pliag-rate-27c7855d-917.md)

## Original problem

Let Q be a nonempty closed convex subset of R^d with nonempty interior, let w:R^d->(-infinity,infinity] be a Legendre function with Q=closure(dom w), and define D_w(y,x)=w(y)-w(x)-<nabla w(x),y-x> for y in dom w and x in rint(dom w). For Phi(x)=sum_{n=1}^N f_n(x)+h(x), with nonempty compact minimizer set X and optimum Phi^*, consider the PLIAG iterates x_{k+1}=argmin_{x in Q}{h(x)+sum_{i in I_k}f_i(x)+<sum_{j in J_k}nabla f_j(x_{k-tau_k^j}),x>+(1/alpha)D_w(x,x_k)}, where J_k is a nonempty subset of {1,...,N}, I_k is its complement, x_k=x_0 in rint(dom w) for k<0, and every delay tau_k^n lies in {0,...,tau}, with tau a nonnegative integer that is their smallest common upper bound. Assume B1: each f_n is proper lsc convex, dom w is contained in dom f_n, f_n is differentiable on rint(dom w), and L_n w-f_n is convex there for some L_n>0; B2: dom h intersects rint(dom w) and h is subdifferentiable on that intersection; B3: Phi(y)-Phi^* >= mu inf_{z in X}D_w(z,y) for every y in rint(dom w), for some mu>0; and B4: if tau>0, there is a monotonically increasing ell with ell(1)=1 such that D_w(v_k,v_j)<=ell(k-j)sum_{i=j}^{k-1}D_w(v_{i+1},v_i) for every sequence in rint(dom w) and all j>=1, k>j+1. Set L=max_{k>=0}sum_{j in J_k}L_j, Q=L/mu, alpha_0=(((1+(mu/L)/ell(tau+1))^(1/(tau+1))-1)/mu), and Gamma_alpha(x)=Phi(x)-Phi^*+(1/alpha)inf_{z in X}D_w(z,x). Can one prove, for alpha=alpha_0 and every tau>=0, the stronger PIAG-type function-value estimate Phi(x_k)-Phi^* <= (1-1/(49 Q(tau+1)))^k Gamma_{alpha_0}(x_0) for every k>=0, rather than only the established bound Gamma_{alpha_0}(x_k) <= (1-1/((ell(tau+1)Q+1)))^k Gamma_{alpha_0}(x_0)?

[Section 4](https://arxiv.org/abs/1711.01136)

## Result

The fixed step $\alpha=\alpha_0$ and assumptions B1–B4 in the public question following (18) in arXiv v1, equivalently (4.11) in v3. The bound fails even for a Euclidean scalar quadratic, $Q=L/\mu=1$, and the maximum permitted delay used at every update. It fails for all sufficiently large iterations for every $\tau\ge195$ in this example, even with any finite replacement for the prefactor.

## Proof and verification

**Scope.** The fixed step \(\alpha=\alpha_0\) and assumptions B1–B4 in the public question following (18) in arXiv v1, equivalently (4.11) in v3. The bound fails even for a Euclidean scalar quadratic, \(Q=L/\mu=1\), and the maximum permitted delay used at every update. It fails for all sufficiently large iterations for every \(\tau\ge195\) in this example, even with any finite replacement for the prefactor.

## Original question and witness

[Zhang–Dai–Guo–Peng, arXiv v1](https://arxiv.org/html/1711.01136v1), remarks after Theorem 1, ask whether (18) holds for arbitrary nonnegative delay under their modified assumptions. The [last arXiv v3](https://arxiv.org/html/1711.01136v3) repeats the question in §4 after (4.11), with the same exponent \(1-1/[49Q(\tau+1)]\) and initial Lyapunov value \(\Gamma_{\alpha_0}(x_0)\), using the step defined in (4.5). The universal quantifier includes condition number one and all large delays. The initial prehistory and the advertised step are retained exactly.

Use \(\mathcal Q=\mathbb R\), \(N=1\), \(f_1(x)=w(x)=x^2/2\), \(h=0\), \(J_k=\{1\}\), \(I_k=\varnothing\), \(x_j=1\) for every \(j\le0\), and \(\tau_k^1=\tau\) for all \(k\ge0\). Thus the delay bound has the actual value \(\tau\). The everywhere finite strictly convex smooth quadratic \(w\) is Legendre. Assumption B1 holds with \(L_1=1\), since \(L_1w-f_1=0\). Assumption B2 holds on all of \(\mathbb R\). The unique minimizer is zero, \(\Phi^*=0\), and \(D_w(0,x)=x^2/2=\Phi(x)\), so B3 holds with \(\mu=1\). Under B4 one can use \(\ell(j)=j\), since the squared displacement between any two points on a path of \(j\) steps is bounded by \(j\) times the sum of squared step lengths by Cauchy–Schwarz. Hence \(L=\mu=Q=1\).

Write \(m=\tau+1\), \(a=\alpha_0=(1+1/m)^{1/m}-1\). For \(m>1\), strict concavity gives \(0<a<1/m^2\). The exactly minimized subproblem gives
\[
x_{k+1}=x_k-a\,x_{k-\tau}.
\]
The parameter \(a\) is fixed by the question, not optimized over this witness.

## Lower rate by an invariant ratio

Let \(q=1-2a\). For \(m\ge196\), \(q>0\) and Bernoulli's inequality gives \(q^\tau\ge1-2a\tau>1/2\). The prehistory is positive and satisfies \(x_{j+1}\ge qx_j\) for \(j<0\). If all preceding one-step inequalities hold through \(x_k\), they imply \(x_k\ge q^\tau x_{k-\tau}>0\). The recursion now gives
\[
x_{k+1}\ge (1-aq^{-\tau})x_k\ge(1-2a)x_k=qx_k .
\]
Induction proves \(x_k\ge q^k\) for all \(k\ge0\). In particular, with \(r=1-1/(49m)\),
\[
q^2=1-4a+4a^2>1-\frac4{m^2}\ \ge\ 1-\frac1{49m}=r\qquad (m\ge196).
\]
The original right-hand side is \(r^k(1+1/a)/2\), whereas \(\Phi(x_k)\ge q^{2k}/2\). Their ratio is bounded below by \((q^2/r)^k/(1+1/a)\), which diverges. One explicit setup uses exactly \(\tau=195\) at every iteration. More generally the witness rules out any uniform exponent improvement of order \(1/(\tau+1)\) with a positive constant kept fixed at this prescribed step when \(Q=1\).

## Relationship to the published rates

This lower bound is consistent with the original Theorem 4.2 exponent at its step \(\alpha_0\), whose gap is of order \(1/(\tau+1)^2\) in the example. The earlier [Vanli–Gurbuzbalaban–Ozdaglar, arXiv:1611.08022](https://arxiv.org/abs/1611.08022) proves the order \(Q(\tau+1)\) complexity of Euclidean PIAG using a different step choice. It does not assert that complexity for the fixed Bregman step of the public question. No claim is made here about whether a different step prescription can attain the desired rate under B1–B4.

The [journal landing page](https://pubsonline.informs.org/doi/abs/10.1287/moor.2019.1047) and [Dai's publications page](https://lsec.cc.ac.cn/~dyh/publication.html) identify the full cited journal article; full journal text was not independently available, so the source comparison is grounded in arXiv v1 and v3. Searches by DOI, author names, Eq. (4.11), \(49Q\), the exact PLIAG title, and GitHub/Lean language found forward performance results but no same-step refutation of the public question. The bounded check does not establish global priority.
