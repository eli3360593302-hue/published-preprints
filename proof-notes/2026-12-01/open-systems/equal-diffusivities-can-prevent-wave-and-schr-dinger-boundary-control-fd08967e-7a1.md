# Equal diffusivities can prevent wave and Schrödinger boundary control

[Research question card](../../../problems/open-systems/equal-diffusivities-can-prevent-wave-and-schr-dinger-boundary-control-fd08967e-7a1.md)

## Original problem

Does exact exterior Dirichlet control hold for the wave and Schrödinger systems with a dynamic inner boundary at identical positive bulk and surface coefficients δ=d?

Use the declared smooth outer domain and strongly convex inner cavity, actual dynamic trace, and outer Dirichlet observations in the stated energy/transposition spaces. Zero potentials and drift permitted. Treat the two dynamics as one joint item when the same spatial witness addresses both.

[arXiv:2505.14795v1 §5.1 equal-speed sentence; wave Eqs. (3.1),(3.4), Schrödinger Eqs. (4.1),(4.10), with geometry §2.1](https://arxiv.org/pdf/2505.14795v1#page=15)

## Result

Equal diffusivities can prevent wave and Schrödinger boundary control.

The equal-speed question in Chorfi–Maniar–Morales, arXiv:2505.14795v1 §5.1, has a negative answer for both observations. There is a dense $G_\delta$ set of exterior radii $R\in(2,3)$ such that on the *fixed* circular annulus $1<|x|<R$, with $\delta=d=1$ and zero lower-order terms, neither the wave nor the Schrödinger equation is exactly controllable from the full exterior boundary at any $T>0$, in the state spaces of the source. The same spatial modes prove both statements. This is an existence result for legal fixed annuli, irrespective of the behavior at exterior radii outside the constructed set.

## Proof and verification

**Scope.** The equal-speed question in Chorfi–Maniar–Morales, arXiv:2505.14795v1 §5.1, has a negative answer for both observations. There is a dense \(G_\delta\) set of exterior radii \(R\in(2,3)\) such that on the *fixed* circular annulus \(1<|x|<R\), with \(\delta=d=1\) and zero lower-order terms, neither the wave nor the Schrödinger equation is exactly controllable from the full exterior boundary at any \(T>0\), in the state spaces of the source. The same spatial modes prove both statements. This is an existence result for legal fixed annuli, irrespective of the behavior at exterior radii outside the constructed set.

## The equal-speed radial equation

The inner unit disk is strongly convex, and \(\psi_0(x)=|x|^2\) gives the source's \(\Gamma_\star=\{|x|=R\}\). In the pivot space \(\mathcal H=L^2(\Omega)\oplus L^2(\Gamma_1)\), the common nonnegative spatial operator is

$$
 A(u,u_\Gamma)=(-\Delta u,-\Delta_\Gamma u_\Gamma+\partial_\nu u)
$$

with dynamic trace \(u_\Gamma=u|_{\Gamma_1}\) and Dirichlet condition on \(\Gamma_0\). Its form is the sum of the bulk and surface gradient energies. Thus its form domain is the source's \(E^1\), and its squared energy norm is \(\mathfrak a(U,U)\). The trace-compatible form and radial separation used for the strictly smaller surface coefficient in #27133 apply here as well. The new issue is that the forbidden radial interval of that argument disappears at equality.

Take a real unit circular harmonic \(Y_\ell\) of integer degree \(\ell\ge1\). For each real \(\lambda\), the true inner dynamic equation and a convenient normalization prescribe the radial solution of

$$
 -(rf_\lambda')'+\frac{\ell^2}{r}f_\lambda=\lambda r f_\lambda,\qquad
 f_\lambda(1)=1,\qquad f_\lambda'(1)=\ell^2-\lambda .
 \tag{1}
$$

Here the outward normal on the inner boundary is \(-\partial_r\). The pair \((f_\lambda(r)Y_\ell(\theta),Y_\ell(\theta))\) is a genuine eigenmode on the annulus with outer radius \(R\) precisely when \(f_\lambda(R)=0\). First use the glancing frequency \(\lambda=\ell^2\), at which (1) has zero radial derivative at the inner circle. For \(g=r^{1/2}f_{\ell^2}\), the equation is

$$
 g''+\ell^2 p_\ell(r)g=0,\qquad
 p_\ell(r)=1-r^{-2}+\frac{1}{4\ell^2 r^2},\qquad
 g(1)=1,\quad g'(1)=\frac12.
 \tag{2}
$$

## Uniform exterior flux estimate at glancing

Set \(r_\ell=1+\ell^{-2/3}\). In \(1\le r\le r_\ell\), use \(s=\ell^{2/3}(r-1)\). The coefficient of the scaled second-order equation is \(\ell^{2/3}p_\ell(1+\ell^{-2/3}s)\), bounded uniformly for \(s\in[0,1]\). The initial values in these coordinates are \(1\) and \(1/(2\ell^{2/3})\). The elementary first-order Gronwall bound gives

$$
 |g(r_\ell)|+\ell^{-2/3}|g'(r_\ell)|\le C.
 \tag{3}
$$

For \(r_\ell\le r\le3\) set \(x(r)=\int_{r_\ell}^r\sqrt{p_\ell(t)}\,dt\) and \(u(x(r))=p_\ell(r)^{1/4}g(r)\). Write \(p=p_\ell\). Direct differentiation gives

$$
 u_{xx}+\ell^2u=Q_\ell u,\qquad
 Q_\ell=\frac{p''}{4p^2}-\frac{5(p')^2}{16p^3}.
$$

On this region \(p\asymp r-1\), \(p'\) and \(p''\) are uniformly bounded, and thus \(|Q_\ell|\le C(r-1)^{-3}\). At \(r_\ell\), \(p\asymp \ell^{-2/3}\). In view of (3) and
\(u_x=p^{-1/4}g'+\tfrac14 p^{-5/4}p'g\), we obtain

$$
 |u(0)|+\ell^{-1}|u_x(0)|\le C\ell^{-1/6}.
$$

For \(F=|u|^2+\ell^{-2}|u_x|^2\), the scaled equation implies
\(F'\le |Q_\ell|F/\ell\). Its integrated coefficient on the full interval is bounded uniformly because

$$
 \frac1\ell\int |Q_\ell|\,dx
 \le \frac C\ell\int_{r_\ell}^3(r-1)^{-5/2}\,dr \le C'.
$$

Returning to \(r\) on \([2,3]\), where \(p\) is bounded above and below, gives the uniform classical turning-point estimate

$$
 \sup_{2\le R\le3}
 \bigl(|f_{\ell^2}(R)|+\ell^{-1}|f_{\ell^2}'(R)|\bigr)
 \le C_0\ell^{-1/6}.
 \tag{4}
$$

Thus the exterior derivative is \(O(\ell^{5/6})\) for unit inner trace. The energy scale of that same inner trace is order \(\ell\).

## Selection of one annulus with infinitely many exact eigenmodes

The zeros of \(f_{\ell^2}\) on \((2,3)\) become dense in the following uniform sense. Since \(g\) is nontrivial and \(g\) and \(g'\) cannot vanish simultaneously, write \(g=\rho\sin\vartheta\), \(g'/\ell=\rho\cos\vartheta\), with a continuous phase. In (2),

$$
 \vartheta'=\ell(\cos^2\vartheta+p_\ell\sin^2\vartheta)\ge c\ell
 \quad(2\le r\le3).
$$

Thus every fixed nonempty open interval in \((2,3)\) contains a zero when \(\ell\) is sufficiently large.

At any such zero \(R_0\), allow \(\lambda\) in (1) to vary. Put \(\dot f=\partial_\lambda f_\lambda\). Differentiation and subtraction give

$$
 \bigl[r(f_\lambda\dot f'-f_\lambda'\dot f)\bigr]'=-r f_\lambda^2 .
$$

The bracket is \(-1\) at \(r=1\) because \(\dot f(1)=0,\ \dot f'(1)=-1\). At \((R_0,\lambda=\ell^2)\), it equals \(-R_0 f_{\ell^2}'(R_0)\dot f(R_0)\), yielding

$$
 R_0 f_{\ell^2}'(R_0)\dot f(R_0)=1+\int_1^{R_0}r f_{\ell^2}(r)^2\,dr>0.
 \tag{5}
$$

In particular \(\partial_\lambda f_\lambda(R_0)\ne0\). By the implicit function theorem applied to \(f_\lambda(R)=0\), a neighborhood of \(R_0\) consists of exterior radii with an exact real eigenvalue \(\lambda_\ell(R)\) and radial solution with the same normalization at the inner boundary. Choose a fixed \(C_1>C_0\). Shrinking the neighborhood preserves \(\lambda_\ell(R)>\ell^2/2\) and \(|f_{\lambda_\ell(R)}'(R)|<C_1\ell^{5/6}\) by continuity and (4).

For each \(\ell\), let \(O_\ell\subset(2,3)\) be the union of these open neighborhoods of its exact glancing zeros. For every \(M\), \(\bigcup_{\ell\ge M}O_\ell\) is open and dense by the phase bound. The Baire category theorem makes

$$
 \mathcal R=\bigcap_{M\ge1}\bigcup_{\ell\ge M}O_\ell
$$

dense in \((2,3)\). Fix \(R\in\mathcal R\) once and for all. There is an unbounded sequence of angular degrees \(\ell\) for which *the same annulus* has exact eigenpairs \(AW_\ell=\lambda_\ell W_\ell\), where

$$
 W_\ell=(f_{\lambda_\ell}(r)Y_\ell,Y_\ell),\qquad
 \lambda_\ell>\ell^2/2,\qquad
 \|W_\ell\|_{\mathcal H}\ge1,\qquad
 \|\partial_\nu (W_\ell)_{\rm bulk}\|_{L^2(\Gamma_0)}
 \le\sqrt3\,C_1\ell^{5/6}.
 \tag{6}
$$

The factor \(\sqrt R\le\sqrt3\) converts the unit inner-circle angular normalization into the actual exterior-circle measure.

## Failure of both original observations

The source's wave adjoint Eq. (3.2) with zero potentials has the exact solution \(\cos(\sqrt{\lambda_\ell}(t-T))W_\ell\) with terminal derivative zero. The left side of the wave observation (3.4) is \(\tfrac12\lambda_\ell\|W_\ell\|_\mathcal H^2\ge\ell^2/4\), while its right side before the observability constant is at most \(3C_1^2 T\ell^{5/3}\). For the Schrödinger adjoint Eq. (4.8), take the exact solution \(e^{-i\lambda_\ell(t-T)}W_\ell\). Eq. (4.10) has terminal squared \(E^1\) norm \(\lambda_\ell\|W_\ell\|_\mathcal H^2\ge\ell^2/2\) and the same upper bound for the observed integral. The ratios diverge as \(\ell^{1/3}\) for every fixed \(T>0\). Thus neither observability inequality can hold on the selected annulus. These are the necessary dual observations for the stated control spaces, and the test observes the full exterior boundary in both cases.

The strict-slow proof in #27133 supplies the trace-compatible operator and the exact spatial eigenpair return to Eq. (4.10). At equality, the bulk radial region immediately outside the inner circle is oscillatory, so the proof adds the \(\ell^{-2/3}\) turning scale, the rate in (4), and the fixed-domain construction in (5)–(6). The wave proof uses the same modes and verifies its separate energy. Baudouin–Dardé–Ervedoza–Mercado's Remark 2.3 at \(\alpha=\beta\) establishes a bulk estimate but leaves the surface-energy term unbounded by their known estimates. Their Theorem 2.4 only treats strict unequal speeds. Focused source, author and later literature checks yielded no same-contract prior exact-wave or exact-Schrödinger obstruction at equality.

[Chorfi–Maniar–Morales §5.1 equality question, p. 15](https://arxiv.org/pdf/2505.14795v1#page=15). [Wave Eq. (3.4), p. 9](https://arxiv.org/pdf/2505.14795v1#page=9). [Schrödinger Eq. (4.10), p. 13](https://arxiv.org/pdf/2505.14795v1#page=13). [Baudouin–Dardé–Ervedoza–Mercado Remark 2.3 and Theorem 2.4, p. 76](https://imar.ro/journals/Mathematical_Reports/Pdfs/2022/1-2/5.pdf#page=18).
