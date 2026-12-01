# The asymptotically typical Kuratowski local collapse is type 57

[Research question card](../../../problems/open-systems/the-asymptotically-typical-kuratowski-local-collapse-is-type-57-827df96a-1e1.md)

## Original problem

For each integer n >= 1, choose one representative X of every homeomorphism class of n-point topological spaces and, over all pairs (X,A) with A subseteq X, let p_n^psi(j) and p_n^phi(k) be the relative frequencies of psi(A)=j (1 <= j <= 70) and phi(A)=k (1 <= k <= 30). Here b is closure, i is interior, f is boundary, and operator products denote composition; phi(A) is the local-collapse number of the closure-complement operator family K^0={id,b,i,bi,ib,bib,ibi}, and psi(A) is the local-collapse number of K^0 together with the boundary operators. In particular, psi(A)=38 iff phi(A)=11, namely bib A != bA, ibi A != iA, bib A != biA, bib A=ibA, and ibi A=biA; psi(A)=49 iff phi(A)=18, namely A != iA, ibi A != iA, bib A != ibA, and bi A=bA; and psi(A)=50 iff phi(A)=19, namely A != bA, bib A != bA, ibi A != biA, and ib A=iA. Is it true that, as n tends to infinity, p_n^psi(38) is asymptotically no greater than p_n^psi(j) for every 1 <= j <= 70, while p_n^psi(49)=p_n^psi(50) is asymptotically no smaller than p_n^psi(j) for every 1 <= j <= 70; and, equivalently at the corresponding closure-collapse level, p_n^phi(11) is asymptotically no greater than p_n^phi(k) for every 1 <= k <= 30, while p_n^phi(18)=p_n^phi(19) is asymptotically no smaller than p_n^phi(k) for every 1 <= k <= 30?

[Section 4.1](https://arxiv.org/abs/2210.10928)

## Result

Use precisely one representative of every n-point homeomorphism class, then all equally weighted subsets of the chosen representative. As n→∞, the single types \psi=57 and \phi=24 each have probability tending to 1, and all other types have probability tending to 0. In particular the commonest-type prediction is false, in the limiting, eventual comparison, and leading-probability senses. Complement gives exact equality between types 49 and 50 (and 18 and 19) for each n. Type 38 and type 11 tie at zero with all other nonmodal types in the limit; this result does not compare their smaller-probability scales or decide eventual rarest rankings.

## Proof and verification

Original: Mark Bowron, *Boundary-Border Extensions of the Kuratowski Monoid*, arXiv:2210.10928v4, §4.1 p.20 after Corollary 8 and Table 8 on pp.17–18, https://arxiv.org/pdf/2210.10928v4#page=20. The paper reports an apparent asymptotic mode \psi=49,50 (and \phi=18,19) and a rarest type \psi=38 (\phi=11) after enumerating spaces through 11 points.

**Scope.** Use precisely one representative of every n-point homeomorphism class, then all equally weighted subsets of the chosen representative. As n→∞, the single types \psi=57 and \phi=24 each have probability tending to 1, and all other types have probability tending to 0. In particular the commonest-type prediction is false, in the limiting, eventual comparison, and leading-probability senses. Complement gives exact equality between types 49 and 50 (and 18 and 19) for each n. Type 38 and type 11 tie at zero with all other nonmodal types in the limit; this result does not compare their smaller-probability scales or decide eventual rarest rankings.

## Transfer from labeled orders to the source sampling

Write \(P_n\) and \(U_n\) for the labeled and unlabeled numbers of n-point partial orders. Kleitman–Rothschild's theorem, *Asymptotic Enumeration of Partial Orders on a Finite Set*, Trans. AMS 205 (1975), 205–220, doi:10.1090/S0002-9947-1975-0369090-9, §§3–4, gives \(P_n=(1+O(1/n))Q_n\) for its class \(Q\), with three levels having sizes \(n/4+o(n),n/2+o(n),n/4+o(n)\), and every element of the middle level has \(n/8+o(n)\) upper neighbors. Each bottom element has a middle neighbor (indeed \(n/4+o(n)\) of them), so by transitivity also has at least \(n/8+o(n)\) maximal elements above it. Middle elements have lower neighbors, so the top level is exactly the maximal elements. The logarithmic count is \(\log_2 P_n=n^2/4+3n/2+O(\log n)\). These precise properties of the class \(Q\), including degrees, can be read in the public author article copy at https://www.researchgate.net/publication/243778189_Asymptotic_Enumeration_of_Partial_Orders_on_a_Finite_Set. The AMS PDF route returned HTTP 403 in this check.

Prömel, *Counting unlabeled structures*, J. Combin. Theory Ser. A 44 (1987), 83–93, https://www.sciencedirect.com/science/article/pii/0097316587900616 and author's exposition https://www.mat.univie.ac.at/~slc/s/sc15proemel.pdf#page=4, gives \(U_n=(1+o(1))P_n/n!\). If an invariant set of labeled orders has count \(B_n=o(P_n)\), the number of its unlabeled classes is bounded by \(B_n/n!+(U_n-P_n/n!)=o(U_n)\): in each orbit of size \(s\) the nonnegative discrepancy is \(1-s/n!\). This shows that almost every unlabeled poset belongs to the class in the preceding paragraph. In particular there is no need to replace the source's sampling with uniform labeled spaces.

Every n-point finite topology is specified up to homeomorphism by the specialization partial order on its Kolmogorov quotient and the positive sizes of the fibers over its vertices, modulo order automorphisms. Thus the number of non-\(T_0\) classes is at most
\[
 \sum_{m=1}^{n-1}\binom{n-1}{m-1}U_m.
\]
From the displayed estimates, \(U_{j-1}/U_j=2^{-j/2+O(\log j)}\), hence for all sufficiently large j it is at most \(2^{-j/3}\). For \(m=n-k\ge n/2\), \(\binom{n-1}{m-1}U_m/U_n\le (n 2^{-n/6})^k\). The sum of these terms tends to zero. For \(m<n/2\), use \(U_m\le P_m\le 2^{m^2/4+O(m+\log(m+1))}\), the binomial bound \(2^n\) and \(U_n=2^{n^2/4-O(n\log n)}\), giving a vanishing sum there too. Since every representative has exactly \(2^n\) subsets, these topological probabilities transfer directly to the pairs in the question.

## The local collapse with overwhelming probability

Use the convention that open sets are upsets in the specialization order. Let \(V\) be the top level and \(D=X\setminus V\). In an order in Q, each point of D has at least \(cn\) maximal points strictly above it, for a fixed \(c>0\) and all sufficiently large \(n\). Take a uniformly random subset \(A\). With conditional probability at least \(1-2n2^{-cn}\), every point of D has above it a point of \(V\cap A\) and a point of \(V\setminus A\). With additional failure probability at most \(2\,2^{-|D|}\), the intersection \(A\cap D\) is neither empty nor all of D. Put \(I=V\cap A\) and \(J=D\cup I\).

By the two types of witnesses above each nonmaximal element, closure b and interior i obey
\[
 iA=I,\quad bA=J,\quad bI=J,\quad iJ=I,\quad iD=\varnothing,\quad bV=X.
\]
Also \(bD=D\) and \(iV=V\). Consequently \(bA=biA=bibA\), \(iA=ibA=ibiA\), with A, I and J pairwise distinct. These are precisely the \(\mathbf K^0\) equalities of \(\phi=24\) in the source's Table 8. For the boundary \(fA=bA\cap b(A^c)\), one gets \(fA=D\); also \(fI=fJ=fD=D\) by the same formulas. Thus
\[
 fA=ffA=fbA=fiA=fibA=fbiA=D,\qquad bifA=fifA=ifA=\varnothing.
\]
This gives \(\psi=57\) at \(\phi=24\) by Table 8. Alternatively the 17 positive operators and their complements evaluate into the ten distinct sets \(A,I,J,D,\varnothing\) and their complements. These two groups are disjoint because I is a proper nonempty subset of V, A uses a proper nonempty part of D, J includes D, and complements have the opposite V trace where it is I or \(V\setminus I\). This also verifies the exact remainder count in the table. Under the source sampling the preceding event has probability tending to 1. The exact complement permutation in Table 8 gives the asserted equalities of the dual types for every n.

## Relation to prior work

The proof uses the original 1975 three-level theorem and the original 1987 orbit comparison as counting inputs. The local collapse transfer is new to this argument. Bowron's later *Kuratowski Monoids on Posets*, arXiv:2504.14475v2, studies a pseudocomplement monoid in a different construction and does not compute frequencies of the topological \(b,i,f\) operations over uniform unlabeled finite spaces. Title/author, frequency, first-order finite-order, and GitHub/Lean searches found no same-population calculation of this type 57/24 law.
