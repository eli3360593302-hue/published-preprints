# Exact full boundary control with internal port-Hamiltonian damping

**Independently checked answer**

## Original problem

Characterize finite-time exact controllability of the full boundary first-order port-Hamiltonian system when the internal term P0 need not be skew-adjoint. Equivalently, decide the later explicit conjecture of exact initial-state observability with an invertible stacked boundary input and output matrix under the original semigroup and regularity hypotheses.

One bounded spatial interval, finite dimension n, invertible Hermitian P1 and uniformly bounded positive Hermitian H with the original C1 diagonalization. Constant arbitrary bounded P0; retain the full n original boundary channels and well-posedness. The explicit dual question has a generating homogeneous boundary condition and invertible W_BC.

[Jacob–Kaiser arXiv:1903.03819v2, Eq.(1) and closing remarks p.13; explicit dual restatement Jacob–Zwart arXiv:2104.12364v1 concluding Sec.V pp.5–6, Eqs.(9)–(16).](https://arxiv.org/pdf/1903.03819v2#page=13)

## Result

Every $T>\Gamma$ works, where
$$
\gamma(\zeta)=\|H(\zeta)^{-1/2}P^{-1}H(\zeta)^{-1/2}\|,
\qquad
\Gamma=\int_0^1\gamma(\zeta)\,d\zeta.
$$
For the full control problem take $W_B=W=[W_1\ W_0]$ of row rank $n$. Then the original controlled system $Wb_x=u$ is exactly controllable for every $T>\Gamma$ if its homogeneous realization generates a $C_0$-semigroup. Under the source assumptions, write $Z^\pm(\zeta)$ for the positive and negative spectral subspaces of $PH(\zeta)$. Well-posed exact control therefore holds precisely under the same boundary criterion
$$
W_1 H(1)Z^+(1)\oplus W_0 H(0)Z^-(0)=\mathbb C^n
$$
as well-posedness in the undamped class. Indeed adding or removing $K H$ is a bounded perturbation on a fixed domain. [Jacob–Morris–Zwart, Theorem 1.5](https://arxiv.org/pdf/1409.6524).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
