# The image of promotion permutations for rectangular fluctuating tableaux

[Research question card](../../../problems/paths-and-posets/the-image-of-promotion-permutations-for-rectangular-fluctuating-tableaux-9d1e96b5-00b.md)

## Original problem

Give an intrinsic characterization of tuples of promotion permutations that occur for rectangular fluctuating tableaux with arbitrary number of rows and arbitrary type. In particular the condition should decide membership for each specified type from its tuple and type, and recover a representative when valid.

Original generalized partitions start at zero and end at a common integer on all rows, including negative values; type entries are signed skew-column sizes, allowing zeros and mixed magnitudes. Permutations are on the expanded number of unit steps. Use the source ordinary promotion and oscillization, not a substitute partial action.

[Gaetz–Pechenik–Pfannerer–Striker–Swanson, Combinatorial Theory 4(2), 2024, #15, Remark 6.15 p.40 (PDF p.41); arXiv:2306.12506 §6; Definitions 2.1,2.2,2.16,3.1,3.6,6.1; Lemma 6.10, Theorems 6.7/6.12.](https://escholarship.org/content/qt1jb964jk/qt1jb964jk.pdf#page=41)

## Result

[Gaetz–Pechenik–Pfannerer–Striker–Swanson, Combinatorial Theory 4(2), #15, Remark 6.15](https://escholarship.org/content/qt1jb964jk/qt1jb964jk.pdf#page=41). The result characterizes the image for every number of rows and every signed type, including mixed signs, removal or addition of several cells in one step, negative final widths, and zero steps. The tuple-only question with no specified type is recovered by running the same intrinsic condition on the compatible unit-sign choices. The ordinary standard subtype is already covered by #27298 v4672/a3912, which in particular gives the ordinary characterization asked in [Pfannerer–Swanson Problem 2.17](https://arxiv.org/pdf/2510.07744#page=7).

## Proof and verification

Scope: [Gaetz–Pechenik–Pfannerer–Striker–Swanson, Combinatorial Theory 4(2), #15, Remark 6.15](https://escholarship.org/content/qt1jb964jk/qt1jb964jk.pdf#page=41). The result characterizes the image for every number of rows and every signed type, including mixed signs, removal or addition of several cells in one step, negative final widths, and zero steps. The tuple-only question with no specified type is recovered by running the same intrinsic condition on the compatible unit-sign choices. The ordinary standard subtype is already covered by #27298 v4672/a3912, which in particular gives the ordinary characterization asked in [Pfannerer–Swanson Problem 2.17](https://arxiv.org/pdf/2510.07744#page=7).

## 1. The tests

Let the row count be \(r\ge1\), the prescribed type be \(c=(c_1,\ldots,c_n)\) with \(c_j\in\{0,\pm1,\ldots,\pm r\}\), and \(M=\sum_j|c_j|\). Give the permanent labels the cyclic indices \(0,\ldots,M-1\). Expand the type into the signs \(\epsilon_x\in\{-1,1\}\) by using the sign of \(c_j\) for \(|c_j|\) consecutive labels. A zero \(c_j\) contributes an empty block. In a proposed tuple, the endpoint permutations \(\sigma_0,\sigma_r\), if included, must be the identity as in Remark 6.3. Work with the internal permutations \(\sigma_i\) for \(1\le i<r\); each must be a fixed-point-free permutation of the \(M\) labels. If \(M=0\), the unique tuple consists of empty permutations, and it corresponds to the path of only zero shapes.

Suppose \(M>0\). Let \(K=(\sum_x\epsilon_x)/r\) and reject if this is nonintegral. Here \(K\) is allowed to be negative. Define
\[
   D_i(x)=(x-\sigma_i^{-1}(x))\bmod M\in\{1,\ldots,M-1\},\qquad
   \ell_t(x)=(x-t)\bmod M\in\{0,\ldots,M-1\}.
\]
The inputs pass if and only if the following four tests hold.

1. **Signed ordering and total row widths.** For every label \(x\), the sequence \((\epsilon_x D_i(x))_{i=1}^{r-1}\) is weakly increasing. With \(n_-\) the number of negative signs require
   \[
            \sum_{x=0}^{M-1}D_i(x)=M(n_-+iK)
            \qquad(1\le i<r). \tag{1}
   \]
2. **Dominant signed prefixes.** At cut \(t\), assign label \(x\) the row
   \[
   R_t(x)=
   \begin{cases}
       1+\#\{\,i:D_i(x)\le \ell_t(x)\,\}, &\epsilon_x=1,\\
       1+\#\{\,i:D_i(x)>\ell_t(x)\,\}, &\epsilon_x=-1 .
   \end{cases}
   \]
   Starting from \(\Lambda_{t,0}=\boldsymbol0\), form the cumulative vectors
   \[
      \Lambda_{t,j}=\sum_{s=0}^{j-1}\epsilon_{t+s}
                       \mathbf e_{R_t(t+s)}\qquad(0\le j\le M),
   \]
   where label subscripts are cyclic. Require every one of these vectors to be weakly decreasing in its row index. Formula (1) forces \(\Lambda_{t,M}=K\mathbf1\) at each cut, as proved below.
3. **Local compatibility of adjacent cuts.** For every \(t\in\mathbb Z/M\) and \(1\le j<M\), put \(x=t+j\), \(u=R_t(x)\), and \(\eta=\Lambda_{t+1,j-1}\). Let the equal-value block of row \(u\) in \(\eta\) be the maximal consecutive set of indices on which \(\eta\) has value \(\eta_u\) and that contains \(u\). Require \(R_{t+1}(x)\) to be the first row of this block when \(\epsilon_x=1\), and its last row when \(\epsilon_x=-1\).
4. **Original block readings.** At cut 0, in each type block list the signed row numbers \(\epsilon_x R_0(x)\) in order of its labels. Require the list to be strictly increasing in the ordinary integer order. In particular negative blocks list their distinct row indices from bottom to top. An empty block passes.

For a passing tuple, take the signed row sets in test 4 as the successive columns to add or remove, including zero blocks. This is the unique rectangular fluctuating tableau of the specified type with the tuple. Given type, the tests take \(O(rM^2+n)\) arithmetic operations using arrays of inverse positions and processing two cuts at a time. If only the tuple and \(r\) are given, test the \(M\)-letter sign words with the first ordering test, take each surviving sign word as a unit type, and eliminate those failing the other tests. Existence for some sign word is equivalent to existence in the original question: any rectangular fluctuating tableau has an oscillization of unit type with the same tuple by Lemma 6.10. This finite search ranges over unit-sign types, without enumerating tableaux.

## 2. Signed antiexcedances and the displacement constraints

Define the permanent-label antiexcedance set at cut \(t\) by
\[
   A_i(t)=\{x:\ell_t(\sigma_i^{-1}(x))>\ell_t(x)\}.
\]
An equivalent condition is \(\ell_t(x)<D_i(x)\). Indeed, in the order starting from \(t\), the predecessor of \(x\) has rank \(\ell_t(x)-D_i(x)\bmod M\), and this is larger than the rank of \(x\) exactly when this expression wraps. The signs are permanent labels, and a genuine tuple on oscillating tableaux satisfies Theorem 6.12: \(x\) is in \(A_i(t)\) if and only if its positive step lies in one of the first \(i\) rows, or its negative step lies below row \(i\), at the indicated cut. The theorem at any cut follows from the cut 0 theorem and cyclic conjugation in Theorem 6.7(iii), applied to the **unit** type.

For a positive label the membership pattern in \(i\) must be zeros followed by ones, for a negative label ones followed by zeros. This is equivalent at all cuts simultaneously to the signed ordering condition in test 1: as \(t\) varies, \(\ell_t(x)\) passes through all residues, and comparing two thresholds has the required implication for every residue exactly when the thresholds are ordered. Given this pattern the row is uniquely determined and is just \(R_t(x)\) above. The identity holds with empty lists of internal borders when \(r=1\).

Advancing the cut moves \(t\) from first to last, and keeps the mutual order of all other labels. Because every internal permutation has no fixed point, the only two antiexcedance changes at cut \(t+1\) concern \(t\) and \(\sigma_i(t)\). The former ceases to be an antiexcedance, the latter becomes one. Thus
\[
    A_i(t+1)=(A_i(t)\setminus\{t\})\cup\{\sigma_i(t)\}. \tag{2}
\]
This preserves \(|A_i(t)|\). A given head \(x\) belongs to \(A_i(t)\) at exactly \(D_i(x)\) cuts, so its constant cardinal is \(\sum_xD_i(x)/M\). By the row reconstruction the cardinal also equals the number of positive steps in the first \(i\) rows plus the number of negative steps below row \(i\). It is therefore \(n_-\) plus the sum of the first \(i\) signed total row changes. The full sum over all rows is \(rK\). Consequently (1) is equivalent to terminal vector \(K\mathbf1\) at every cut.

## 3. The local test is necessary and sufficient

The underlying growth relation is Definition 3.1 and Definition 3.6 of the published paper. For the signed unit type, its promotion square at adjacent cuts requires
\[
 \Lambda_{t+1,j}
   =\operatorname{sort}\bigl(
        \Lambda_{t,j+1}+\Lambda_{t+1,j-1}-\Lambda_{t,j}
       \bigr)
 \qquad (1\le j<M). \tag{3}
\]
Here the top row of the square is the consecutive pair of ranks \(j,j+1\) of cut \(t\), and the lower row the ranks \(j-1,j\) of cut \(t+1\). The square is used with bottom boundary shapes \(\Lambda_{t+1,0}=0\) and \(\Lambda_{t+1,M}=K\mathbf1\). Before sorting, the vector on the right of (3) is \(\eta+\epsilon_x\mathbf e_u\) with the data of test 3. Sorting a weakly decreasing integer vector after adding one to entry \(u\) has the effect of adding one to the first position of its old equal-value block. Other entries to the left exceed \(\eta_u\) by at least one and therefore need no change. Subtracting one analogously acts at the last position of the block. This proves that (3) is precisely test 3, including ties, zero and negative entries. In particular the test uses only local comparisons of independently reconstructed shapes.

For necessity, take a rectangular fluctuating tableau \(T\) of the stated type. Its oscillization \(U=\operatorname{osc}(T)\) is rectangular of sign type \((\epsilon_x)\), and its tuple is unchanged (Lemma 6.10). At each cut \(t\), a micro-step of promotion on \(U\) advances the permanent label order by one. The actual \(t\)-th promoted tableau is the signed path reconstructed by the antiexcedance theorem and the equivariance already checked. Dominance and the constant endpoint give tests 1 and 2. The growth squares in its original promotion give test 3. The division into strictly increasing signed packets at cut 0 is exactly the paper's Definition 2.16 of oscillization, which gives test 4.

For sufficiency, the first two tests give a valid rectangular signed unit path \(U_t\) at each cut. The lower row of the promotion diagram of \(U_t\) is uniquely specified by its initial shape, the local growth rule and the terminal shape. By test 3 and the two endpoints, \(U_{t+1}=P(U_t)\) with the proper rotated signed type, also for the closing cut from \(M-1\) to 0. It remains to check equality of the actual and proposed tuples; merely constructing \(U_0\) from cut 0 would not pay this obligation. Let \(\widetilde{\sigma}_i\) be the actual promotion permutations of \(U_0\). At every cut, \(U_t=P^t(U_0)\) has the same signed row data as the proposed tuple. Thus the actual antiexcedance sets at all cuts equal the proposed \(A_i(t)\), by Theorems 6.7 and 6.12. For a fixed-point-free permutation (2) recovers its image of each label \(t\) as the unique new element of \(A_i(t+1)\). Hence \(\widetilde{\sigma}_i(t)=\sigma_i(t)\) for all \(i,t\).

Test 4 permits merging the consecutive unit steps of \(U_0\) into the signed skew column of size \(c_j\) in each block. All altered rows are distinct and their sign is the prescribed one. The endpoints of each merged step are original dominant vectors of \(U_0\), so each merged step is a legal fluctuating-tableau skew column by Definition 2.1. Its oscillization in the source signed order is exactly \(U_0\), including recovery of the zero-type positions. Its tuple is therefore the desired one by Lemma 6.10. This also proves uniqueness for specified type because \(R_0\) and the packet grouping were forced. Inverse symmetry \(\sigma_{r-i}=\sigma_i^{-1}\) follows for any passing tuple from the actual tuple equality and Theorem 6.7(ii); it may be imposed as a preliminary check.

## 4. Exact check and scope of inherited tools

Run CORESEARCH_27305_SIGNED_IMAGE.py with Python. It independently generates original fluctuating tableaux by signed skew-column choices, applies the source growth relation by explicit sorting, and extracts the actual permanent-label crossings by changes of row over a full circuit. It checks 6,148 small types and 3,108 attained tableaux, and scans all inverse-paired candidate tuples on 14 selected rank-three types, totaling 2,984 candidate tuples. The mixed published fixture fits the result: in Figure 2.2 and Example 6.2, the three given permutations decode the type \((2,-1,3,1,-2,2,-1)\) to signed row sets \((1,2),(-4),(1,3,4),(2),(-3,-2),(3,4),(-1)\).

The antiexcedance encoding, local rule, oscillization and equivariance are inherited from the original GPPSS paper. The step paid here is the compatibility test on the **input** tuples across all unit cuts with an exact return by (2) and signed packet merging. This transfers the cut update and cyclic-displacement step of #27298 v4672 beyond ordinary tableaux. The ordinary row/column hole inequalities used in v4672 are replaced by the signed equal-value-block constraints (3), which handle removals and generalized partitions as well as additions. Pfannerer–Swanson Corollary 1.3 concerns a stacked standard subfamily and Patrias–Pechenik–Striker arXiv:2508.10969v2 has particular digraph characterizations. Exact searches of subsequent versions, author bibliographies and public GitHub/Lean did not locate the full signed characterization.
