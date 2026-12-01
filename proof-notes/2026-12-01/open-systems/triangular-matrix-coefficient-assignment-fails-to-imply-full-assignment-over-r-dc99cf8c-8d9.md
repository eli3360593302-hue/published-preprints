# Triangular matrix coefficient assignment fails to imply full assignment over R

[Research question card](../../../problems/open-systems/triangular-matrix-coefficient-assignment-fails-to-imply-full-assignment-over-r-dc99cf8c-8d9.md)

## Original problem

Let K be R or C, let n,m,k,s be positive integers, and consider the block input-output system dot{x}=Fx+Gu, y=Hx, with F in M_{ns}(K), G in M_{ns,ms}(K), H in M_{ks,ns}(K), and linear static output feedback u=Qy, Q in M_{ms,ks}(K), so that the closed-loop matrix is F+GQH. For Gamma_1,...,Gamma_n in M_s(K), let Phi(Gamma_1,...,Gamma_n) be the ns-by-ns lower block companion matrix with I_s on its first block superdiagonal, zero elsewhere above the last block row, and last block row [-Gamma_n,-Gamma_{n-1},...,-Gamma_1]. Is the AMCA property that, for every (Gamma_1,...,Gamma_n) in M_s(K)^n, some Q in M_{ms,ks}(K) makes F+GQH similar to Phi(Gamma_1,...,Gamma_n), equivalent to the apparently weaker property that this similarity can be achieved for every (Gamma_1,...,Gamma_n) in T_s(K)^n, where T_s(K) is the set of upper-triangular s-by-s matrices over K?

[Section 4](https://arxiv.org/abs/2509.03040)

## Result

If γ=0, the characteristic polynomial of A(Q) is the product of two real monic cubics, so A(Q) has a real eigenvalue. If γ≠0, consider any eigenspace of A(Q) over C. In its first component the first two equations give $x_2=z x_1$, $x_3=z^2 x_1$. If $x_1=0$, then x=0, and the top right coupling forces $hy=0$. The bottom equation becomes $Jy=zy$; $hy=y_1=0$ and the two shift equations give y=0. Hence $(x,y)\mapsto x_1$ is injective on the eigenspace, whose dimension is at most one. Both possibilities contradict similarity to the specified target. This is a plant-level counterexample using actual $GQH$, not just the existence of a target without a triangular representative.

## Proof and verification

**Original contract.** Zaitsev and Kim, [arXiv:2509.03040v2 §4, paragraph after Remark 5, Eq. (11), Eqs. (18)–(22)](https://arxiv.org/html/2509.03040v2#S4), ask whether assignability up to similarity of every triangular matrix coefficient tuple is equivalent to assignment of every matrix coefficient tuple by unrestricted real or complex static output feedback. The statement names system (18)–(20), and the target is the block companion (11). We answer that question for arbitrary plants of those dimensions: yes over C by a known polynomial theorem, and no over R by the following single fixed real plant. This does not address necessity of the rank condition in Theorem 3 for its additionally structured plants.

## Real counterexample

Take n=3, s=2, m=k=2. Let J be the real 3×3 nilpotent shift having ones in positions (1,2) and (2,3). Put b=e₃ and h=e₁ᵀ. We use the component-major state order (x₁,x₂,x₃,y₁,y₂,y₃); interlacing the components by level sends diag(J,J) to the source's nilpotent block companion. Choose
\[
 F=\begin{pmatrix}J&0\\0&J\end{pmatrix},
 \quad
 G=\begin{pmatrix}b&0_{3\times3}\\0_{3\times1}&I_3\end{pmatrix},
 \quad
 H=\begin{pmatrix}I_3&0_{3\times3}\\0_{1\times3}&h\end{pmatrix}.
\]
These are 6×6, 6×4 and 4×6. For every real static gain, uniquely partition its rows 1+3 and columns 3+1 to get
\[
 Q=\begin{pmatrix}f&\gamma\\X&g\end{pmatrix},
 \qquad
 A(Q)=F+GQH=\begin{pmatrix}J+bf&\gamma b h\\X&J+g h\end{pmatrix}.
\]
Here f is a row, g a column, X an arbitrary 3×3 matrix, and γ a scalar. The same formula governs every permitted Q.

**Every triangular target is assignable.** Simultaneously swap the two components at each level to make the three target matrices lower triangular. Grouping by component now puts the whole target in the form
\[
 M=\begin{pmatrix}J+bf&0\\Y&J+bd\end{pmatrix},
\]
with rows f,d determined by the diagonal target coefficients in reverse order and with minus signs. Y is determined by the off-diagonal coefficients. It suffices to realize this form for every f,d,Y. Set γ=0. Let R be the 3×3 reversal permutation. Then
\[
 R(J+bd)^{\mathsf T}R=J+g h,\qquad g=R d^{\mathsf T}.
\]
The matrix J+bd is real-similar to its transpose: the two characteristic matrix pencils have identical determinant divisors under transposition, hence identical rational canonical forms over R. Choose an invertible real T such that \(T(J+bd)T^{-1}=J+g h\). Taking \(X=TY\) produces \(A(Q)=\operatorname{diag}(I_3,T)M\operatorname{diag}(I_3,T)^{-1}\). This pays arbitrary off-diagonal target coefficients using the same Q resources and holds also for repeated or defective roots.

**A specified full target is unassignable.** Set \(q(z)=z^2+1\), \(K=\begin{pmatrix}0&-1\\1&0\end{pmatrix}\). Use the legitimate monic cubic matrix polynomial
\[
 P(z)=q(z)(zI_2+K)
     =z^3 I_2+z^2 K+zI_2+K.
\]
Thus the source's target coefficients are \(K,I_2,K\). A complex eigenvector at z of its block companion is exactly \((v,zv,z^2v)\) with \(P(z)v=0\). Since \(\det P=q^3\), this companion has no real eigenvalues; since \(P(i)=0\) as a matrix, its eigenspace at i has dimension two.

If γ=0, the characteristic polynomial of A(Q) is the product of two real monic cubics, so A(Q) has a real eigenvalue. If γ≠0, consider any eigenspace of A(Q) over C. In its first component the first two equations give \(x_2=z x_1\), \(x_3=z^2 x_1\). If \(x_1=0\), then x=0, and the top right coupling forces \(hy=0\). The bottom equation becomes \(Jy=zy\); \(hy=y_1=0\) and the two shift equations give y=0. Hence \( (x,y)\mapsto x_1\) is injective on the eigenspace, whose dimension is at most one. Both possibilities contradict similarity to the specified target. This is a plant-level counterexample using actual \(GQH\), not just the existence of a target without a triangular representative.

## Complex case and source distinctions

Taslaman, Tisseur and Zaballa, [*Triangularizing matrix polynomials*, Thm. 3.4](https://eprints.maths.manchester.ac.uk/1908/1/ttz12.pdf), give an upper-triangular complex polynomial of the same size, degree and strong equivalence class as any monic matrix polynomial \(P\) in this problem. In particular the leading coefficient of its triangular output is invertible: the monic input has no elementary divisor at infinity, and strong equivalence preserves that condition. Multiplying by the inverse of the upper-triangular leading coefficient on the left gives a monic triangular polynomial with the same finite invariant factors. The corresponding block companions have the same invariant factors after adjoining the trivial units: in \(zI-\Phi\), eliminate the first \(n-1\) block equations \(zx_j-x_{j+1}\) using the unit coefficients \(-I_s\), leaving \(P(z)x_1\). This is a unimodular block elimination over \(\mathbb C[z]\). Hence the two companions are similar. The complex implication, including arbitrary n and s, follows without any assumption on the plant; the reverse implication is inclusion of targets.

Zaitsev's [2024 antecedent, §2 Theorems 3–5 and the sentence following Theorem 5](https://www.mathnet.ru/links/b11ca166ec6011cf04a7d7f7f1d8aaf3/vuu894.pdf#page=7) proves the small complex case and shows real failure of triangular *representability*. It explicitly leaves the real *feedback implication* undecided. The real parts of Taslaman–Tisseur–Zaballa and [Anguas–Dopico–Hollister–Mackey, arXiv:2112.08229](https://arxiv.org/abs/2112.08229) characterize or construct equivalent real polynomial forms, without producing a fixed full LSOF gain family realizing all triangular targets while missing a specific unrestricted target. The related [Vestnik 2025 companion article §6 pp. 367–368](https://vst.ics.org.ru/uploads/vestnik/3_2025/25-03-02.pdf#page=12) treats a complex bilinear example and distinguishes a sufficient rank condition, rather than the real separation above. The [2026 authors' conference abstract](https://event.kpfu.ru/file/event/9543/eid9543_attach_6bc999e2efffc63c1303616eadf92ee5b82a0d85.pdf#page=27) still concerns a sufficient rank condition for specially structured bilinear coefficient families. Targeted searches for the arXiv number, authors and equivalent AUTMCA/AMCA LSOF implication, including GitHub/Lean, found no same real plant-level resolution in those sources. Novel content is the real separation.
