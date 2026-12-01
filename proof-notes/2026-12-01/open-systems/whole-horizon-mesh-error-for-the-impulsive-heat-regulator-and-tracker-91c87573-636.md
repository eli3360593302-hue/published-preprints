# Whole-horizon mesh error for the impulsive heat regulator and tracker

[Research question card](../../../problems/open-systems/whole-horizon-mesh-error-for-the-impulsive-heat-regulator-and-tracker-91c87573-636.md)

## Original problem

Derive quantitative optimal-state and control errors for the genuinely time-impulsive and genuinely held approximations to the original internally controlled heat tracking on the infinite horizon; identify the associated infinite-horizon regulator value and feedback errors where applicable.

Bounded smooth domain, Dirichlet heat flow with positive spectral gap, original localized bounded control port and L2 volume and control costs, prescribed arbitrary L2 initial state. Infinite-horizon prescribed tracking reference must have finite energy for the unrenormalized objective. Same start-after-one-cell impulse grid and reconstruction as the source; physical state evolution exactly retained.

[Trélat–Wang–Zhang 15M1040670 §1.4 Impulse Riccati theory, pp.2795–2796; arXiv:1509.05932v1 p.9. The explicit following step asks state and control approximation error, with adjacent sampled-data statement as a second branch of the same mesh comparison.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=10)

## Result

On the full time half-line, the original heat tracking objective with a bounded interior actuator and arbitrary initial energy state has finite cost exactly for square-integrable tracking references. For those references, the original reconstruction of the optimal impulse control has an $O(h^{1/2})$ $L^2$ error from the omitted initial cell and an $O(h)$ error elsewhere. The actual impulsive state has $O(h)$ error in both $L^2_t L^2_x$ and $L^\infty_tL^2_x$, and the optimal value has $O(h)$ error. The actual held optimum has $O(h)$ control error and $O(h^2)$ volume state and value errors. The displayed global orders are sharp in the full-actuator scalar Dirichlet mode. For the autonomous regulator ($y_d=0$) the impulsive Riccati operator and the optimal gain per unit mesh length have sharp $O(h)$ operator error.

## Proof and verification

**Scope.** On the full time half-line, the original heat tracking objective with a bounded interior actuator and arbitrary initial energy state has finite cost exactly for square-integrable tracking references. For those references, the original reconstruction of the optimal impulse control has an \(O(h^{1/2})\) \(L^2\) error from the omitted initial cell and an \(O(h)\) error elsewhere. The actual impulsive state has \(O(h)\) error in both \(L^2_t L^2_x\) and \(L^\infty_tL^2_x\), and the optimal value has \(O(h)\) error. The actual held optimum has \(O(h)\) control error and \(O(h^2)\) volume state and value errors. The displayed global orders are sharp in the full-actuator scalar Dirichlet mode. For the autonomous regulator (\(y_d=0\)) the impulsive Riccati operator and the optimal gain per unit mesh length have sharp \(O(h)\) operator error.

**Original question.** Trélat–Wang–Zhang explicitly asks for the control and state errors on the infinite horizon after obtaining an impulse Riccati theory, in [SICON 54(5), §1.4 “Impulse Riccati theory,” pp.2795–2796](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=10). They also ask about the quantitative held comparison in the same paragraph. The original impulse grid starts at \(h\), skips time zero, and reconstructs by dividing impulse sizes by \(h\) on the following cell. The regulator gives the claimed autonomous Riccati comparison. The tracking theorem keeps the unrenormalized original quadratic cost.

## 1. State operators on the actual time half-line

Let \(X=L^2(\Omega)\), \(L=-\Delta_D\) with lowest eigenvalue \(\lambda_1>0\), \(S(t)=e^{-tL}\), and \(B:U\to X\) be zero extension from the original actuator \(U=L^2(\omega)\). All estimates below also work for a fixed bounded linear \(B\) between Hilbert spaces. On the time half-line, \(Df(t)=\int_0^t S(t-r)f(r)\,dr\) and \(K=DB\). Exponential decay gives \(D:L^2_tX\to L^2_tX\cap L^\infty_tX\) and \(D:L^1_tX\to L^2_tX\cap L^\infty_tX\). Let \(D_hf(t)=\sum_{jh\le t}h S(t-jh)f_j\) for step functions \(f=f_j\) on the cells. The initial term \(S(t)x\) is shared. The original impulse space requires \(f_0=0\); for proofs \(D_h\) can also be defined when \(f_0\ne0\). Its squared control cost on \(B u\) comes from actual amplitudes \(h u_j\) charged with weight \(1/h\).

The exact coefficient difference for a single eigenvalue \(\lambda\) is particularly simple. If \(t=kh+\theta\), \(0\le\theta<h\), the coefficient of \(f_k\) in \((D_h-D)f\) is
\(h e^{-\lambda\theta}-(1-e^{-\lambda\theta})/\lambda\), of absolute value at most \(h\). The previous-cell coefficient at lag \(l=k-j\ge1\) is \(-F_l(\lambda,\theta)\), where
$$
F_l=e^{-\lambda(lh+\theta)}\big((e^{\lambda h}-1)/\lambda-h\big)\ge0,\qquad
\sum_{l\ge m}F_l=e^{-\lambda((m-1)h+\theta)}\,b_h(\lambda),
$$
with \(b_h(\lambda)=\lambda^{-1}-h/(e^{\lambda h}-1)\in[0,h]\). The last inequality follows from \((1-z)e^z\le1\) for \(z=\lambda h\). Scalar discrete Young's inequality at each \(\lambda,\theta\), followed by square summation over eigenmodes and integration over \(\theta\), gives
$$
\|(D_h-D)f\|_{L^2_tX}\le2h\|f\|_{L^2_tX}. \tag{1}
$$
Also \(F_l(\lambda,\theta)=e^{-\lambda((l-1)h+\theta)}(1-e^{-\lambda h})b_h(\lambda)\). Its operator norm is at most \(Ch/(1+l)\) for \(l\ge1\), by \(\sup_{z\ge0}e^{-(l-1)z}(1-e^{-z})\le1/(l-1)\) for \(l\ge2\), and the separate bound \(1\) at \(l=1\). This gives
$$
\|(D_h-D)f\|_{L^\infty_tX}\le C\sqrt h\|f\|_{L^2_tX}. \tag{2}
$$

For step averages \(f=E_h g\) of \(g\in H^1_tX\), (2) improves to
$$
\|(D_h-D)E_h g\|_{L^\infty_tX}\le Ch\|g\|_{H^1_tX}. \tag{3}
$$
Indeed the current-cell contribution costs at most \(h\|g\|_{L^\infty}\). On previous cells use discrete summation by parts with the tail sums \(R_l=e^{-((l-1)h+\theta)L} b_h(L)\). It rewrites \(\sum_{l=1}^k F_l f_{k-l}\) as
\(R_1 f_{k-1}+\sum_{l=2}^kR_l(f_{k-l}-f_{k-l+1})-R_{k+1}f_0\).
Both end terms are \(O(h\|g\|_\infty)\). The differences obey \(\sum_{j\ge1}\|f_j-f_{j-1}\|^2\le h\|g'\|_2^2\), by Jensen applied to the differences of two consecutive averages. Since \(\|R_l\|\le h e^{-\lambda_1(l-1)h}\), Cauchy–Schwarz bounds their sum by \(Ch\|g'\|_2\) for \(0<h\le1\). Deleting the first averaged cell from (3) changes the left side by at most \(2h\|g\|_\infty\). Equations (1)–(3) concern the actual impulsive trajectory between the mesh times, including its jumps in the essential supremum.

## 2. The two optimal trajectories and the first-cell loss

Put \(z=S(\cdot)x-y_d\), \(N=\|x\|_X+\|y_d\|_{L^2_tX}\). A finite-cost control must have finite \(L^2\) norm (finite weighted \(\ell^2\) norm for impulses). By the state-operator bounds this gives \(y\in L^2_tX\). Thus \(y-y_d\in L^2_tX\) is possible only if \(y_d\in L^2_tX\), and zero control proves the converse. In particular a nonzero constant reference and the unmodified absolute tracking cost do not give a finite infinite-horizon objective.

The continuous optimum solves
$$
u_*+K^*(Ku_*+z)=0 .
$$
The \(H^1_tU\) norm of \(u_*\) is at most \(CN\). For this, \(D^*v(t)=\int_t^\infty S(r-t)v(r)\,dr\) maps \(L^2_tX\) to \(H^1_tX\). Extend \(v\) by zero to the whole line and use the anti-causal Fourier multiplier \((L-i\xi)^{-1}\); \(|\xi|\|(L-i\xi)^{-1}\|\le1\), and \(L\ge\lambda_1\). Multiplication by \(B^*\) preserves this regularity. Coercivity and the zero control bound the optimal control and residual in \(L^2\).

Denote by \(E_h^0\) the orthogonal step projection with the first cell set to zero, and put \(p_h=E_h^0u_*\). Cell Poincaré and the trace bound for \(H^1_tU\) give
$$
\|p_h-u_*\|_{L^2(h,\infty;U)}\le ChN,\qquad
\|p_h-u_*\|_{L^2(0,h;U)}\le C\sqrt h\,N .
$$
In contrast, the propagated state error \(K(p_h-u_*)\) is \(O(hN)\) in \(L^2_tX\cap L^\infty_tX\): use the \(L^2\) input bound outside the first cell, and its \(L^1\) bound \(h\|u_*\|_\infty\) on the first cell.

Let \(K_h=D_hB\) on the step subspace \(\operatorname{ran}E_h^0\). By (1) it is uniformly bounded in the volume \(L^2\) norm and differs from \(K\) there by \(O(h)\). The impulse normal equation on this subspace has Hessian \(I+K_h^*K_h\) with inverse norm at most 1. The continuous gradient pairs to zero against this subspace, and the linear control term of \(p_h-u_*\) also pairs to zero. The residual in the discrete gradient at \(p_h\), tested against a unit step \(v\), is
$$
\langle (K_h-K)v,Ku_*+z\rangle
+\langle K_h v,K_h p_h-Ku_*\rangle.
$$
Both terms are \(O(hN)\), by (1) and the propagated error just obtained. Therefore the optimal reconstructed impulse control \(u_h^{\rm imp}\) satisfies \(\|u_h^{\rm imp}-p_h\|_2\le ChN\). Combining this with the first-cell bounds proves the two control rates. For the volume state, decompose the difference into \(K_h(u_h^{\rm imp}-p_h)\), \((K_h-K)p_h\), and \(K(p_h-u_*)\). In \(L^2_tX\) all three are \(O(hN)\) by (1). In the time supremum the first also has this bound by (2) and boundedness of \(K\), the second by (3), and the third by the \(L^1\) first-cell argument. In the value, the residual norm squares differ by \(O(hN^2)\) using the volume state estimate. The control norm squares have the same order of difference, using separate first-cell and subsequent-cell bounds.

For the held optimum \(u_h^{\rm hold}\), use all cells and the exact same operator \(K\). The error is the \(I+K^*K\) orthogonal projection error and therefore \(O(hN)\) in \(L^2\). The objective excess is exactly \(\frac12\|u_h^{\rm hold}-u_*\|_{I+K^*K}^2=O(h^2N^2)\). For the \(L^2\) state estimate use duality: \(w=(I+K^*K)^{-1}K^*v\) for \(v\in L^2_tX\) has \(\|w\|_{H^1_tU}\le C\|v\|\), because \(w=K^*(v-Kw)\). Subtracting \(E_h w\) in the error pairing gains another \(h\), giving \(\|K(u_h^{\rm hold}-u_*)\|_{L^2_tX}\le Ch^2N\). Also, since the state difference starts at zero, maximal \(L^2\) regularity of \(\partial_t+L\) gives an \(O(hN)\) bound in \(L^2_tD(L)\cap H^1_tX\cap C_b([0,\infty);D(L^{1/2}))\). This follows by the causal whole-line Fourier multiplier bounds for \(L D\) and \(\partial_tD\), and by integrating the derivative of \(\|L^{1/2}y\|^2\) for the continuity norm.

## 3. Riccati comparison for the true trajectory cost

For \(y_d=0\), write the continuous cost minimum from \(x\) as \(\frac12\langle Px,x\rangle\), where \(P\) is the usual nonnegative regulator value operator. Let the minimum impulsive value be \(\frac12\langle P_hx,x\rangle\), evaluated just after a possible impulse, so the first new action is at \(h\). Boundedness and positivity follow from the normal-equation representation and the zero-control bound. Define \(Q_h=\int_0^h S(r)^*S(r)\,dr\). Splitting the trajectory cost at \(h\), minimizing the impulse variable \(v\), and using the physical evolution \(x^+=S(h)x+Bv\) give the exact equation
$$
P_h=Q_h+S(h)^*
  \left(P_h-P_h B(h^{-1}I+B^*P_hB)^{-1}B^*P_h\right)S(h). \tag{4}
$$
In terms of the actual pre-jump state \(x^-\), the optimum impulse satisfies
\(v/h=-(I+h B^*P_hB)^{-1}B^*P_h x^-\). This equation uses the integrated state cost \(Q_h\), not a replacement by a single state snapshot.

For uniqueness among bounded nonnegative solutions, iterate the completed-square identity. Under its minimizing feedback the sum of squared impulse amplitudes is finite, bounded by the initial quadratic value. The sampled trajectory therefore tends to zero, since the uncontrolled operator \(S(h)\) is exponentially stable and its convolution maps square-summable impulses to square-summable states. The same terminal vanishing holds for any finite-cost impulse sequence. Letting the number of cells go to infinity in the completed-square identity shows that each such solution equals the value operator.

The value estimate of Section 2 at \(y_d=0\) gives \(\|P_h-P\|\le Ch\) by self-adjointness. It follows that
$$
\|(I+h B^*P_hB)^{-1}B^*P_h-B^*P\|\le Ch .
$$
The corresponding held value operator has \(O(h^2)\) error by the held cost estimate.

## 4. Sharpness inside the source model

Use the whole domain as actuator and take one normalized Dirichlet eigenmode with eigenvalue \(\lambda>0\) and initial amplitude 1, \(y_d=0\). The continuous solution in that mode is
\(y_*(t)=e^{-\mu t}\), \(u_*(t)=-(\mu-\lambda)e^{-\mu t}\), where \(\mu=\sqrt{\lambda^2+1}\). Consequently the omitted first impulse cell causes an \(L^2\) error at least \(c\sqrt h\), regardless of subsequent controls. For the actual impulse state, on any cell in a fixed positive time interval it has the form \(e^{-\lambda\theta}a_j\). Multiplying the difference by \(e^{\lambda\theta}\) leaves the approximation of \(e^{-\mu jh}e^{-(\mu-\lambda)\theta}\) by a constant. Its derivative on such cells has magnitude bounded below, so its squared deviation from any constant integrates to at least \(c h^3\) on a full cell. Summing over order \(h^{-1}\) cells gives the \(ch\) lower bound in volume \(L^2\) and in the time supremum.

For the scalar Riccati comparison write \(P_*=\mu-\lambda>0\), \(a=e^{-\lambda h}\), \(q_h=(1-a^2)/(2\lambda)\). Equation (4) gives \(P_h=q_h+a^2P_h/(1+hP_h)\). Expanding the scalar equation at \(h=0\), with \(P_*^2+2\lambda P_*=1\), yields
$$
P_h=P_*+\tfrac12P_*^2 h+O(h^2),\qquad
\frac{P_h}{1+hP_h}=P_*-\tfrac12P_*^2 h+O(h^2).
$$
The impulsive value and normalized gain thus both have strict linear error.

In the held case the error of approximating \(u_*\) by any piecewise-constant signal is at least \(ch\) in \(L^2\), by the same cell variance comparison. This also gives a lower bound \(ch^2\) on the held objective excess. For a held state, the possible scalar cell profiles are in \(\operatorname{span}\{1,e^{-\lambda\theta}\}\). After \(\theta=hr\), write \(v_h(r)=(1-e^{-\lambda h r})/(\lambda h)\). The expansion
$$
e^{-\mu h r}=1-\mu h v_h(r)+\tfrac12\mu(\mu-\lambda)h^2 r^2+O(h^3)
$$
is uniform on \(0\le r\le1\). The distance of \(r^2\) from \(\operatorname{span}\{1,v_h\}\) in \(L^2(0,1)\) stays positive, since \(v_h\to r\) and the two-vector Gram matrices remain invertible. This proves a per-cell lower bound \(ch^{5/2}\) in \(L^2_\theta\) for the held displacement error when \(jh\) is in a fixed bounded interval. The global \(L^2_t\) state error is therefore at least \(ch^2\).

## 5. Prior work and reuse

Yan–Yu already construct an infinite-dimensional impulse Riccati equation for exponential stabilization and a discrete sampled-state LQ cost. Rosen–Wang prove strong sampled-data convergence on infinite-dimensional systems under their stability/consistency hypotheses; the source cites this result and asks for quantitative control and state estimates. Neither result supplies (1)–(3) for the exact continuous-time trajectory cost, or the first-cell error and the sharp rate comparison. Finite-dimensional sampled-data Riccati convergence and spatial Riccati approximation concern additional different contracts. The state comparison reuses the physical impulse-versus-held kernel from #27264 and #27268. Replacing a coarse sum of operator norms by the scalar modal sum before taking the \(L^2\) return is what gives the uniform half-line first-order state result. [Yan–Yu, 2105.04930 Theorem 1.4](https://arxiv.org/pdf/2105.04930), [Rosen–Wang, 10.1137/0330052](https://doi.org/10.1137/0330052), [Bourdin–Trélat, 1604.06350](https://arxiv.org/abs/1604.06350).
