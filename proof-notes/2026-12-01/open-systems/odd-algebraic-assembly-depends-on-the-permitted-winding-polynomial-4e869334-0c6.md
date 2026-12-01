# Odd algebraic assembly depends on the permitted winding polynomial

[Research question card](../../../problems/open-systems/odd-algebraic-assembly-depends-on-the-permitted-winding-polynomial-4e869334-0c6.md)

## Original problem

Let M be a proper metric space, let H be a fixed ample M-module, let \mathcal B M be the algebra of finite-propagation, locally trace-class operators on H, and let \mathcal A\subset C_c(M) be a dense *-subalgebra containing partitions of unity subordinate to every finite open cover and their square roots. For an odd, 1-summable Fredholm module T on H (that is, T is bounded and self-adjoint and, for every f\in\mathcal A, f(T^2-1), (T^2-1)f, and [T,f] are trace-class), choose a uniformly bounded locally finite open cover (U_i) with subordinate partition of unity (\chi_i) in \mathcal A, set \widetilde T=\sum_i\chi_i^{1/2}T\chi_i^{1/2}, and P=(1-\widetilde T)/2, so that P^2-P\in\mathcal B M. If \varphi and \varphi' are any polynomial functions whose restrictions to a sufficiently large interval I\subset\mathbb R containing [0,1] and \operatorname{spec}(P) satisfy \varphi(0)=\varphi(1)=\varphi'(0)=\varphi'(1)=1, have no zeros on I, and have winding number +1 around 0 when restricted to [0,1], must the two algebraic K-theory classes [\varphi(P)] and [\varphi'(P)] in K_1^{alg}(\mathcal B M) be equal?

[Remark 4.1](https://arxiv.org/abs/2507.10816)

## Result

The public v2 explicitly leaves this precise independence question open. Algebraic determinant results above provide the invariant, and the witness directly meets the paper's ample-module, summability, cover, winding, and algebraic-invertibility conditions. Exact title, author, polynomial choice and determinant queries surfaced the original and classical determinant theory but no inspectable same-question counterexample.

## Proof and verification

Engel–Ludewig, *Transgressing the algebraic coarse character map*, [arXiv:2507.10816v2, §4.1 Remark 4.1(i)](https://arxiv.org/html/2507.10816v2#S4.SS1). The proposed independence in algebraic \(K_1\) fails even for the one-point proper metric space.

## An ample one-point example

Let \(M=\{*\}\), let \(H=\ell^2(\mathbb N)\) with the scalar \(C_0(M)=\mathbb C\) action, and use \(\mathcal A=\mathbb C\). This representation is ample because a nonzero scalar acts as a noncompact multiple of the identity. With \(E\) any rank-one orthogonal projection, set \(T=I-E\). It is self-adjoint, \(T^2-I=-E\) is trace class, and the commutators with \(\mathcal A\) vanish. The one-set cover with partition \(\chi=1\) gives \(\widetilde T=T\) and \(P=E/2\). Finite propagation is automatic on a point, and local trace class is exactly trace class, so \(\mathcal B M=\mathcal L^1(H)\) and \(P^2-P=-E/4\) belongs to that algebra.

Use the polynomial displayed by the authors and a positive factor:
\[
f(\lambda)=1+(\lambda^2-\lambda)\bigl(5+2i(\lambda-\tfrac12)\bigr),\qquad
g(\lambda)=\bigl(1+4(\lambda^2-\lambda)^2\bigr)f(\lambda).
\]
Both are 1 at 0 and 1. The only real zeros of the imaginary part of \(f\) are \(0,\tfrac12,1\), where \(f\) is \(1,-\tfrac14,1\). Thus \(f\) has no real zeros; its multiplying factor is positive on all reals. Along \((0,\tfrac12)\), \(f\) lies in the open upper half-plane, so the continuous argument from \(0\) reaches \(\pi\) at \(\tfrac12\). Along \((\tfrac12,1)\) it lies in the lower half-plane, so the continuous argument starting at \(\pi\) reaches \(2\pi\). Hence both polynomials have the required winding \(+1\).

At \(P\) they give the exact units
\[
U_f=I+(f(\tfrac12)-1)E,\qquad
U_g=I+(g(\tfrac12)-1)E.
\]
The inverse replacing \(f(\tfrac12)\) or \(g(\tfrac12)\) by its reciprocal also differs from \(I\) by rank one. Thus these are genuine units in the algebraic unitization, with scalar class the identity.

## A separating algebraic invariant

On invertible identity-plus-trace-class matrices on \(H^n\), the Fredholm determinant is multiplicative, invariant under bounded invertible conjugation, and stable under adjoining identity blocks. To see explicitly that it detects the designated algebraic \(K_1\), write \(J=\mathcal L^1(H)\), let \(u\in GL_n(J^+)\), and let \(\bar u\in GL_n(\mathbb C)\) be its image in the scalar quotient. Define
\[
D(u)=\det\nolimits_F\big(u(\bar u^{-1}\otimes I_H)\big).
\]
The normalized operator differs from identity by trace class. The normalized product for \(uv\) is the product of the normalization for \(u\) and the conjugate by \(\bar u\otimes I_H\) of the normalization for \(v\). Hence \(D\) is multiplicative and stable and factors through the abelianization \(K_1(J^+)\), including its kernel defining \(K_1^{\mathrm{alg}}(J)\). This is the usual Fredholm determinant detection (compare [Hochs–Kaad–Schemaitat, *Algebraic K-theory and a semifinite Fuglede–Kadison determinant*](https://msp.org/akt/2018/3-2/akt-v3-n2-p02-s.pdf)). In our two rank-one cases it gives \(D(U_f)=-1/4\) and \(D(U_g)=-5/16\). These values differ, so the algebraic classes differ. The comparison through \(KH_1\) in the source is unaffected.

## Source status

The public v2 explicitly leaves this precise independence question open. Algebraic determinant results above provide the invariant, and the witness directly meets the paper's ample-module, summability, cover, winding, and algebraic-invertibility conditions. Exact title, author, polynomial choice and determinant queries surfaced the original and classical determinant theory but no inspectable same-question counterexample.
