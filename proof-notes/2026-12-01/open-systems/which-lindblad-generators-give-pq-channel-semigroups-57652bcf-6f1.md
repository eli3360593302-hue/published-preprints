# Which Lindblad generators give PQ-channel semigroups?

[Research question card](../../../problems/open-systems/which-lindblad-generators-give-pq-channel-semigroups-57652bcf-6f1.md)

## Original problem

Characterize the given finite-dimensional Hamiltonians H and jump operators L_i for which the autonomous master equation (6.3) yields channels described by permutations of diagonal Kraus operators (with formal PQ matrix-block meaning in §3 treated precisely as a distinct reading).

Any finite dimension, fixed coordinate basis, any Hermitian H and finite collection of jump matrices in (6.3), allowed equivalent GKSL representations of the same generator, and all t≥0.

[v4 §6 immediately following Eq. (6.3), with formal §3 PQ definition and following prose](https://arxiv.org/pdf/1402.0483v4#page=16)

## Result

* For formal PQ at every $t\ge0$, the necessary and sufficient condition is $[\mathcal L,\Delta]=0$. In the given data this is exactly $\mathcal L(E_{ij})_{kl}=0$ whenever exactly one of $i=j,\ k=l$ holds.
* For permuted-diagonal Kraus operators at every $t\ge0$, a necessary and sufficient condition is that the generator admit a representation (1) with a diagonal Hamiltonian and with every jump a product $P_\pi D$. An equivalent finite semidefinite feasibility test on the original data is (2) below together with $[\mathcal L,\Delta]=0$.

## Proof and verification

**Scope.** Lardizabal–Souza §6 Eq. (6.3) 的全部有限维、固定坐标基和自治生成元。分别刻画 §3 正式定义的 PQ 块条件，以及 §6 所述在每个时间具有置换乘对角 Kraus 分解的更强条件。

## 1. Statement

[Lardizabal and Souza, arXiv:1402.0483v4, §6 after Eq. (6.3)](https://arxiv.org/pdf/1402.0483v4#page=16) ask for a characterization of the Hamiltonian and jump operators whose Lindblad equation has channels given by permutations of diagonal matrices. Section 3 also defines a PQ-channel directly as one with no population/coherence mixing. The latter is the condition \(T\Delta=\Delta T\), where \(\Delta\) takes the diagonal in the fixed basis. The Kraus condition requires a representation \(T(X)=\sum_\alpha B_\alpha X B_\alpha^\dagger\) in which every \(B_\alpha=P_{\pi_\alpha}D_\alpha\) for a permutation matrix and a possibly singular diagonal matrix. This is the strictly incoherent (SIO) condition in coherence theory.

Use the convention

$$
\mathcal L(X)=-i[H,X]+\sum_a V_a X V_a^\dagger-\tfrac12\{\textstyle\sum_aV_a^\dagger V_a,X\}.
\tag{1}
$$

Thus \(V_a=\sqrt{2}L_a\) in Eq. (6.3), and \(H\) can absorb the fixed factor \(1/\hbar\). In the following, no condition on a particular choice of GKSL representation is required.

* For formal PQ at every \(t\ge0\), the necessary and sufficient condition is \([\mathcal L,\Delta]=0\). In the given data this is exactly \(\mathcal L(E_{ij})_{kl}=0\) whenever exactly one of \(i=j,\ k=l\) holds.
* For permuted-diagonal Kraus operators at every \(t\ge0\), a necessary and sufficient condition is that the generator admit a representation (1) with a diagonal Hamiltonian and with every jump a product \(P_\pi D\). An equivalent finite semidefinite feasibility test on the original data is (2) below together with \([\mathcal L,\Delta]=0\).

Already membership at a sequence of positive times tending to zero implies the respective criterion and hence membership at every time.

For membership at one prescribed time \(s>0\), the tests use \(T_s=e^{s\mathcal L}\) directly. Formal PQ is \([T_s,\Delta]=0\). For the Kraus property, impose the positive support conditions of (2) and the full equality \(\sum_\pi C_\pi=J(T_s)\), without compression. This finitely tests isolated times without replacing the all-time generator criterion by one time.

## 2. Exact finite test in the supplied gauge

Write \(|A\rangle\rangle=\sum_{i,j} A_{ij}|i,j\rangle\) and use the unnormalized Choi matrix \(J(T)=\sum_{j,l}T(E_{jl})\otimes E_{jl}\). Let \(\Omega=|I\rangle\rangle\) and \(Q=I-|\Omega\rangle\langle\Omega|/d\). For each \(\pi\in S_d\) set \(S_\pi=\operatorname{span}\{|\pi(j),j\rangle:1\le j\le d\}\) with projection \(P_\pi^{\rm Choi}\). The test is

$$
\begin{split}
C_\pi&\succeq0,\qquad C_\pi=P_\pi^{\rm Choi} C_\pi P_\pi^{\rm Choi}\quad(\pi\in S_d),\\
Q\bigl(\textstyle\sum_\pi C_\pi\bigr)Q
&=Q J(\mathcal L)Q
=Q\bigl(\textstyle\sum_a|V_a\rangle\rangle\langle\langle V_a|\bigr)Q.
\end{split}
\tag{2}
$$

The last equality follows because the Choi matrices of left and right multiplication in the Hermiticity-preserving drift \(X\mapsto A X+X A^\dagger\) add to

$$
|A\rangle\rangle\langle\Omega|+|\Omega\rangle\langle\langle A|.
\tag{3}
$$

The given matrix entries in the first criterion are obtained simply by substituting \(X=E_{ij}\) into (1). For a sequence of PQ times tending to zero, differentiate the commuting relation for \(e^{t\mathcal L}\) along that sequence. Conversely, if \([\mathcal L,\Delta]=0\), the exponential commutes for all times.

## 3. Necessity for permutation-supported Kraus operators

A CP map has the Kraus property exactly when its Choi matrix decomposes as a sum of positive matrices supported in the finitely many \(S_\pi\). In one direction, group the Kraus outer products by permutation. In the other, use positive spectral decompositions within each \(S_\pi\).

Suppose \(T_t=e^{t\mathcal L}\) is SIO for a sequence \(t\downarrow0\), and write \(J(T_t)=\sum_\pi C_\pi(t)\) in this form. Every such \(T_t\) is formally PQ, so \([\mathcal L,\Delta]=0\). Since \(QJ(T_t)Q=tQJ(\mathcal L)Q+O(t^2)\), the total trace of the positive matrices \(QC_\pi(t)Q\) is \(O(t)\).

If \(\pi\ne\mathrm{id}\) and \(f_\pi\) is its number of fixed points, then \(\|P_\pi^{\rm Choi}\Omega\|^2=f_\pi<d\). On \(S_\pi\), Cauchy–Schwarz gives \(\|Qv\|^2\ge(1-f_\pi/d)\|v\|^2\). Diagonalizing the positive \(C_\pi(t)\) in \(S_\pi\) consequently yields

$$
\operatorname{Tr}C_\pi(t)\le (1-f_\pi/d)^{-1}\operatorname{Tr}(QC_\pi(t)Q)=O(t).
$$

After passing to a subsequence, all \(C_\pi(t)/t\) for \(\pi\ne\mathrm{id}\) converge to positive supported matrices \(C_\pi\). For \(\pi=\mathrm{id}\), take the limit of \(QC_{\mathrm{id}}(t)Q/t\) along a further subsequence. This sequence is also positive, bounded, and supported in \(S_{\mathrm{id}}\), because \(\Omega\in S_{\mathrm{id}}\) and \(Q\) preserves that subspace. Its limit can be taken as \(C_{\mathrm{id}}\) itself. Summing the limits proves (2).

## 4. Recovery of jumps and proof for all positive times

Assume the formal PQ condition and (2). Factor the \(C_\pi\) to obtain jumps \(B_b=P_{\pi_b}D_b\) and put \(\Psi(X)=\sum_b B_b X B_b^\dagger\). Its Choi matrix is \(\sum C_\pi\). The Hermitian matrix \(J(\mathcal L-\Psi)\) has zero \(Q\)-compression. With respect to \(\mathbb C\Omega\oplus\Omega^\perp\), the whole matrix is a first row and column, so it equals (3) for some \(A\). This also includes the real diagonal coefficient on \(\mathbb C\Omega\), by splitting it equally between the two terms. Thus \(\mathcal L-\Psi\) is the drift given in (3).

Each \(B_b\) has at most one nonzero entry in each row and each column. This means its CP term preserves diagonals and sends off-diagonal matrix units to off-diagonal matrix units or zero. Consequently \(\mathcal L-\Psi\) commutes with \(\Delta\). Applying it to \(E_{jj}\) and taking entry \((i,j)\) for \(i\ne j\) gives \(A_{ij}=0\). Trace preservation of \(e^{t\mathcal L}\) gives \(A+A^\dagger=-\sum_b B_b^\dagger B_b\), by differentiating at zero and testing all input matrices. Both sides are diagonal. Set \(H'=(A^\dagger-A)/(2i)\), which is real diagonal and satisfies \(A=-iH'-\tfrac12\sum_bB_b^\dagger B_b\). This constructs the asserted GKSL representation.

Conversely, given this representation, the no-jump evolution is \(X\mapsto e^{sA}Xe^{sA^\dagger}\) with \(e^{sA}\) diagonal. The CP Dyson expansion of the full semigroup interleaves these maps with \(X\mapsto B_b X B_b^\dagger\). In each term every product of the diagonal matrices and the \(B_b\) is again permutation times diagonal, because the product of two matrices of this form has this form. Expansion by the number of jumps and integration over the time simplices converge in finite-dimensional operator norm. The cone of Choi matrices which decompose over the \(S_\pi\) is closed. Indeed, in a convergent sequence of such matrices the traces of each positive component are bounded by the total trace, so one can extract limits of all the finitely many supported components. It follows by positive Riemann sums and closure that \(e^{t\mathcal L}\) has the required Kraus decomposition for every \(t\ge0\).

## 5. The two criteria already differ for semigroups in dimension three

Here is a direct witness that the second test adds a genuine restriction even on the generator. Let

$$
(i_a,j_a)_{a=0}^3=((1,2),(2,3),(3,2),(2,1)).
$$

On these four Choi coordinates in cyclic order, let \(M\) be the real symmetric adjacency matrix of the four-cycle with three edge entries \(+1\) and one edge entry \(-1\). Its square is \(2I_4\), because opposite vertices have two length-two paths with opposite signs. Define a CP map \(\Psi\) by the Choi matrix \(R=I_4+M/\sqrt 2\succeq0\) on these four coordinates and zero elsewhere. Every nonzero Choi entry has either both the output and input index equal or both unequal. Thus \(\Psi\) commutes with \(\Delta\) and \(\Psi^*(I)\) is diagonal. It follows that \(\mathcal L=\Psi-\tfrac12\{\Psi^*(I),\cdot\}\) is a GKSL generator of formally PQ channels.

The four coordinates are all orthogonal to \(\Omega\), so (2) restricted to them would decompose \(R\) as a sum of positive blocks supported on edges or singletons of the four-cycle. The reason is that the two opposite pairs respectively share their input or output index, and no permutation can contain both members of either opposite pair. For every positive matrix supported on an edge its trace is at least twice the modulus of its off-diagonal entry. Applying this inequality to the components, and then the triangle inequality to the four edge entries of \(R\), would give \(\operatorname{Tr}R\ge2(4/\sqrt2)\). This contradicts \(\operatorname{Tr}R=4\). In \(d=2\), by contrast, the formal PQ Choi zeros separate its diagonal and antidiagonal Kraus supports and the classes agree. The dimension-three separation persists in larger dimensions by the same principal compression.

## Prior comparison

The primary source establishes the qubit equivalence between formal PQ and permuted-diagonal Kraus operators in §3. Its later [one-dimensional continuous-time quantum Markov chains paper](https://doi.org/10.1088/1751-8121/ad5bcb) uses particular generators built from a PQ channel minus the identity. The coherence literature gives the static definitions and hierarchy of DIO and SIO, including their general distinction. [Chitambar–Gour](https://arxiv.org/abs/1602.06969), [Yadin et al.](https://doi.org/10.1103/PhysRevX.6.041028).

The new proof pays the continuous-time necessity for arbitrary generators in the stronger convention. It separates Choi mass at first order according to each fixed permutation support, recovers an actual GKSL gauge from the supported positive parts, and characterizes the all-time property through (2). The source-, author-, exact-phrase and resource-theory searches did not locate this same all-generator iff. The formal block test uses direct invariance, and the static channel distinction is prior.
