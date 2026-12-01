# Full-support targets near any two-qubit Clifford have positive gain

**Result with limited scope**

## Original problem

Every two-qubit unitary target U with all 225 register-nontrivial Choi Pauli coefficients nonzero has strictly positive positivity gain g(U).

Original normalized Choi state; physical vs positivity-relaxed Pauli certification with trace preservation, target-centered infinitesimal slope. Full support means all 15x15 cross-register coefficients nonzero.

[arXiv:2611.27724v1 Sec VII.6, Conjecture 14; Theorem 3 and Eq. (32).](https://arxiv.org/html/2611.27724v1)

## Result

For a Hermitian matrix X let $\Pi_U=I-|\Phi_U\rangle\langle\Phi_U|$. Use Hermitian Paulis P_A with phase-free labels $A\in V=\mathbb F_2^4$; label 0 is the identity; commutation character is $\chi_C(B)=(-1)^{[C,B]}$. It is equivalent to express the paper's second register Paulis as transposes, since transpose changes only a sign. Write the full-support KKT completion from Theorem 3 as

$$
G=\sum_{A,B\ne 0} s_{AB} P_A\otimes P_B^{\mathsf T}+\sum_{D\neq0} m_D P_D\otimes I,
\quad s_{AB}=\operatorname{sign}\langle\Phi_U|P_A\otimes P_B^{\mathsf T}|\Phi_U\rangle,\quad |m_D|\le 1.
$$

Here the optimizer of the relaxed multiplier removes the reference-local terms as in Theorem 3 and Appendix E. It suffices to exclude $\Pi_U G\Pi_U\preceq0$ for all possible m.

We first prove at $U=I$ the uniform estimate $\lambda_{\max}(\Pi_I G\Pi_I)\ge1/8$ for every abstract sign pattern satisfying $s_{BB}=+1$ and every $|m_D|\le1$. At U=I itself coefficients are support-deficient; this is a statement about abstract sign matrices and their compression, used later on full-support targets.

The Bell-Pauli basis is $|P_C\rangle=(P_C\otimes I)|\Phi_I\rangle$. The diagonal on C≠0 is $\sum_{B\ne0}\chi_C(B)=-1$. For a fixed nonzero displacement D and C≠0,D, the matrix element from $|P_C\rangle$ to the unit vector $|P_D P_C\rangle$ equals m_D plus

$$
F_D(C)=\sum_{B\ne 0,D}\chi_C(B)\eta(D+B,B)s_{D+B,B},
\quad P_{D+B}P_B=\eta(D+B,B)P_D.
$$

This follows by moving the right P_B through P_C. The two Bell basis vectors are orthogonal, even if the second has a phase. For any C and D as above their compression has top eigenvalue $-1+|m_D+F_D(C)|$. The real part of F_D is the Fourier sum of six ±1 coefficients on $D^\perp\setminus\{0,D\}$; its imaginary part is i times a sum of eight ±1 terms on the anticommuting affine coset. Both parts are even integers (with i factored out on the imaginary part).

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
