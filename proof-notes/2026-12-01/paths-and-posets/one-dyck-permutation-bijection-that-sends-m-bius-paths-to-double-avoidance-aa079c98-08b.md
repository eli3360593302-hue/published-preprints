# one Dyck/permutation bijection that sends Möbius paths to double avoidance

[Research question card](../../../problems/paths-and-posets/one-dyck-permutation-bijection-that-sends-m-bius-paths-to-double-avoidance-aa079c98-08b.md)

## Original problem

Find a natural bijection of all ordinary Dyck paths DP(n) with Av_n(tau) for some pattern tau of length 3 which restricts to a bijection from the original Möbius subfamily CMP(n) to Av_n(tau,tau prime) for a further pattern.

Every n>=1, original ordinary Dyck paths and self-compatible Möbius paths from the square convention, preserving one map, forward and inverse; no ordering enumeration or unrelated rank matching.

[Published Problem 1, p.10, and Lemma 10 / §2.2 specifying the square Möbius subfamily by self-pairs of ordinary Dyck paths.](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=10)

## Result

Original: Alexandersson–Linusson–Potka, *The Cyclic Sieving Phenomenon on Circular Dyck Paths*, EJC 26(4) #P4.16, [Problem 1, p.10 of the published PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=10). It asks for a natural bijection from $\mathrm{DP}(n)$ to $\mathrm{Av}_n(\tau)$, for a length-three $\tau$, whose restriction to the original $\mathrm{CMP}(n)$ maps bijectively onto $\mathrm{Av}_n(\tau,\tau')$ for another length-three pattern. We give $\tau=321,\ \tau'=231$ for all $n\ge1$. It is the same deterministic path transform and completion on every path, with an explicit inverse.

## Proof and verification

Original: Alexandersson–Linusson–Potka, *The Cyclic Sieving Phenomenon on Circular Dyck Paths*, EJC 26(4) #P4.16, [Problem 1, p.10 of the published PDF](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=10). It asks for a natural bijection from \(\mathrm{DP}(n)\) to \(\mathrm{Av}_n(\tau)\), for a length-three \(\tau\), whose restriction to the original \(\mathrm{CMP}(n)\) maps bijectively onto \(\mathrm{Av}_n(\tau,\tau')\) for another length-three pattern. We give \(\tau=321,\ \tau'=231\) for all \(n\ge1\). It is the same deterministic path transform and completion on every path, with an explicit inverse.

## 1. Slot encoding of all Dyck paths and of the original subset

Use letters \(U,D\) for the up and down steps of an ordinary Dyck word. At each valley (a \(D\) followed by \(U\)), record the cumulative counts of the two letters after its \(D\). In successive order these are the two increasing lists
\[
 1\le d_1<\cdots<d_r\le n-1,\qquad
 1\le a_1<\cdots<a_r\le n-1,\qquad d_i\le a_i ,
\]
where \(d_i\) counts down steps and \(a_i\) counts up steps. Conversely such a pair determines one Dyck word. Fill with runs \(U^{a_1}D^{d_1}\), successive positive differences of the two lists, and final runs \(U^{n-a_r}D^{n-d_r}\). Valley nonnegativity ensures the resulting walk is Dyck, because the down runs end at valleys or at the final return. The empty pair gives \(U^nD^n\).

Set \(x_i=d_i\), \(y_i=a_i+1\), so \(x_i<y_i\). Make \(n\) numbered slots, with an event \(U\) at each \(x_i\) and an event \(D\) at each \(y_i\). A slot with both events contributes \(DU\) in that order. A slot without events contributes the empty word. The flattened event word is a Dyck word: each \(i\)-th \(D\) has its corresponding \(i\)-th \(U\) in a strictly earlier slot. Conversely if such a slotted word flattens to a Dyck word, the same reasoning gives \(x_i<y_i\). Opposite letters in a tied slot are read \(D\) before \(U\), so strictness of the slot inequality is necessary. The pair \(d_i=x_i,\ a_i=y_i-1\) then recovers the original word. This is a lossless marked Motzkin encoding.

The original square \(\mathrm{CMP}(n)\subseteq\mathrm{DP}(n)\) is the self-pair subfamily, characterized by \(h_f+h_l\ge n\) by ALP Lemma 10 and §2.2. Here \(h_f\) is the first rise length and \(h_l\) the last descent length. This is the square midpoint object of the source, as confirmed by #27113, which distinguishes additional translated copies allowed by the bare circular condition. When at least one valley is present the two heights are \(a_1\) and \(n-d_r\). Therefore the condition is \(d_r\le a_1\), equivalently \(x_r<y_1\). In the slotted code this says that all \(U\) events occur strictly before all \(D\) events. There are no tied slots, and the nonempty slots read \(U^rD^r\). This description also includes the path with no valleys.

## 2. An involution of the entire marked code

Let \(\mathcal D\) be [Deutsch's first-return involution](https://doi.org/10.1016/S0012-365X(98)00370-7). It fixes the empty word and sends the first-return decomposition \(UADB\), where \(A,B\) are Dyck words, to \(U\mathcal D(B)D\mathcal D(A)\). The recursive definition proves involutivity and preservation of word length. It exchanges \(U^rD^r\) with \((UD)^r\) by induction.

In a slotted event word, leave all empty slots and all tied \(DU\) slots fixed. Split the singleton-event slots into fragments by cutting on either side of each tied slot. Within one fragment ignore the empty slots temporarily and match its \(U,D\) letters using the ordinary stack rule confined to this fragment. A matched pair lies wholly between successive unmatched letters, or outside the first or last unmatched letter. In fact no unmatched \(D\) occurs between a matched pair, when the stack has a pending open letter, and no unmatched \(U\) can remain within it, as the closer would have popped that later \(U\) first. The gaps between unmatched letters are therefore balanced Dyck words. Apply \(\mathcal D\) to each of these gaps, retain all unmatched letters, and replace the singleton events in the same slots. Do this in every fragment.

This defines a legal involution \(\Psi\) on the code of **every** Dyck path. Replacing a Dyck gap by one of the same length preserves its minimum relative to its own start (zero), its net displacement (zero), and its two counts. Thus the full path still stays nonnegative, is balanced, and satisfies the same boundary constraints at all preserved tied slots. The fragment stack matching gives the same unmatched letters after replacement: each Dyck gap balances within itself, even in the presence of an initial stack, and none of its prefixes removes one of the preceding unmatched letters. The tied slots and gap lengths have been preserved, so applying the rule again reverses every replacement. This also preserves the number of openers and the locations of empty and tied slots.

On a word with no tied slot, the whole nonempty event word is one Dyck gap. In particular \(\Psi\) sends the code of \(\mathrm{CMP}(n)\) to the codes with all nonempty slots distinct singleton events and flattened word \((UD)^r\), and sends that latter set back. Their increasing lists satisfy
\[
 x_1<y_1<x_2<y_2<\cdots<x_r<y_r .
\]

## 3. Completion as a permutation and exact restriction

Apply the [Billey–Jockusch–Stanley completion](https://sites.math.washington.edu/~billey/papers/bjs.pdf) to the transformed code. Set the permutation value at each \(x_i\) to \(y_i\), and fill unused positions with the unused values in increasing order. For every cutoff \(t\), the number of \(x_i\le t\) is at least the number of \(y_i\le t\). Thus there are at least as many unused values at most \(t\) as unused positions at most \(t\). The filled values at unused positions are consequently at most their positions, so the literal excedances are exactly the specified ones. Both the excedance subsequence and its complementary subsequence are increasing, which excludes 321.

Conversely, in a 321-avoider both subsequences are increasing. A decreasing pair of excedance entries \(\pi_i>\pi_j>j\), \(i<j\), would have a later entry below \(\pi_j\), because there are \(\pi_j-1\ge j\) smaller values and at most \(j-1\) positions before \(j\). A decreasing pair of nonexcedance entries \(\pi_i>\pi_j,\ \pi_i\le i\), \(i<j\), would have an earlier entry above \(\pi_i\), because one of the at most \(i-1\) smaller values is already after \(i\). Each would give 321. Therefore the excedance positions and values invert the completion, and the input slotted code comes back by \(\Psi\) followed by the inverse valley encoding.

A permutation avoids both 231 and 321 exactly when every entry has at most one larger predecessor. This property characterizes direct sums of blocks \(s,1,2,\ldots,s-1\), including \(s=1\). Indeed if the first entry has value \(s\), every smaller entry has that one greater predecessor already. Hence all values \(1,\ldots,s-1\) must come in increasing order, and no value greater than \(s\) can precede any of them. This forces the initial block. Remove it and apply the same property to the rest; conversely such blocks have the required property. A nonsingleton block supported on \([x,y]\) gives exactly one excedance, at \(x\), with value \(y\). Thus the completion lies in \(\mathrm{Av}_n(321,231)\) precisely when its specified intervals \([x_i,y_i]\) are disjoint, which is the alternating code just obtained. The full forward and inverse algorithms prove the requested bijection, on both domains under the same formula.

For example, \(UUDUDUDD\) has slot events \(U,U,D,D\), becomes \(U,D,U,D\), and completes to \(2143\). As a refinement the map preserves the number of valleys as the number of excedances. With \(r\) valleys in \(\mathrm{CMP}(n)\), the output intervals are specified by their \(2r\) distinct endpoints in order, recovering \(\binom n{2r}\).

## Exact validation and prior scope

CORESEARCH_27118_VERIFY.py checks the event involution, both inverse steps, uniqueness, and the equivalence of the literal peak criterion with double avoidance on 23,713 Dyck paths through \(n=10\). It compares the entire images with independently enumerated classical pattern avoidance on all permutations through \(n=8\). It also exercises nontrivial transformations with tied events. The all-domain argument is independent of these finite checks.

The unmarked first-return involution and the excedance completion are prior work of Deutsch and Billey–Jockusch–Stanley. Elizalde [*Continued fractions for permutation statistics*, §4.2](https://arxiv.org/pdf/1703.08742v4#page=9) treats the related general Motzkin encoding of 321-avoiders. The proof uses the marked slot encoding and extends the first-return involution to walks with compulsory tied events by matching within each fragment. The new simultaneous property is transporting the original endpoint peak condition to disjoint excedance intervals by that rule. Exact-source, author, successors, Github/Lean and bilingual V4 searches did not supply a same-contract map. The original square boundary relation from #27113 is used here to fix exactly the subfamily for the restriction.
