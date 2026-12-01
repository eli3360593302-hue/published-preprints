# Strict concentration monotonicity of the coupled stick-breaking divergence

**Independently checked answer**

## Original problem

Fix theta>0 and a non-atomic base probability measure P_0. For each beta>0, let nu be a Dirichlet process with concentration parameter beta and base distribution Be(1,theta), and, conditionally on nu, let (v_n)_{n>=1} be iid with law nu. Using common iid P_0-distributed atoms (z_n)_{n>=1}, define P_beta=sum_{n>=1} v_n prod_{j<n}(1-v_j) delta_{z_n}. In the coupled geometric baseline, set v=v_1 and define P'=sum_{n>=1} v(1-v)^{n-1} delta_{z_n}. If D_theta(beta)=E[D_KL(P_beta||P')], equivalently D_theta(beta)=sum_{n>=1} sum_{pi in P([n])} F_theta(pi)p_beta(pi) as in Lemma exp_exch_sbp, prove or disprove that for every 0<beta_1<beta_2, D_theta(beta_1)<=D_theta(beta_2).

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 4.1, Dirichlet-driven length variables; quote: "For example, at first sight and based on our intuition and knowledge on the behaviour of the exchangeable stick-breaking processes, we conjecture that the expectation is monotonically increasing with respect to β for fixed θ. Of course, proving this statement is certainly not trivial."](https://arxiv.org/abs/2308.11868)

## Result

For every $\theta>0$ in the source's coupled model, $D_\theta(\beta)=\mathbb E D_{\rm KL}(P_\beta\|P')$ is finite, continuous and strictly increasing for all $\beta>0$. It tends to zero as $\beta\downarrow0$ and to $\theta/(\theta+1)$ as $\beta\uparrow\infty$. In particular the finite-$\beta$ upper bound in the adjacent numbered conjecture is strict.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
