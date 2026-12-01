# Exact Floquet criterion for the equal-speed four-phase checkerboard

**Independently checked answer**

## Original problem

Fix M >= 1 and the four-component space-time checkerboard field-pattern network with periodic boundary conditions in space on M cells, whose phase rectangles have common wave speed c_1=c_2=c_3=c_4=c. In phase i=1,2,3,4 let alpha_i>0 and beta_i>0 be the spatial and minus temporal conductivity coefficients in diag(alpha_i,-beta_i), so that c_i=sqrt(alpha_i/beta_i) and gamma_i=1/sqrt(alpha_i(alpha_i+beta_i)). Let T be the 4M x 4M one-period transfer matrix for the currents on the four characteristic-line intersection points per cell, defined by j(k,m,n)=sum_{k',m'} T_{(k,m),(k',m')}j(k',m',n-1) with periodic cell indices. Is it true that every eigenvalue of T has modulus one (equivalently, this checkerboard has unbroken CPCT symmetry and no exponentially growing or decaying transfer-matrix modes) if and only if (gamma_1,gamma_2,gamma_3,gamma_4) satisfies at least one of: gamma_1>=gamma_3>=gamma_2>=gamma_4; gamma_1>=gamma_3>=gamma_4>=gamma_2; gamma_1>=gamma_4>=gamma_3>=gamma_2; gamma_2>=gamma_3>=gamma_4>=gamma_1; gamma_2>=gamma_4>=gamma_3>=gamma_1; gamma_2>=gamma_4>=gamma_1>=gamma_3; gamma_3>=gamma_1>=gamma_2>=gamma_4; gamma_3>=gamma_1>=gamma_4>=gamma_2; gamma_3>=gamma_2>=gamma_1>=gamma_4; gamma_4>=gamma_1>=gamma_2>=gamma_3; gamma_4>=gamma_2>=gamma_1>=gamma_3; or gamma_4>=gamma_2>=gamma_3>=gamma_1?

Lossless phases (α_i,β_i>0), equal wave speeds, network/current model of the paper (eq. 2.14), periodic boundary conditions; "for all M" equivalently real Bloch dispersion ω(k) for every k.

[Section 3, eq. (3.16) and surrounding text](https://arxiv.org/abs/1705.00539v2)

## Result

At $z=e^{i\theta}$, $\mu=1-A(1-\cos\theta)$ is real and at most 1. The two quadratic roots have modulus 1 precisely when $\mu\ge -1$. Thus the full Bloch circle is stable if and only if $A\le1$, equivalently $(b-c)(a-d)\le0$. This means $a\ge d,b\le c$, or $a\le d,b\ge c$. The six interleavings of the two ordered pairs in each case are exactly the twelve weak orderings of (3.16), including all ties.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
