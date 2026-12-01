# Odd-square contamination via exact dilation of rectangle closures

[Research question card](../../../problems/enumeration/odd-square-contamination-via-exact-dilation-of-rectangle-closures-95c84382-791.md)

## Original problem

Prove or disprove α_(2k+1,2k+1)=A006318(k) for all integers k≥1. The author proposes a direct 2413/3142 avoidance characterization of the odd-coordinate seed permutations.

Full original (2k+1)-by-(2k+1) finite grid; start exactly at seed cells without neighborhood fill and evolve by original orthogonal and opposite-diagonal two-supporter rules. Proposition 9 and Theorem 1 reduce optimal candidates to odd-coordinate permutation matrices with k+1 points.

[§5.3 Conjecture 3, equation (14), Proposition 9 and following paragraph; §2.1 local rules (a)-(h).](https://arxiv.org/html/2509.12756v3#S5.SS3)

## Result

For every $k\ge1$, the optimal seed sets on the original $(2k+1)$-square are precisely the odd dilations of permutation matrices of $\operatorname{Av}_{k+1}(2413,3142)$. In fact the terminal closures of every pair of corresponding seeds are related rectangle by rectangle. In particular the count is $\mathrm{A006318}(k)$.

## Proof and verification

**Scope.** For every \(k\ge1\), the optimal seed sets on the original \((2k+1)\)-square are precisely the odd dilations of permutation matrices of \(\operatorname{Av}_{k+1}(2413,3142)\). In fact the terminal closures of every pair of corresponding seeds are related rectangle by rectangle. In particular the count is \(\mathrm{A006318}(k)\).

## Two update rules and a common interval process

Put \(n=k+1\). The coarse square has coordinates \([n]^2\) and the ordinary two-neighbor bootstrap update using two orthogonal neighbors of a target. The fine square has coordinates \([2n-1]^2\), uses the original rules (a)–(h), and has initial seeds \((2i-1,2\pi(i)-1)\) for \(\pi\in S_n\). The coarse seeds are \((i,\pi(i))\). For a coarse integer interval \(I=[a,b]\), write \(D(I)=[2a-1,2b-1]\), including all intermediate coordinates.

Start with the \(n\) singleton rectangles of the coarse seed. Maintain a family \(I\times J\) whose row intervals \(I\) are disjoint and partition \([n]\) and whose column intervals \(J\) do the same. When two rectangles have consecutive intervals on both axes, replace them by their bounding box. Consecutive means disjoint intervals at distance one, in either order separately on each axis. The operation preserves both partitions.

For any such merge, the coarse rule fills the merged rectangle and the fine rule fills its dilation from the two filled dilations. Reflect axes to put the two rectangles northwest and southeast. Write the two closest corner cells as \((r,c)\) and \((r+s,c+s)\), with \(s=1\) coarse or \(s=2\) fine.

- For \(s=1\), the two other corners of the central two-by-two square each acquire one orthogonal neighbor from each of the two seeds.
- For \(s=2\), first add the midpoint by the opposite-diagonal rule. Next add the four side-middle cells of the central three-by-three square, each by its orthogonal neighbors at the midpoint and one closest corner. The other two corners then each have two orthogonal neighbors.

To extend the now filled central square to the bounding box, first fill its column strip \(c,\ldots,c+s\) through all upper rows by working upwards, left to right in each row. Column \(c\) is already occupied there by the northwest rectangle and each new cell uses its left and lower neighbors. Fill the same strip through all lower rows by working downwards, right to left in each row using the southeast rectangle's column \(c+s\) and a cell above. Then extend the filled strip to the left column by column, from top to bottom within each column. Each such column already contains the northwest rectangle's initial rows, so the remaining cells always have an upper and right neighbor. Extend to the right by the reverse vertical direction starting from the southeast rectangle's initial rows. This uses only orthogonal rules and works with one-row or one-column starting rectangles.

Apply merges until none remains. The resulting rectangle union is closed under the coarse rule. Two supporters from the same rectangle can produce only a cell in that rectangle, since the target lies in their bounding box. For supporters from two different rectangles, both coordinate separations are at least one by the partition invariant. Orthogonal supporters have Manhattan distance two, so the two coordinate separations would both be one. Such consecutive intervals would be a remaining merge.

In the fine model the dilation of this union is likewise closed. Both coordinate separations for supporters in distinct rectangles are now at least two, since their disjoint coarse intervals had odd dilated endpoints. Every original supporter pair has each coordinate separation at most two. A proposal from two distinct rectangles could therefore only have separations \((2,2)\), implying consecutive coarse intervals on both axes. There is no such pair after termination. A same-rectangle pair again produces a cell in its bounding box. Thus in both models the terminal rectangle union is reachable and closed, so it is the literal closure of the given seed. This reasoning also proves independence of the merge order at the level of the final filled sets.

## Return to optimal sets and the Schröder count

Any successful original seed has a cell in both boundary rows and columns and no two consecutive clean rows or columns. A first new cell in either initially empty end row or column, or in a pair of adjacent initially empty rows or columns, is impossible from the original local offsets. This is also the original Lemma 1 and Proposition 1(C). Consequently there are at least \(n\) occupied rows and columns. Equality forces the unique alternating occupied layout in each axis. The increasing permutation fills by the merges just proved, so \(n\) is the minimum. Every optimal set is consequently an odd dilation of one permutation matrix on the coarse square. This also follows from the original Proposition 9 and Theorem 1.

A coarse permutation seed fills if and only if it can be built from the singleton by direct and skew sums. Indeed a successful merge history gives a binary tree. Each rectangle's leaves occupy all row and column ranks in its two defining intervals. Two children partition those intervals into consecutive blocks, so their assembly is a direct or skew sum. Conversely, evaluate any direct/skew sum construction from the leaves upward, carrying out the corresponding valid rectangle merges. The classical equivalence of this class with avoidance of \(2413,3142\) is used here, as is the earlier result that it enumerates ordinary permutation-matrix percolation. [Shapiro–Stephens 1991](https://doi.org/10.1137/0404025) · [Bose–Buss–Lubiw, separable permutations](https://doi.org/10.1016/S0020-0190(97)00209-3).

For completeness, let \(S(z)\) be the ordinary generating function of nonempty direct/skew separable permutations. A nontrivial member is either direct-sum decomposable or skew-sum decomposable, with disjoint cases by the impossibility of two contrary cuts. The two cases have equal count by value complement. If \(A(z)\) counts sum-indecomposable members, then \(A=z+(S-A)\). The unique maximal direct-sum decomposition gives \(S=A/(1-A)\). Hence \(S^2+(z-1)S+z=0\), and \(R=S/z\) satisfies \(R=1+zR+zR^2\). This is the large Schröder series from index zero, giving exactly \([z^{n-1}]R=\mathrm{A006318}(n-1)\) in the original model. [OEIS A006318](https://oeis.org/A006318).

## Prior and replay

Shapiro–Stephens, SIAM Journal on Discrete Mathematics 4 (1991), 275–280, already count the ordinary, undilated two-neighbor closure of permutation matrices. The above argument uses the original lattice and its additional diagonal updater to prove a simultaneous return to that model, including every nonpercolating terminal cell, and then counts the original optimal sets. The transfer is the scope of this contribution. The latest arXiv v3 retains Conjecture 3, and searches of its original terms, the original arXiv number, the relevant GitHub Left to Solve repository and target indexes did not locate this bridge. The guessed direct Left to Solve slug was unavailable. Earlier separable-permutation characterizations and enumeration are credited.

The companion mehiri_nadji_square_check.py compares actual coarse and fine cell updates to common interval mergers and literal \(2413,3142\)-avoidance for each permutation through \(n=7\), checking full closures even for failed seeds.
