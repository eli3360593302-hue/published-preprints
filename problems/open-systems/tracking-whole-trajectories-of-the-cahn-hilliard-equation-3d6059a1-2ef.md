# Tracking whole trajectories of the Cahn–Hilliard equation

**Independently checked answer**

## Original problem

Determine whether one can track the entire reference trajectory in H^k for the same global finite Fourier actuator, in both the uniform time norm and the weaker relaxation norm as stated in §6.2.

Original Cahn–Hilliard equation on T^d, integer k>d/2 and original H0 real trigonometric actuator (constant plus sin and cos coordinate modes). Any T>0, path continuous in H^k and compatible initial state. The control is one true H0-valued time function; no extra localized actuator.

[Hernández-Santamaría–Majumdar–de Teresa arXiv:2512.12562v4 §6.2, pp.37–38 lines 4136–4198; original model Eq.(1.5), H0 in Theorem 1.2 and Fourier saturation Proposition 3.5](https://arxiv.org/pdf/2512.12562v4#page=38)

## Result

Tracking whole trajectories of the Cahn–Hilliard equation.

All dimensions $d\ge1$, integers $k>d/2$, and $T>0$ as in the original global Fourier theorem. Use the original cubic Cahn–Hilliard PDE on $\mathbb T^d$,
$$
\partial_t u+\Delta^2u-\Delta(u^3-u)=\eta,\qquad u(0)=u_0\in H^k,
\tag{1}
$$
and the fixed real $H_0$ consisting of the constant and the sine/cosine coordinate modes. Controls can be taken smooth in time with values in $H_0$. The target paths are continuous $\psi:[0,T]\to H^k$ with $\psi(0)=u_0$. The solution of (1) exists over the whole horizon in $C([0,T];H^k)$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
