# Classification of quadratic brackets with log-normal corner minors

[Research question card](../../../problems/quantum-information/classification-of-quadratic-brackets-with-log-normal-corner-minors-c4260fb8-0e3.md)

## Original problem

Classify quadratic brackets {L⊗L}=AL1L2+L1BL2+L2CL1+L1L2D on gl(n) for which every e_ij is log-canonical with the upper-right and lower-left antidiagonal minors Δ_k^±; must each be (A+S)L1L2+L1(B−S)L2+L2(−B−S)L1+L1L2(−A+S) with the stated A,B,S (parameters w,a_ij,b_ij,s_ij)?

Brackets of the given quadratic tensor form satisfying the Jacobi identity.

[Remark 2.4](https://arxiv.org/abs/2502.16925v1)

## Result

For a constant matrix $X$ let $\lambda_X(L)=XL$, and for $Y$ let $\rho_Y(L)=LY$. Take

$$
\pi=\lambda_{E_{11}}\wedge\lambda_{E_{22}}.
$$

Here and below a wedge of two fields gives $\{f,g\}=U(f)V(g)-V(f)U(g)$. This is (2) with $A=E_{11}\otimes E_{22}-E_{22}\otimes E_{11}$ and $B=C=D=0$. The two fields commute, so this is Poisson. Each entry is a weight vector for row scaling and any corner minor is a row-scaling character, with a factor for each row used in the minor. In particular the bracket of any entry with each required minor is a constant times their product, as in (15). At $I$,

$$
\{L_{11},L_{22}\}(I)=1.
$$

Every bracket in (11)–(12) vanishes at $I$, since its four constant coefficients add to zero. Thus $\pi$ is outside (11)–(12), as a bivector and under any tensor representation of the same actual bracket. It is defined for every $n\ge2$.

## Proof and verification

**Original question.** Sokolov–Talalaev, [arXiv:2502.16925v1 §2, Remark 2.4](https://arxiv.org/html/2502.16925v1#S2), asks whether any quadratic Poisson bracket of their form (2) satisfying their corner-minor conditions (15) must be of form (11)–(12). Equations (2) and (15) alone give a negative answer. There is a counterexample already at \(n=2\), in particular at \(n=7\) as requested by the production card. The complete classification is one scalar multiple of the Sklyanin bracket plus arbitrary constant wedges of row and column scaling fields. Within this classification, (11)–(12) are exactly the brackets whose tensor vanishes at \(L=I\). That is the condition in §1 following (10) for the shifted bracket to have zero constant term. Consequently the answer with that extra condition is yes for every \(n\). This distinguishes the two readings without relying on the claimed computational verification in low ranks.

**Scope.** 原 Remark 2.4 字面命题的严格泊松反例；对所有 \(n\) 的 (2)+(15) 全分类，且在补条件 \(\pi(I)=0\) 时精确还原 (11)–(12)。全分类不依赖低维核验或 Jacobi 作为排除步骤；所得每项都满足 Jacobi。

## 1. Direct counterexample to the printed implication

For a constant matrix \(X\) let \(\lambda_X(L)=XL\), and for \(Y\) let \(\rho_Y(L)=LY\). Take
\[
 \pi=\lambda_{E_{11}}\wedge\lambda_{E_{22}}.
\]
Here and below a wedge of two fields gives \(\{f,g\}=U(f)V(g)-V(f)U(g)\). This is (2) with \(A=E_{11}\otimes E_{22}-E_{22}\otimes E_{11}\) and \(B=C=D=0\). The two fields commute, so this is Poisson. Each entry is a weight vector for row scaling and any corner minor is a row-scaling character, with a factor for each row used in the minor. In particular the bracket of any entry with each required minor is a constant times their product, as in (15). At \(I\),
\[
 \{L_{11},L_{22}\}(I)=1.
\]
Every bracket in (11)–(12) vanishes at \(I\), since its four constant coefficients add to zero. Thus \(\pi\) is outside (11)–(12), as a bivector and under any tensor representation of the same actual bracket. It is defined for every \(n\ge2\).

## 2. Weight decomposition and the minors' logarithmic differentials

We now classify all skew brackets of form (2) satisfying (15). By (4) they are linear combinations of wedges \(\lambda_X\wedge\lambda_Y\), \(\rho_X\wedge\rho_Y\) and \(\lambda_X\wedge\rho_Y\). This follows by reading the two matrix factors as the two vector-field values: \(A L_1L_2\) yields two left fields, \(L_1L_2D\) two right fields, and the other terms their skew mixed combination.

Use \(M=LJ\) with the column reversal permutation \(J\). After this linear change the corner minors are, up to constant signs, the leading and trailing principal minors of \(M\). The row and column fields retain their form on \(M\), with the right constant matrix conjugated by \(J\). Under the independent diagonal torus actions \(M\mapsto DME\), \(\lambda_{E_{ab}}\) for \(a\ne b\) has a one-dimensional nonzero row weight, and \(\rho_{E_{ab}}\) a one-dimensional nonzero column weight. The diagonal fields are of weight zero. Thus all candidate bivectors decompose into row-column weights.

Every entry and every principal minor is a torus weight vector. Under torus pushforward the vector of coefficients of the logarithmic relations (15) is invariant. The linear assignment of these constants is unique because each entry times minor is a nonzero polynomial. Therefore each nonzero weight component of a candidate has zero bracket with every tested minor, while the zero weight still satisfies (15). This conclusion also follows by recovering distinct characters in the pushforward identity for each entry-minor pair. It holds whether or not the underlying space of coefficients maps injectively into the space of bivectors.

For a leading or trailing subset \(I\) order the two blocks as \(I,I^c\). On the dense open chart with \(P=M_{I,I}\) invertible write
\[
 M=\begin{pmatrix}I&0\\F&I\end{pmatrix}
   \begin{pmatrix}P&0\\0&W\end{pmatrix}
   \begin{pmatrix}I&G\\0&I\end{pmatrix}
 =\begin{pmatrix}P&PG\\FP&W+FPG\end{pmatrix}.
\]
Here \(F,G\) are free, \(P\) invertible, and \(W\) invertible when imposing invertibility of \(M\). Let \(\alpha=MK,\ \beta=KM\), with \(K\) the block embedding of \(P^{-1}\) as the \(I,I\) block and zero elsewhere. Then
\[
 \alpha=\begin{pmatrix}I&0\\F&0\end{pmatrix},\quad
 \beta=\begin{pmatrix}I&G\\0&0\end{pmatrix},\quad
 \lambda_X(\log\Delta_I)=\operatorname{tr}(\alpha X),\quad
 \rho_Y(\log\Delta_I)=\operatorname{tr}(\beta Y).
 \tag{A}
\]
The logarithm means the rational logarithmic differential \(d\Delta_I/\Delta_I\), so no branch is used. Across all leading and trailing \(I\), the possible \(\alpha\)'s span \(\mathfrak{gl}_n\). At \(F=0\), the leading projections give a basis of the diagonals by differences. For an off-diagonal unit \(E_{ba}\), choose a leading or trailing set containing \(a\) but excluding \(b\), and take the difference of that \(\alpha\) at \(F_{ba}=1\) and \(F=0\). Both evaluations are realized with \(P=W=I\). The analogous statement holds for \(\beta\).

## 3. Elimination of all nonzero weights

Use contraction convention \(\iota_{d\log\Delta}(U\wedge V)=U(\log\Delta)V-V(\log\Delta)U\).

If both weights are nonzero then only a mixed wedge can occur, and it is a scalar times one \(\lambda_X\wedge\rho_Y\) for elementary off-diagonal matrices \(X,Y\). On generic \(M\), these two fields are independent: their supports are respectively one row and one column, and each has some nonzero entry outside the intersection because \(n\ge2\). For an \(I\) separating the row indices of \(X=E_{ab}\) with \(a\in I,b\notin I\), (A) makes \(\lambda_X(\log\Delta_I)=F_{ba}\), generically nonzero. Hence the wedge's contraction cannot vanish unless its scalar is zero.

Consider next nonzero row weight and zero column weight. This component is a pure left bivector \(A^\lambda\) plus, only for a row root weight, a mixed term \(\lambda_X\wedge\rho_H\) with \(X=E_{ab}\), \(a\ne b\), and \(H\) diagonal. In the absence of a mixed term, contraction with every \(\Delta_I\) gives \(A^\sharp(\alpha)M=0\), where \(A^\sharp\) is the linear contraction via the trace pairing. Invertibility and the spanning property give \(A=0\).

When the mixed term is present, choose a leading or trailing \(I\) with \(a\in I,b\notin I\). Contraction and multiplication by \(M^{-1}\) give
\[
 A^\sharp(\alpha)
   +\operatorname{tr}(\alpha X) M H M^{-1}
   -\operatorname{tr}(\beta H)X=0.
 \tag{B}
\]
Use \(P=W=I\) and fix \(F\) with \(F_{ba}=1\). Then \(\alpha\), \(\operatorname{tr}(\alpha X)=1\), and \(\operatorname{tr}(\beta H)=\sum_{i\in I}H_{ii}\) are fixed while \(G\) varies freely. Equation (B) forces \(M H M^{-1}\) independent of \(G\). After stripping off the fixed lower block factor, this means that \(H\) commutes with every upper block shear, so \(H_{ii}=H_{jj}\) for each \(i\in I,j\notin I\). Both blocks are nonempty and \(H\) is scalar. The mixed term then equals a pure left wedge, since \(\lambda_I=\rho_I\) for the identity matrix. Its absorption into \(A\) reduces to the case just proved. Thus the actual bivector component vanishes. The zero row/nonzero column case follows by transposition of \(M\), which preserves both principal flags and exchanges the two types of field. This exhausts nonzero weights.

## 4. The zero weight and a single coefficient across all flag cuts

The zero weight can contain arbitrary diagonal scaling wedges, together with root pairs on the left or right. Every diagonal wedge satisfies (15) because each tested minor and each entry is a torus weight vector. Subtract all such terms. The remaining bivector has the form
\[
 \sum_{a<b} a_{ab}\,\lambda_{E_{ab}}\wedge\lambda_{E_{ba}}
  +\sum_{a<b} d_{ab}\,\rho_{E_{ab}}\wedge\rho_{E_{ba}},
 \tag{C}
\]
with constants \(a_{ab},d_{ab}\). Use a leading cut \(I=\{1,\ldots,k\}\), \(1\le k<n\), and chart (A). Only pairs crossing the cut contribute to the contraction with \(d\log\Delta_I\). For \(a\le k<b\), the contracted left pair is \(F_{ba} \lambda_{E_{ba}}\) and the right one is \(-G_{ab}\rho_{E_{ab}}\). Therefore for \(b,c>k\) the \((b,c)\) entry of the contraction of (C) is
\[
 \sum_{i,j\le k}(a_{ib}-d_{jc})F_{bi}P_{ij}G_{jc}. \tag{D}
\]
The logarithmic conclusion says this is a constant times \(M_{bc}=W_{bc}+(FPG)_{bc}\). The left side is independent of free \(W\); its prescribed constant is therefore zero. Polynomial comparison in \(F,P,G\), on the open set of invertible \(P\), yields \(a_{ib}=d_{jc}\) for every \(i,j\le k\) and \(b,c>k\). All pairs crossing any given cut share one value. The pair \((1,n)\) crosses every leading cut, so this is a single value \(w\) for all pairs in (C).

Undoing column reversal negates the ordered right root sum and preserves the left one. In the original \(L\) coordinates the root part is thus the tensor with \(A=wR,D=-wR,B=C=0\), where \(R=\sum_{i<j}E_{ij}\wedge E_{ji}\) is interpreted as a skew tensor. This is exactly the source's Sklyanin generator up to scalar, cf. (7), (12), and the remark before Theorem 2.1. Indeed the symmetric part of their \(r\) is \(P/2\), with \(P\) the factor flip commuting with \(L_1L_2\); its commutator adds zero. The source's Theorem 2.3 supplies the logarithmic relations for this bracket. The Sklyanin term is Poisson and invariant under the two scaling tori. The diagonal fields mutually commute, and invariance makes each of them a Poisson symmetry of the Sklyanin term. Consequently their arbitrary constant wedge sum is Poisson and has zero mutual Schouten bracket with the Sklyanin term. This verifies sufficiency for the entire classified class, including Jacobi. At \(n=1\) the bivector is zero and all statements hold.

## 5. Exact return when the shifted constant part vanishes

Use skew diagonal tensors \(\widetilde A,\widetilde D\) for the left and right diagonal wedges in original coordinates, and an arbitrary diagonal tensor \(\widetilde B\) for the mixed part in the convention of (2), with \(\widetilde C=-\widetilde B^*\). The root part already vanishes at \(I\). Since all four terms evaluate to their actual coefficient tensors at \(I\), the remaining condition \(\pi(I)=0\) is
\[
 \widetilde A+\widetilde D+\widetilde B-\widetilde B^*=0 .
\]
Put \(S=(\widetilde A+\widetilde D)/2\), \(A_0=(\widetilde A-\widetilde D)/2\), \(B_0=(\widetilde B+\widetilde B^*)/2\). Then \(\widetilde A=A_0+S,\ \widetilde D=-A_0+S,\ \widetilde B=B_0-S,\ \widetilde C=-B_0-S\). Adding \(wR\) to \(A_0\) and its negative to the right shows exactly forms (11)–(12), with \(A_0,S\) skew diagonal and \(B_0\) symmetric diagonal. This argument concerns the actual bracket, so freedom to change its tensor representatives does not change the conclusion.

## Sources and boundary

The most direct primary source is the v1 arXiv original, (2), (4), (9)–(12), (15) and Remark 2.4. The Elsevier indexed version is [Physica D 483 (2025), 134943](https://www.sciencedirect.com/science/article/abs/pii/S0167278925004208) with public excerpts matching the ansatz; access to the publisher's full body was unavailable when checked. The exact source of the open proposition here is the public v1; the Elsevier copy is not assumed identical. The author’s [SSRN version](https://ssrn.com/abstract=5177753), February 2026 [author seminar](https://m.mathnet.ru/php/seminars.phtml?option_lang=eng&presentid=49090), and arXiv successor [2610.32521v1 Theorem 2.1](https://arxiv.org/html/2610.32521v1#S2) were checked. The successor concerns mutual commutativity of particular quantum quasideterminants in a fixed RE algebra, not a classification for all quadratic brackets with (15). Gekhtman–Shapiro–Vainshtein [arXiv:1101.0015, §2.2 and §4](https://arxiv.org/pdf/1101.0015) provide a related classification of compatible Poisson structures under whole-cluster compatibility and torus-action assumptions. Those hypotheses have not been imposed here; the novelty-bearing necessity step uses only the exact corner flags and all coordinate log relations. Public queries across title, exact ID, author/comparable structures, GitHub and Lean located no established converse under just (2),(15), or this flag-only necessity with the shifted condition. Internal bilingual V4 machine 2 lane 03 completed on index 4976, with no proof tool adopted.
