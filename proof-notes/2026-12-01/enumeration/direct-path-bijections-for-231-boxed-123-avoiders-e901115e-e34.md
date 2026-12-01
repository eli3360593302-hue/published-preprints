# Direct path bijections for $(231,\boxed{123})$-avoiders

[Research question card](../../../problems/enumeration/direct-path-bijections-for-231-boxed-123-avoiders-e901115e-e34.md)

## Original problem

Construct direct combinatorial bijections to the named A004148 families for the (231, boxed 123)-avoiding permutations of Theorem 5, with the exact index shift; peakless Motzkin paths and Dyck paths with neither UUU nor DDD.

Classical unrestricted 231 avoidance and 123 occurrence whose enclosing rectangle has no other permutation point. Arbitrary finite size; empty cases and source shift included. No extra statistic demanded.

[§5 paragraph beginning “Another open problem”; Theorem 5 enumeration and following proof (author PDF physical pp.10–13 https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/mesh.pdf#page=13)](https://doi.org/10.1016/j.dam.2012.08.015)

## Result

Finally the assembled words avoid mixed boxed occurrences. If two chosen entries $u<v$ are from $L$ and the top is $N$ or in $R$, use the terminal consecutive descent $a+1,a$ in $L$. For $v=a$, the unused $a+1$ blocks the rectangle. For $v\ne a$, necessarily $u<a$, since otherwise $u,v,a$ is $231$ in $L$; the unused $a$ blocks. If there is one chosen entry in $L$ and an increasing chosen pair in $R$, the later of that pair must occur after $x+1,x$ (the minimum of $R$ and its predecessor). It cannot be either member of the descent, and if it were before this descent, the pair followed by $x$ would form $231$. So at least one of $x+1,x$ is an unused blocker between the chosen entry of $L$ and the top entry. The remaining mixed option with $N$ as a nonfinal entry cannot be increasing. For $231$, different blocks cannot contribute a forbidden triple because the left interval is smaller than the right one, and $N$ has no descending pair that crosses this split. This proves the table and both reconstruction rules.

## Proof and verification

**Range.** For every \(n\ge0\) there are explicit bijections from the permutations of \([n]\) avoiding classical \(231\) and boxed \(123\) to peakless Motzkin excursions of length \(n+1\) and to Dyck paths of semilength \(n\) avoiding \(UUU,DDD\). The maps use the split at the largest value and literal path first returns, and have direct inverses.

**Original question.** Avgustinovich, Kitaev and Valyuzhenich, *Avoidance of boxed mesh patterns on permutations*, Discrete Applied Mathematics 161 (2013), 43–51, opens precisely this bijective question in §5. Theorem 5 defines its \(a(n)\); Theorem 6 supplies the shifted A004148 enumeration and proves the maximum-split recurrence. We use the source's two local inflations from the latter proof. The new step matches the four actual permutation cases separately to reversible first-return operations in each named path model. [Version of record](https://doi.org/10.1016/j.dam.2012.08.015), [author manuscript, physical pp. 9–13](https://spider-v.science.strath.ac.uk/sergey.kitaev/Papers/mesh.pdf#page=13), [A004148](https://oeis.org/A004148).

## 1. The permutation split

Write \(A\) for the class in the statement, including its empty permutation. A boxed \(123\) is an increasing triple with no other point strictly between the outer positions and the outer values. Integer graphs of permutations have no additional points on the edges of that rectangle, so this is the original convention.

For nonempty \(\pi\in A\), write \(\pi=L\,N\,R\), where \(N=|\pi|\). Classical \(231\) gives \(L<R\) in value, since otherwise \(l,N,r\) is \(231\). Thus \(L\) is the initial value interval and \(R\) is the complementary interval below \(N\). If \(L\) is nonempty, let \(\alpha\) be obtained by deleting its last entry and standardizing. If both \(L\) and \(R\) are nonempty, let \(\beta\) be empty for a singleton \(R\); otherwise standardize \(R\) after deleting its second-smallest entry. The four disjoint cases are
\[
\begin{array}{c|l|l}
\text{case}&\text{test}&\text{free data}\\\hline
0&\pi=\varnothing&\text{none}\\
1&L=\varnothing&\gamma=\operatorname{st}(R)\in A\\
2&L\ne\varnothing,\ R=\varnothing&\alpha\in A\\
3&L,R\ne\varnothing&\alpha,\beta\in A .
\end{array}
\]
The inverse in case 1 prepends the new maximum. In cases 2 and 3, a nonempty \(\alpha\) is inflated at its last entry with the decreasing consecutive pair \(21\) on that rank, giving \(L\). The empty \(\alpha\) gives \(L=1\). In case 3 a nonempty \(\beta\) is inflated at its least entry by \(21\), giving the standardized \(R\). The empty \(\beta\) gives the standardized \(R=1\). Move the labels of \(R\) up by \(|L|\) and insert the maximum between the blocks. The sizes in cases 1, 2 and 3 are \(1+|\gamma|,\ 2+|\alpha|\) and \(3+|\alpha|+|\beta|\).

Here are the structural checks behind the split. If \(|L|\ge2\), its last two entries form a descent, since a consecutive increasing triple ending at \(N\) would be boxed. They must be consecutive values \(a+1,a\); a value between them could only occur earlier in \(L\), giving \(231\). If \(L,R\ne\varnothing\) and standardized \(R\) is decreasing, its minimum \(x\) is preceded by \(x+1\) unless \(R\) is a singleton. Otherwise, let \(x,y\) be its first adjacent ascent. The earlier elements of \(R\) decrease and are above \(x\). Take the maximum \(t\) among those strictly below \(y\); such a \(t\) must exist or the triple formed by the final entry of \(L\) and \(x,y\) would be boxed. No entry less than \(t\) can follow \(y\), since \(t,y\) followed by such an entry would form \(231\). It follows that \(x\) is the minimum of \(R\) and the whole run of values from \(x+1\) through \(t\) occurs in the decreasing prefix, with \(x+1\) immediately before \(x\).

Localized inflation and contraction preserve the class in both directions. A pair of consecutive positions and consecutive ranks can never contribute both of its decreasing entries to \(231\) or \(123\): the descent of \(231\) at adjacent positions has its other value strictly between its endpoints. Classical \(231\) occurrences using only one representative of the pair project through contraction, and each occurrence after contraction lifts. Every boxed \(123\) in an inflated word also projects to a boxed \(123\). Any blocker at another collapsed value would have produced a blocker before contraction as well. Conversely, for the contractions actually used here, if a new boxed occurrence used the collapsed point, that point is either the last entry of the block or its least entry. In the last-entry case it can be used only as the maximum of the increasing triple. Lift it to the earlier, larger representative, leaving the other representative to its right. In the least-entry case it can be used only as the minimum. Lift it to the later, smaller representative, leaving the other to its left. Any other boxed triple after contraction would lift unchanged, since two adjacent positions with adjacent values cannot be separated by the rectangle endpoints of a triple using neither.

Finally the assembled words avoid mixed boxed occurrences. If two chosen entries \(u<v\) are from \(L\) and the top is \(N\) or in \(R\), use the terminal consecutive descent \(a+1,a\) in \(L\). For \(v=a\), the unused \(a+1\) blocks the rectangle. For \(v\ne a\), necessarily \(u<a\), since otherwise \(u,v,a\) is \(231\) in \(L\); the unused \(a\) blocks. If there is one chosen entry in \(L\) and an increasing chosen pair in \(R\), the later of that pair must occur after \(x+1,x\) (the minimum of \(R\) and its predecessor). It cannot be either member of the descent, and if it were before this descent, the pair followed by \(x\) would form \(231\). So at least one of \(x+1,x\) is an unused blocker between the chosen entry of \(L\) and the top entry. The remaining mixed option with \(N\) as a nonfinal entry cannot be increasing. For \(231\), different blocks cannot contribute a forbidden triple because the left interval is smaller than the right one, and \(N\) has no descending pair that crosses this split. This proves the table and both reconstruction rules.

## 2. Peakless Motzkin excursions

Let \(H=(1,0)\), \(U=(1,1)\), \(D=(1,-1)\); peakless means there is no consecutive \(UD\). The forward map \(\Phi\) in the order of the cases above is
\[
H,\qquad
H\,\Phi(\gamma),\qquad
U\,\Phi(\alpha)\,D,\qquad
U\,\Phi(\alpha)\,D\,\Phi(\beta).
\]
An excursion of positive length starts with \(H\) or \(U\). In the first case, the tail is empty exactly for the word \(H\) itself. In the second case, the first return is the unique closing \(D\), and its interior is nonempty because the path is peakless. The tail after the matching \(D\) is empty or nonempty and distinguishes cases 2 and 3. Recursively decoding these blocks and assembling the resulting permutations is the inverse. Each formula yields length one greater than the permutation's size, including the empty permutation.

## 3. Dyck paths with neither \(UUU\) nor \(DDD\)

Use the forward map \(\Psi\) in the same case order:
\[
\epsilon,\qquad
UD\,\Psi(\gamma),\qquad
UUDD\,\Psi(\alpha),\qquad
UUD\,\Psi(\alpha)\,UDD\,\Psi(\beta).
\]
For the inverse, take a nonempty path's primitive first-return prefix \(UQD\). If \(Q=\epsilon\), the prefix is \(UD\). Otherwise \(Q\) is a Dyck excursion, and it must have its first ascent and last descent both of length one. This forces initial \(UD\) and final \(UD\), each at ground relative to \(Q\). They are the same ground peak exactly if \(Q=UD\). When distinct, write \(Q=UD\,T\,UD\) with an arbitrary restricted Dyck excursion \(T\) between them. Thus the three possible first-return types are \(UD\), \(UUDD\) and \(UUD\,T\,UDD\), and their suffixes are arbitrary restricted excursions. All boundaries in these concatenations break runs of like steps, except the chosen double ascent and double descent, which are already broken on their other sides. The recursive inverse is unique. Sizes are now exact semilengths \(0,n\) as prescribed, matching the differently shifted Motzkin indexing.

For example, \(\pi=132\) has singleton blocks on the two sides of \(3\). Both child permutations are empty. Its images are \(UHDH\) and \(UUDUDD\). The inverse of either path selects case 3 with exactly these two empty children.

## 4. Verification and coverage

The independently generated domains in the companion checker range over all literal permutations, peakless Motzkin paths, and bounded-run Dyck paths through \(n=9\), with \(n+1\) Motzkin steps. Both image equalities and both inverses are checked on labeled objects, with counts \(1,1,2,4,8,17,37,82,185,423\). The proof above covers every finite length.

The source already gives the recurrence and the cardinalities. Baril, Flórez and Ramírez, AJC 94(3) (2026), pp.355–357, give bijections for Dyck paths with peak heights in one prescribed residue class. Janus-thread work gives another permutation and peakless-Motzkin correspondence with a different input class. Neither provides the above map from the AKV source class. The production catalogue and current exact keyword checks located no same-scope direct solution. [Baril–Flórez–Ramírez](https://ajc.maths.uq.edu.au/pdf/94/ajc_v94_p333.pdf#page=24), [Janus threads, Theorem 5.6](https://dmtcs.episciences.org/en/articles/1279/download#page=20).
