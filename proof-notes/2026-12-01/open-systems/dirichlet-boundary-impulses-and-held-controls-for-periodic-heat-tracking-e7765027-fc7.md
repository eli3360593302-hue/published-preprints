# Dirichlet boundary impulses and held controls for periodic heat tracking

[Research question card](../../../problems/open-systems/dirichlet-boundary-impulses-and-held-controls-for-periodic-heat-tracking-e7765027-fc7.md)

## Original problem

Determine what becomes of the original periodic heat tracking and its impulse and sample-and-hold approximations when one acts through an actual unbounded Dirichlet boundary port.

Bounded smooth domain as in source, periodic terminal condition, arbitrary reference in L2 time and volume, quadratic state and boundary control norms. With impulses retain true boundary Dirac commands and the original L2 volume tracking integral; with sample-and-hold retain exact physical continuous evolution and constant boundary values per original time cell.

[Trélat–Wang–Zhang 15M1040670 §1.4 More general control operators p.2795, explicit Dirichlet boundary case. arXiv:1509.05932v1 p.8.](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=9)

## Result

For Trélat–Wang–Zhang's periodic quadratic heat tracking problem with a genuine Dirichlet boundary actuator in $L^2$, every nonzero boundary impulse gives infinite volume tracking cost. On bounded $C^2$ domains the original piecewise-constant time constraints, with exact continuous PDE evolution, give $O(h^{1/4})$ optimal control error and $O(h^{1/2})$ volume state and optimal value errors. These uniform orders are sharp on an interval. Actual energy trajectories converge uniformly in time for each fixed reference, although there is no uniform $L^2$-reference-to-$C_tL^2_x$ convergence rate. The two discretizations address the same original Dirichlet boundary question,

## Proof and verification

**Scope.** For Trélat–Wang–Zhang's periodic quadratic heat tracking problem with a genuine Dirichlet boundary actuator in $L^2$, every nonzero boundary impulse gives infinite volume tracking cost. On bounded $C^2$ domains the original piecewise-constant time constraints, with exact continuous PDE evolution, give $O(h^{1/4})$ optimal control error and $O(h^{1/2})$ volume state and optimal value errors. These uniform orders are sharp on an interval. Actual energy trajectories converge uniformly in time for each fixed reference, although there is no uniform $L^2$-reference-to-$C_tL^2_x$ convergence rate. The two discretizations address the same original Dirichlet boundary question.

**Original question.** Trélat–Wang–Zhang, *Impulse and Sampled-Data Optimal Control of Heat Equations, and Error Estimates*, [SICON 54(5), §1.4, “More general control operators,” p.2795](https://www.ljll.fr/trelat/fichiers/TrelatWangZhang_SICON2016.pdf#page=9), asks specifically about Dirichlet boundary control in the same periodic tracking problem. The impulse model changes the applied temporal control to atoms. The sample-and-hold model (1.14)–(1.15) freezes control values on uniform cells while keeping the exact physical state evolution. The appropriate boundary-control norm is $L^2$ in time and on the controlled boundary, with the same $L^2$ state tracking integral over time and volume.

## 1. Periodic physical input operator

Let $X=L^2(\Omega)$, $L=-\Delta_D$ with strictly positive first eigenvalue, and $S(t)=e^{-tL}$ on a bounded $C^2$ domain. Let $U=L^2(\Gamma)$ be the actuated boundary part, identified with functions extended by zero to $\partial\Omega$. Denote by $D:U\to X$ the harmonic Dirichlet lift defined by transposition. Green's identity gives $D^*v=-\partial_\nu L^{-1}v$ on $\Gamma$. The normal derivative trace of $D(L)=H^2\cap H^1_0$ is bounded in $L^2(\partial\Omega)$, which proves boundedness of $D$. Its injectivity follows since the normal derivative trace on $H^2\cap H^1_0$ has range $H^{1/2}(\partial\Omega)$, dense in $L^2(\partial\Omega)$. Also $Dg$ is harmonic in distributions, by testing Green's identity with compactly supported smooth functions.

The boundary input in the Dirichlet extrapolation space is $B=LD$. For period $T$ and $\kappa_\ell=2\pi\ell/T$, the exact periodic input-to-state map $K$ has Fourier multiplier
$$
K_\ell=L(L+i\kappa_\ell)^{-1}D,\qquad
K_\ell^*v=-\partial_\nu (L-i\kappa_\ell)^{-1}v\big|_\Gamma. \tag{1}
$$
The first formula is the boundary-transposed heat equation on each Fourier mode. It defines a bounded map $K:L^2_tU\to L^2_tX$, as $\|L(L+i\kappa_\ell)^{-1}\|\le1$. For regular boundary values it gives the ordinary periodic evolution; approximation and Green's identity give the periodic transposition solution for arbitrary square-integrable boundary values. Section 3 supplies the strong energy trace at the periodic endpoints for all the optimal states here.

## 2. A true boundary impulse has infinite tracking cost

An atom of strength $g\in U$ gives the post-impulse contribution $S(t)LDg$ for $t>0$, with $t$ measured from the atom. If $Dg=\sum_j d_j\phi_j$, the exact energy calculation gives, for any $a>0$,
$$
\int_0^a \|S(t)LDg\|_X^2\,dt
 =\frac12\sum_j\lambda_j(1-e^{-2a\lambda_j})|d_j|^2. \tag{2}
$$
In particular the integral is finite precisely when $Dg\in D(L^{1/2})=H^1_0(\Omega)$. A harmonic function in $H^1_0$ is zero by its weak energy identity, so the kernel of this finite-energy condition is $g=0$. Any isolated atom in a finite periodic impulse schedule has bounded-in-$X$ contributions from all earlier distinct atoms near its time. In the periodic representation these contributions include the geometric past sum, which is a bounded operator there because the positive time gaps precede the singularity. Hence (2) also forbids cancellation of the divergence by other atoms. Atoms at the same time can be combined first.

For a square-integrable tracking reference the cost stays infinite if the state fails to be square integrable. Therefore the only finite-cost true periodic impulse state is zero. The continuous optimum is nonzero for, for example, the constant reference $y_d=Dg$ with $g\ne0$, because $K_0=D$ gives $K^*y_d=D^*Dg\ne0$. This prevents convergence of the source's impulse optimizer after changing the port to genuine Dirichlet boundary actuation.

## 3. Held boundary controls and the periodic endpoints

Use $s=1/4$. The multiplicative Sobolev trace inequality applied to the gradient gives
$$
\|\partial_\nu w\|_{L^2(\partial\Omega)}^2
 \le C\|w\|_{H^1(\Omega)}\|w\|_{H^2(\Omega)}
 \quad(w\in D(L)).
$$
For $w=(L-i\kappa)^{-1}v$, the spectral theorem gives $\|w\|_{H^1}\le C(1+|\kappa|)^{-1/2}\|v\|$. Dirichlet elliptic regularity gives $\|w\|_{H^2}\le C\|v\|$. Thus
$$
\|K_\ell^*\|\le C(1+|\kappa_\ell|)^{-1/4},\qquad
\|K^*v\|_{H^s_tU}\le C\|v\|_{L^2_tX}. \tag{3}
$$

We also have the endpoint-sensitive mapping $K:H^s_tU\to C_{\rm per}([0,T];X)$. To see this, use the same trace estimate and Cauchy–Schwarz in time on the homogeneous heat flow:
$$
\begin{split}
\int_0^T r^{1/2}\|B^*S(r)z\|_U^2\,dr
 &\le C\left(\int_0^T \|L^{1/2}S(r)z\|^2dr\right)^{1/2}
       \left(\int_0^T r\|LS(r)z\|^2dr\right)^{1/2}\\
 &\le C\|z\|^2.
\end{split} \tag{4}
$$
The last inequality follows eigenvalue by eigenvalue. The fractional Hardy inequality on a time interval gives
$$
\int_0^T r^{-1/2}\|u(t-r)\|_U^2\,dr\le C\|u\|_{H^{1/4}(\mathbb R/T\mathbb Z;U)}^2
\quad\text{uniformly in }t.
$$
A direct verification works for $0<s<1/2$: split $(0,T)$ into intervals $I_j=(2^{-j-1}T,2^{-j}T)$ and subtract the average $m_j$ on each. The weighted variance is bounded by the sum of the fractional seminorms squared on the individual $I_j$, by Jensen's inequality. For the means, set $a_j=|I_j|^{1/2-s}m_j$. Then $a_{j+1}=2^{-(1/2-s)}a_j+b_j$, where $\sum\|b_j\|^2$ is bounded by the sum of the fractional seminorms squared on $I_j\cup I_{j+1}$. This follows by applying Jensen to $m_{j+1}-m_j$ and bounding distances by $2|I_j|$. The interval pairs have bounded overlap, and the geometric convolution bounds $\sum\|a_j\|^2$. Periodic translation is an isometry of the circle Sobolev norm.

Combining (4) with the Hardy bound proves
$$
\left\|(I-S(T))^{-1}\int_0^T S(r)B u(t-r)\,dr\right\|_X
 \le C\|u\|_{H^s_tU}
$$
in the duality definition of the integral. This periodic representation agrees with (1) on time Fourier polynomials. Their density in $H^s$ gives the claimed strong continuous energy trajectory and equality of the two endpoint states.

## 4. Convergence and rates for the actual hold optimum

Use the cost $J(u)=\frac12\|Ku-y_d\|_{L^2_tX}^2+\frac12\|u\|_{L^2_tU}^2$. Write $A=I+K^*K$ and let $E_h$ be the orthogonal projection onto cell averages for $h=T/n$. The unique continuous optimum $u_*=A^{-1}K^*y_d$ and the unique held optimum $u_h$ in $\operatorname{ran}E_h$ exist by coercivity. The operator $A^{-1}$ is a Fourier multiplier of norm at most 1 on each boundary frequency. It follows from (3) that
$\|u_*\|_{H^s_tU}\le C\|y_d\|_{L^2_tX}$. Every finite-held signal belongs to $H^s_tU$ for $s<1/2$, so both actual optimal trajectories have the original strong periodic endpoint condition.

The error $e=u_*-u_h$ is orthogonal to $\operatorname{ran}E_h$ in the $A$-inner product. Jensen's inequality on each cell gives $\|(I-E_h)v\|_{L^2}\le C h^s\|v\|_{H^s}$ by the fractional seminorm. Thus the best approximation in the $A$-inner product gives the first bound below:
$$
\begin{split}
\|u_h-u_*\|_{L^2_tU}&\le C h^{1/4}\|y_d\|_{L^2_tX},\\
\|Ku_h-Ku_*\|_{L^2_tX}&\le C h^{1/2}\|y_d\|_{L^2_tX},\\
0\le J(u_h)-J(u_*)&\le C h^{1/2}\|y_d\|_{L^2_tX}^2. 
\end{split} \tag{5}
$$
For the state bound, test against $v\in L^2_tX$. The inner product of $Ke$ with $v$ equals the $A$-inner product of $e$ with $A^{-1}K^*v$. Subtract the cell average of the latter and apply (3) to gain another $h^{1/4}$. The exact objective excess is $\frac12\langle Ae,e\rangle$, which gives the last bound.

For each fixed $y_d$, the controls in fact converge in $H^s_tU$, which via Section 3 gives uniform convergence of the physical states in $X$. Here are the details at the critical $s=1/4$. The projections $E_h$ are uniformly bounded on $H^s$ for $0<s<1/2$. In the double integral for the seminorm, Jensen compares averages of nonadjacent cells by their comparable distances. For adjacent cells, the integral of the distance kernel is $O(h^{1-2s})$, so Jensen over the two cells bounds it by a constant times their original fractional two-cell integral. The same-cell contribution vanishes. For each step function $v_h$, its translation difference in $L^2$ squared is at most $4\min(1,|r|/h)\|v_h\|_2^2$. Integrating in $r$ gives $\|v_h\|_{H^s}\le C h^{-s}\|v_h\|_2$ for small $h$. Therefore $\|u_h-E_hu_*\|_{H^s}\le C\|y_d\|_2$ uniformly by the $L^2$ best approximation. If $y_d$ is a time Fourier polynomial, $u_*$ has a time derivative in $L^2$, so the same estimate improves to $C h^{1-s}\|\partial_tu_*\|_2$. Also $E_hu_*\to u_*$ in $H^s$ in that case: for $0<r<h$ the translation difference of $E_hu_*-u_*$ is squared bounded by $C r h\|\partial_tu_*\|_2^2$, by summing the squared jumps of the cell averages, and for $r\ge h$ it is bounded by $C h^2\|\partial_tu_*\|_2^2$ by the $L^2$ projection error. Integration yields $O(h^{1-s})$ in $H^s$. The uniform bounds and density of these references extend convergence to each $y_d\in L^2_tX$.

## 5. Sharpness and why the uniform time–supremum error can stay large

On $\Omega=(0,1)$, impose controlled Dirichlet data at 0 and zero data at 1. Take $T=2\pi$ so the positive Fourier frequencies are $\ell$. The actual state profile for unit boundary amplitude at $\ell>0$ is
$$
w_\ell(x)=\frac{\sinh(\sqrt{i\ell}(1-x))}{\sinh(\sqrt{i\ell})}.
$$
The branch has $\operatorname{Re}\sqrt{i\ell}=\sqrt{\ell/2}$. Using exponentials gives $\|w_\ell\|_X^2\asymp\ell^{-1/2}$. For a direct bound the profile is $O(e^{-\sqrt{\ell/2}\,x})$, and it remains uniformly close to 1 on $0\le x\le c/\sqrt{\ell}$ for sufficiently small fixed $c>0$ and large $\ell$.

First use a normalized reference at the single frequency $\ell=n$, with spatial profile $w_n/\|w_n\|$. The boundary gradient $K^*y_d$ has amplitude $\|w_n\|$, and $E_h$ kills that frequency exactly. Consequently $u_h=0$ while $u_*$ has amplitude $\|w_n\|/(1+\|w_n\|^2)$. This gives all the lower orders in (5). Real sine/cosine inputs can be used by taking the negative-frequency conjugates, changing only fixed normalization factors.

For the uniform $C_tX$ error, take $a=n^{-3/4}$, $1\le k\le n-1$, and prescribe the positive Fourier coefficients of $q=K^*y_d$ by
$$
q_{n+k}=a,\qquad q_{2n+k}=-\frac{2n+k}{n+k}a,
$$
with negative coefficients their conjugates and all others zero. This is realized by $y_{d,\ell}=q_\ell w_\ell/\|w_\ell\|^2$ for positive $\ell$, and the conjugate rule for negative $\ell$. Its norm in $L^2_tX$ is bounded independently of $n$, because there are $O(n)$ terms, each with squared norm $O(n^{-1})$. On the $j$-th cell the average of $e^{i\ell t}$ equals $e^{i\ell jh}(e^{i\ell h}-1)/(i\ell h)$. The two terms in each pair have identical phase and numerator, and their coefficients cancel the inverse-frequency factor. Thus $E_h q=0$, $u_h=0$, and $u_{*,\ell}=q_\ell/(1+\|w_\ell\|^2)$. At $t=0$, for $0<x<c/\sqrt n$, all the $w_\ell(x)$ in the two bands are uniformly as close to 1 as desired by taking $c$ small. The multiplier denominators are $1+O(n^{-1/2})$ uniformly. The frequency ratio in each pair is at least $3/2$, so the real contribution of each positive-frequency pair is at most $-c_0 a$ for a fixed $c_0>0$ when $n$ is large. Adding the conjugates doubles this real contribution. Therefore on a strip of width $c/\sqrt n$ the state amplitude is at least $c_1 n^{1/4}$ in absolute value, which gives $\|Ku_*-Ku_h\|_{C_tX}\ge c_2>0$. This concerns the supremum over references of bounded norm and is consistent with convergence for each fixed reference.

## 6. Prior work and precise comparison

The quarter-power mechanism is regularity of the observed normal derivative. Liang, Gong and Xie's work already proves a temporal quarter-power control estimate for a parabolic Dirichlet optimal control problem by DG(0) state discretization with variational control and initial-value conditions. Zhou and Li study a DG time approximation with final observation. Here the evolution is the exact original heat PDE with strong periodic return and with genuine held controls, and the proofs give the exact distinctions between control, volume state norm, uniform energy-state convergence, and true boundary impulses. Known half-line boundary impulse profiles likewise exhibit boundary singularities, whereas (2) is an admissibility classification for every nonzero $L^2$ direction on bounded $C^2$ domains with the original volume cost. [Liang–Gong–Xie, 2306.15911](https://arxiv.org/abs/2306.15911), [Zhou–Li, 2006.04442v3](https://arxiv.org/abs/2006.04442), [Karafyllis–Krstic, boundary feedback under zero-order hold](https://arxiv.org/abs/1701.01955).
