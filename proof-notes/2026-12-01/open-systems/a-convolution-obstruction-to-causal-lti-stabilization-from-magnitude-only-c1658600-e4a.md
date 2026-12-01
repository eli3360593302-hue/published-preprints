# A convolution obstruction to causal LTI stabilization from magnitude only

[Research question card](../../../problems/open-systems/a-convolution-obstruction-to-causal-lti-stabilization-from-magnitude-only-c1658600-e4a.md)

## Original problem

Consider the scalar discrete-time system x_{t+1}=x_t+u_t+w_t and y_t=|x_t| for t=0,1,2,..., where x_t,u_t,w_t are real numbers and the controller observes only y_t. Admissible controls are causal: u_t=mu_t(y_0,...,y_t,u_0,...,u_{t-1}). Proportional feedback cannot stabilize this system, but a nonlinear causal controller is known to satisfy sum_{t=0}^N(x_t^2+u_t^2) <= 16 sum_{t=0}^N w_t^2+beta(x_0) for every integer N>=0, every x_0 in R, and every real disturbance sequence, with a finite real-valued bias function beta accounting for the initial state. Does there exist any finite-dimensional linear time-invariant output-feedback controller driven by y_t that stabilizes the origin for arbitrary x_0 in R in the disturbance-free case w_t=0 for every t>=0, or is stabilization by this controller class impossible?

[Abstract](https://arxiv.org/abs/2312.05156)

## Result

Suppose both initial conditions $x_0^+=1$ and $x_0^-=-1$ converge to zero. For each sign use the series $X_\pm(z)=\sum_{t\ge0}x_t^\pm z^t$, $Y_\pm(z)=\sum_{t\ge0}|x_t^\pm|z^t$, $U_\pm(z)=\sum_{t\ge0}(x_{t+1}^\pm-x_t^\pm)z^t$. Each has bounded coefficients and converges absolutely for $|z|<1$. Write $H(z)=\sum_{j\ge0}h_jz^j$ as a **formal** series only. Convolution gives $U_\pm=HY_\pm$ as formal series, so commutativity and associativity give

$$
U_+Y_-=U_-Y_+.
$$

The two products have identical coefficients and genuinely converge on the disk. Thus for every $0<r<1$, $U_+(r)/Y_+(r)=U_-(r)/Y_-(r)$, as $Y_\pm(r)\ge1$. In particular the two $U$ values cannot have opposite signs. This uses no assumption that $H$ itself converges on the disk.

## Proof and verification

**Scope.** 原论文一维离散积分器，无扰动，任意实初态，控制器由历史幅值驱动。可排除任何线性时不变因果卷积，即使无限记忆或脉冲响应无增长界；尤其包括所有有限维 LTI 控制器。

Olle Kjellqvist, *Minimax dual control with finite-dimensional information state*, L4DC 2024, PMLR 242, p.300, §1 item 2 and (1)–(3), [published paper](https://proceedings.mlr.press/v242/kjellqvist24a/kjellqvist24a.pdf#page=2), [arXiv:2312.05156v2](https://arxiv.org/html/2312.05156v2#S1). The conjecture denies existence of a finite-dimensional LTI controller. It suffices to rule out mere asymptotic attractivity for both initial signs in the zero-disturbance dynamics. We do so.

## Proof

Write the plant as $x_{t+1}=x_t+u_t$, $y_t=|x_t|$. A causal LTI map from the scalar observations to the scalar actions has real coefficients $h_j$ with
\[
u_t=\sum_{j=0}^t h_jy_{t-j}.
\]
Indeed, on any finite input prefix, linearity gives superposition of the impulse responses, and shift invariance makes their coefficients depend on lag. In particular the finite-state realization $\xi_{t+1}=A\xi_t+B y_t$, $u_t=C\xi_t+D y_t$ has $h_0=D$ and $h_j=CA^{j-1}B$ for $j\ge1$, with zero controller initialization. This is the homogeneous input–output meaning in the conjecture. A fixed initialization that contributes no zero-input output (as required for the zero plant trajectory to be an equilibrium) gives the same map. In the causal LTI class the initialization is chosen before measurements, or equivalently the induced map on entire input histories commutes with one-step zero-padded delay. A rule that initializes the controller state using the first measured value can produce a time-varying input–output map even with constant state-space matrices. Such a rule is in this class only if its induced map really is delay equivariant.

Suppose both initial conditions $x_0^+=1$ and $x_0^-=-1$ converge to zero. For each sign use the series $X_\pm(z)=\sum_{t\ge0}x_t^\pm z^t$, $Y_\pm(z)=\sum_{t\ge0}|x_t^\pm|z^t$, $U_\pm(z)=\sum_{t\ge0}(x_{t+1}^\pm-x_t^\pm)z^t$. Each has bounded coefficients and converges absolutely for $|z|<1$. Write $H(z)=\sum_{j\ge0}h_jz^j$ as a **formal** series only. Convolution gives $U_\pm=HY_\pm$ as formal series, so commutativity and associativity give
\[
U_+Y_-=U_-Y_+.
\]
The two products have identical coefficients and genuinely converge on the disk. Thus for every $0<r<1$, $U_+(r)/Y_+(r)=U_-(r)/Y_-(r)$, as $Y_\pm(r)\ge1$. In particular the two $U$ values cannot have opposite signs. This uses no assumption that $H$ itself converges on the disk.

The plant gives
\[
r U_\pm(r)=(1-r)X_\pm(r)-x_0^\pm.
\]
For a sequence converging to zero, $(1-r)\sum_{t\ge0}x_tr^t\to0$ as $r\uparrow1$: for any $\varepsilon>0$ fix a tail on which $|x_t|\le\varepsilon$; its normalized series is at most $\varepsilon$, and the normalized finite prefix vanishes. Hence $U_+(r)\to -1$ and $U_-(r)\to 1$, which contradicts the equal-sign consequence of convolution. This proves the conjecture even for infinite-dimensional real causal LTI maps in the stated sense.

The proof's mechanism is the pair of box-free positive observation series: at any real discount the common linear filter must give the same sign to discounted input totals. Successful stabilization of opposite initial states demands opposite signs in the limit. No assumed summability of the undiscounted observation histories, state of the controller, or stability of its autonomous matrix enters.

## Scope and v2 lineage

This version replaces v3757 after independent audit a3148. The accepted proof is carried over unchanged. The last sentence of the original realization paragraph has been repaired: if a fixed linear rule sets $\xi_0=K y_0$, the additional output $CA^tK y_0$ acts only on the first input sample. Delay equivariance with zero-padded histories then forces $CA^tK=0$ for every $t$. In particular the source's time-varying two-step example cannot be converted into a causal LTI map by hiding the first-time step in initialization. The assertion is solely about the input–output LTI class explicitly named by the source; existence of time-varying stabilization is already admitted in its §1 footnote.

## Priority and scope

Source checked against the conference publication, its arXiv v2 §1, author's Lund research output and 2024 doctoral abstract. The closest exact-system successor found is Hansson–Kjellqvist, *Magnitude-Feedback Control: A Study on Integrator Stabilization*, MTNS 2024, Tuesday session TuPM_LH.1, [conference abstract, printed p.52](https://mtns2024.eng.cam.ac.uk/wp-content/uploads/2024/08/MTNS2024_Final_Programme.pdf#page=54). Their accessible primary abstract declares a partial result ruling out strong stabilization (a stable controller), and explicitly leaves the general conjecture as motivation. A public full note was not located in title/author searches. The present proof allows unstable/infinite impulse responses, so its full scope does not follow merely from the stable-controller partial result. Exact-title/ePrint, subsequent author, equivalent-input, GitHub/Lean searches returned no same-scope proof. The nonlinear adaptive controller and the time-varying linear controller in the original remain admissible in their distinct classes.
