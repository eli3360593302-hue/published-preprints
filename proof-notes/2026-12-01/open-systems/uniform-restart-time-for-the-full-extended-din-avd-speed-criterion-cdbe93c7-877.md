# Uniform restart time for the full extended DIN–AVD speed criterion

[Research question card](../../../problems/open-systems/uniform-restart-time-for-the-full-extended-din-avd-speed-criterion-cdbe93c7-877.md)

## Original problem

For every fixed α,β>0, μ,L>0 and extended-speed parameter λ∈[0,1] with 2αλ>1, is the restart time T^λ(z)=inf{t>0: v·v′+(λα/t)||v||²≤0} uniformly bounded across all n, C² μ-strongly convex L-smooth potentials and nonstationary lazy initial states z, for the original DIN-AVD ODE with exact Hessian damping?

Same finite-dimensional C² class, β>0 as in Proposition 2, all legal λ≤1 including λ=1; no replacement by β=0 or by genuine objective directional restart.

[§5 Remark 1 and §8 first open question (NOT sharp Q #23383)](https://arxiv.org/abs/2506.11267v3)

## Result

Choose a fixed $h>0$ below the paper's $\tau_2$, e.g. $h=\tau_2/2$, where $H(\tau_2)=1/2$ for its $H(t)=1-\beta Lt/(\alpha+2)-Lt^2/[2(\alpha+3)]$. Put $r=x-x_*, B(t)=\alpha I/t+\beta\nabla^2\phi(x(t))$, $M=\alpha/h+\beta L$. At $t\ge h$, $\beta\mu I\le B(t)\le MI$. For every time, the mechanical energy $E=\phi(x)-\phi(x_*)+\|v\|^2/2$ satisfies $E'=-\langle v,Bv\rangle\le0$ and extends continuously to $E(0)=\phi(z)-\phi(x_*)$. Let

$$
\delta=\min\!\left(\sqrt{\mu}/2,\frac{\beta\mu}{2(1+M^2/(2\mu))}\right),\qquad
\kappa=\frac23\min(\beta\mu,\delta\mu/L),\qquad
W=E+\delta\langle r,v\rangle.
$$

The strong-convexity energy bound gives $|\langle r,v\rangle|\le E/\sqrt\mu$, hence $E/2\le W\le3E/2$. Differentiate for $t\ge h$, use $\langle r,\nabla\phi(x)\rangle\ge\mu\|r\|^2$, and apply $M\|r\|\|v\|\le\mu\|r\|^2/2+M^2\|v\|^2/(2\mu)$. This yields

$$
W'\le-(\beta\mu/2)\|v\|^2-(\delta\mu/2)\|r\|^2\le-\kappa W,
$$

where the last step uses $E\le L\|r\|^2/2+\|v\|^2/2$. Therefore

$$
\|v(t)\|^2\le6E(0)e^{-\kappa(t-h)}
\le(3/\mu)\|\nabla\phi(z)\|^2 e^{-\kappa(t-h)}.
$$

The last step is the original strong-convexity PL bound. No directionwise commutation or differentiability of the Hessian is used.

## Proof and verification

**Original.** Maulén–Guo–Peypouquet arXiv:2506.11267v3 §5 Remark 1 and the first open question of §8. With \(\alpha,\beta>0\), \(0<\mu\le L<\infty\), the original lazy DIN–AVD trajectory starts at \(x(0)=z\ne x_*,v(0)=0\) and satisfies \(x'=v,\ v'=-(\alpha/t)v-\beta\nabla^2\phi(x)v-\nabla\phi(x)\). The objective is \(C^2\), \(\mu\)-strongly convex with \(L\)-Lipschitz gradient. The original event is \(T^\lambda(z)=\inf\{t>0:\langle v,v'\rangle+(\lambda\alpha/t)\|v\|^2\le0\}\), for \(\lambda\in[0,1]\). The paper asks whether the supremum is finite in the range \(2\alpha\lambda>1\) missing from Proposition 2. It is uniformly finite over the entire class, simultaneously for all \(\lambda\in[0,1]\) and all dimensions.

## Uniform upper bound on the actual velocity

Choose a fixed \(h>0\) below the paper's \(\tau_2\), e.g. \(h=\tau_2/2\), where \(H(\tau_2)=1/2\) for its \(H(t)=1-\beta Lt/(\alpha+2)-Lt^2/[2(\alpha+3)]\). Put \(r=x-x_*, B(t)=\alpha I/t+\beta\nabla^2\phi(x(t))\), \(M=\alpha/h+\beta L\). At \(t\ge h\), \(\beta\mu I\le B(t)\le MI\). For every time, the mechanical energy \(E=\phi(x)-\phi(x_*)+\|v\|^2/2\) satisfies \(E'=-\langle v,Bv\rangle\le0\) and extends continuously to \(E(0)=\phi(z)-\phi(x_*)\). Let
\[
\delta=\min\!\left(\sqrt{\mu}/2,\frac{\beta\mu}{2(1+M^2/(2\mu))}\right),\qquad
\kappa=\frac23\min(\beta\mu,\delta\mu/L),\qquad
W=E+\delta\langle r,v\rangle.
\]
The strong-convexity energy bound gives \(|\langle r,v\rangle|\le E/\sqrt\mu\), hence \(E/2\le W\le3E/2\). Differentiate for \(t\ge h\), use \(\langle r,\nabla\phi(x)\rangle\ge\mu\|r\|^2\), and apply \(M\|r\|\|v\|\le\mu\|r\|^2/2+M^2\|v\|^2/(2\mu)\). This yields
\[
W'\le-(\beta\mu/2)\|v\|^2-(\delta\mu/2)\|r\|^2\le-\kappa W,
\]
where the last step uses \(E\le L\|r\|^2/2+\|v\|^2/2\). Therefore
\[
\|v(t)\|^2\le6E(0)e^{-\kappa(t-h)}
\le(3/\mu)\|\nabla\phi(z)\|^2 e^{-\kappa(t-h)}.
\]
The last step is the original strong-convexity PL bound. No directionwise commutation or differentiability of the Hessian is used.

## Return to the first event, including p>1

If \(T^\lambda(z)\le h\) there is nothing to prove. Otherwise the sign of the criterion strictly before the first event makes \(t^p\|v(t)\|^2\) nondecreasing on \([h,T^\lambda(z))\), with \(p=2\alpha\lambda\). Source Proposition 1 Eq. (9) gives \(\|v(h)\|^2\ge A\|\nabla\phi(z)\|^2\), with \(A=[h(2-1/H(h))/(\alpha+1)]^2>0\). Since \(\nabla\phi(z)\ne0\) and \(p\le2\alpha\), at each \(h\le t<T^\lambda(z)\) it follows that
\[
 A(h/t)^{2\alpha}\le(3/\mu)e^{-\kappa(t-h)}.
\]
For an explicit uniform cutoff, set \(P=2\alpha\) and \(D=\frac{3e^{\kappa h}}{\mu A h^P}(2P/(e\kappa))^P\). The ratio of right to left is at most \(D e^{-\kappa t/2}\), since the maximum of \(t^P e^{-\kappa t/2}\) is \((2P/(e\kappa))^P\). At \(t=\max(h,(2/\kappa)\log(2D))\) that bound is at most \(1/2\). Thus the first event must occur by that time. This uses the same trajectory and endpoint as the source, even when the event set might initially be empty.

For their \(\beta>0\) model, \(\lambda=1\) is covered. The original lower bound on restart time holds for \(\lambda\in[0,1]\) by their Lemma 2 and monotonicity in \(\lambda\). The same uniform positive decrease proof (Proposition 3 at any fixed time below that lower bound and \(\tau_2\)) applies since \(\alpha(1-\lambda)\ge0,\beta\mu>0\). Hence the proper-scheme linear convergence conclusion also extends over all \(\lambda\in[0,1]\). At \(\beta>0\), \(\lambda=1\) is their extended speed rule, while the identity with a literal function-value restart is the separate \(\beta=0\) observation. The proof does not extend to \(\beta=0\), where the time-independent coercive damping vanishes.

**Source status and boundary.** In April 2026 v3 still states the exact question, and Peypouquet's publications page lists v3 as preprint. Guo–Maulén–Peypouquet arXiv:2412.06691 / Commun. Optim. Theory 2026 and Maulén–Peypouquet JOTA 2023 study the vanilla speed event or a different constant-coefficient dynamics. arXiv:2610.26546 uses discrete gradient restart, not this event. Exponential energy estimates are a standard strict Lyapunov method; its useful application here is comparing the actual velocity to the positively normalized pre-event polynomial lower bound, after paying the singular entry time. Exact-title, author, GitHub and Lean lookups did not locate the same uniform extension. The separate optimal value of \(Q\) in §8 (#23383) is not addressed.
