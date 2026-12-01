# Sufficiency of the Kronecker inequalities

[Research question card](../../../problems/quantum-information/sufficiency-of-the-kronecker-inequalities-b2ef62c8-823.md)

## Original problem

For a singular pencil A+λB (n×n) whose Kronecker form has L_0^T, L_0 multiplicities n_0, m_0 and further blocks L_{δ_i}^T (mult. n_i), L_{ε_j} (mult. m_j), plus arbitrary regular blocks: do δ_i n_i ≤ Σ_{h<i}n_h (all i) and ε_j m_j ≤ Σ_{h<j}m_h (all j) imply the existence of an invertible E with EA·EB=EB·EA?

Necessity and the equality case are proved in the source; by the source's Lemma (reduction to singular blocks) only singular blocks matter.

[Section 5, Kronecker form: Problem 5.1, conditions (9)–(10)](https://arxiv.org/abs/2402.00673v2)

## Result

For every square complex pencil in Problem 5.1, the two families of inequalities (10) suffice for an invertible $E$ with $EA\,EB=EB\,EA$. Arbitrary regular blocks and zero indices on both sides are allowed. Combining this construction with the original necessity theorem gives the exact criterion.

## Proof and verification

Original: Koval–Pagacz, *On singular pencils with commuting coefficients*, [arXiv:2402.00673v2](https://arxiv.org/html/2402.00673v2#S5) Section 5, Problem 5.1 and (10). [Version of record](https://ruj.uj.edu.pl/server/api/core/bitstreams/c1fd4bf7-bb7a-4ce6-bb04-65e922b9a76d/content#page=19), DOI 10.1080/03081087.2024.2435409, p. 1608, Problem 5.1 and (10). The VOR corrects the preprint's inequality between multiplicities to the intended ordering between the positive block indices.

**Scope.** For every square complex pencil in Problem 5.1, the two families of inequalities (10) suffice for an invertible \(E\) with \(EA\,EB=EB\,EA\). Arbitrary regular blocks and zero indices on both sides are allowed. Combining this construction with the original necessity theorem gives the exact criterion.

## The matrix equation in singular block coordinates

Use \(K_d^A=[I_d\ 0]\) and \(K_d^B=[0\ I_d]\), including the empty \(0\times1\) case \(d=0\). Write the indices of left (transposed) blocks with repetition as \(d_1\le\cdots\le d_r\) and the right indices as \(e_1\le\cdots\le e_r\). Both lists have the same length \(r\) because the original pencil is square. Here the matrix of a block \(L_{d_i}^\top\) maps an input of dimension \(d_i\) to an output of dimension \(d_i+1\). A right block of index \(e_i\) maps dimension \(e_i+1\) to \(e_i\).

Let \(P_{<j}\) denote the space of univariate polynomials of degree less than \(j\) in the monomial basis, with \(P_{<0}=\{0\}\). Define \(V_d=\bigoplus_i P_{<d_i+1}\), \(W_d=\bigoplus_i P_{<d_i}\) and similarly \(V_e,W_e\). In singular canonical form \(A_s,B_s\) map \(W_d\oplus V_e\) into \(V_d\oplus W_e\). We find an invertible \(M:V_d\oplus W_e\longrightarrow W_d\oplus V_e\) satisfying \(A_s M B_s=B_s M A_s\), of the form
\[
 M=\begin{pmatrix}T_d&0\\ H&T_e^\top\end{pmatrix}.
\]
In the top-left \(ij\) block, if \(d_j<d_i\) we may multiply its polynomial by any polynomial of degree at most \(d_i-d_j-1\), otherwise take zero. In fact multiplication by an allowed monomial \(t^s\) gives the shifted identity with entries at \(a=b+s\), where \(0\le s\le d_i-d_j-1\). It satisfies the upper-left block equation \((K_{d_i}^A)^\top M_{ij}(K_{d_j}^B)^\top=(K_{d_i}^B)^\top M_{ij}(K_{d_j}^A)^\top\), by the shift equality on the entries and the zero first and last boundary rows. For \(d_j=0\) the equation is vacuous. The transpose of the same construction is allowed in the bottom-right block. Any Hankel \(ij\) block in \(H\) is allowed: the lower-left equation for \(K_{e_i}^A H_{ij}(K_{d_j}^B)^\top=K_{e_i}^B H_{ij}(K_{d_j}^A)^\top\) compares entries at \((a,b+1),(a+1,b)\). This checks the needed direction of the original Lemma 5.1 directly.

## A full-row-rank choice with controlled free coordinates

Construct \(T_d:V_d\to W_d\) in increasing order of the distinct positive indices \(d\). The \(d\)-dimensional target blocks of a fixed index \(d\) can use only source blocks of smaller index. Put eligible source blocks in their listed order. At each previously imposed target row block, the kernel so far has been parametrized by the freely selectable low coefficients of at most one partially used source block, followed by untouched full blocks. Fully used blocks are determined by the free coefficients and are ignored in subsequent rows. In a partially used block, the remaining free coefficients form a low prefix and **its high coefficients are zero** on that kernel. Initially there is no partially used block, and this invariant is trivial.

For a new target block of size \(d\), choose the first \(d\) available free coordinates in this order of blocks, entirely using earlier free blocks until optionally having to take just a part of the last full block. This counts capacities; within a partially consumed final block we take its highest required coordinates. The number of free coordinates in eligible blocks before the whole group of target index \(d=\delta_i\) is
\[
 \sum_{h<i}(\delta_h+1)n_h-\sum_{h<i}\delta_h n_h
       =\sum_{h<i}n_h ,
\]
using \(\delta_0=0\). Thus (10) supplies enough for all \(n_i\) target blocks of this index. The number \(d\) exceeds the residual capacity of an old partially used block, since each eligible whole source length is \(d_j+1\le d\) and an actual partial capacity is at most \(d_j\). Thus no old partial is ever split again in the current step.

Realize this choice with monomial multiplication as follows.

- If there is an old partial block, place it first with shift zero. Its high coordinates are already zero, so its free prefix occupies an initial target interval of exactly its free length. Place each following fully used block consecutively with shift equal to the first row of its own interval. Each such shift is nonnegative and the entire original source length fits inside the target.
- If a new final source block of length \(\ell\) supplies only \(q<\ell\) coordinates, use shift \(d-\ell\). Its highest \(q\) coefficients occupy the last \(q\) rows exclusively. The preceding \(d-q\) rows already have an identity map on the fully used coordinates. The lowest \(\ell-q\) coefficients of the final source may also enter these preceding rows. This imposes no constraint on those lowest coefficients: solve the preceding rows for the fully used coordinates. The last \(q\) rows alone force the \(q\) high coefficients to vanish on the kernel, so the new partial block has the required prefix property.
- If there is no new partial block, the placed free coordinates cover all \(d\) target rows directly. Ignore all other blocks in this target map.

Therefore the new row map restricted to the old kernel is surjective, and its kernel satisfies the stated coordinate invariant. This remains true when the old determined blocks depend on the current free coordinates, because their block entries in the new target are zero. Induction proves full row rank. At the end \(\ker T_d\) is isomorphic by projection to a product of coordinate polynomial spaces \(P_{<\ell'_j}\), where \(\ell'_j\) is the remaining length of a free prefix and is zero in every fully used block. The sum of remaining lengths is \(\dim V_d-\dim W_d=r\). The right-side inequalities give the same construction of a surjective \(T_e:V_e\to W_e\) whose kernel is likewise parametrized by prefixes of total dimension \(r\).

## Hankel completion of the two residual spaces

Pair the \(r\) residual coordinate labels of the left and right sides by any bijection, grouping the labels by the free block to which they belong. Choose a distinct real node \(t_\ell\) for every paired label \(\ell=1,\ldots,r\). For a Hankel block \(H_{ij}\) between a right source and a left source, take the sum of the forms \(g_i(t_\ell) f_j(t_\ell)\) over paired labels having those block indices. Take zero if the pair does not occur. Each matrix summand has entries \(t_\ell^{a+b}\), hence is Hankel, including for zero-index blocks. On \(\ker T_e\times\ker T_d\) this is the coordinate dot product after evaluation. Indeed on each left or right residual polynomial prefix of length \(\ell'_j\), the \(\ell'_j\) distinct evaluations give an invertible Vandermonde map. No evaluated term uses a fully spent block. Thus the restriction of \(H\) to these two kernels is nondegenerate.

If \(M(f,g)=0\) we first have \(f\in\ker T_d\). Pairing \(Hf+T_e^\top g=0\) with \(\ker T_e\) forces \(f=0\) by nondegeneracy. Then \(T_e^\top g=0\) entails \(g=0\) because \(T_e\) is surjective. Since \(M\) is square, it is invertible.

In Kronecker canonical form the regular direct summands have coefficient pairs \((J,I)\) or \((I,J)\), and these commute. Extend \(M\) by the identity on their direct sum. If \(A_c=S A U\), \(B_c=S B U\) for the actual canonical equivalence \(S,U\), set \(E=U M S\). Then \(A_c M B_c=B_c M A_c\) yields \(AEB=BEA\). Multiplying on the left by \(E\) gives the required commutation. Every step permits arbitrary sizes, repetitions and slack in both inequalities.

## Prior scope

The VOR §5 Theorem 5.1 proves necessity and Proposition 5.1 proves sufficiency when all inequalities are equalities. The elementwise constraints in its Lemma 5.1 supply the permitted shapes. The new step is the sequential choice of Toeplitz shifts that is surjective with genuine free prefixes in arbitrarily slack cases, followed by a Hankel extension binding the two different residual partitions. The earlier cited regular-pencil Lemma 2.31 treats regular pencils only in this use. [*On commuting matrices and pencils* (2026)](https://www.sciencedirect.com/science/article/pii/S002437952600090X) concerns a different matrix-function commutation contract for regular pencils. Original plus author and journal successors, exact wording, equivalent strict equivalence, GitHub/Lean and Kronecker-shape queries yielded no exact prior covering the slack case.
