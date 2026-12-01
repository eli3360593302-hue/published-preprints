# Deleting the minimum in the marked record-biased permutation

[Research question card](../../../problems/enumeration/deleting-the-minimum-in-the-marked-record-biased-permutation-5df8636b-dbd.md)

## Original problem

Provide a more combinatorial proof that the expectation of the first entry under the θ^rec law is (θ+N)/(θ+1).

Ordinary permutations of each size N≥1, record=left-to-right maximum, θ>0. Source already knows the numerical identity, so obligation is proof method.

[Bouvel–Nicaud–Pivoteau, Record-biased permutations and their permuton limit, CPC 35(3), 375–413, arXiv:2409.01692v1 §4.1 First value, Corollary12 and Remark13, physical p.13. DOI 10.1017/S0963548326100376.](https://arxiv.org/pdf/2409.01692v1#page=13)

## Result

All $N\ge1,\theta>0$, with the weight $\theta^{\operatorname{rec}(\pi)}$ on ordinary permutations, where records are left-to-right maxima. The proof gives the requested finite combinatorial expectation and a marked product bijection for all factorial moments.

## Proof and verification

**Scope.** All \(N\ge1,\theta>0\), with the weight \(\theta^{\operatorname{rec}(\pi)}\) on ordinary permutations, where records are left-to-right maxima. The proof gives the requested finite combinatorial expectation and a marked product bijection for all factorial moments.

**Original question.** [Bouvel–Nicaud–Pivoteau, *Record-biased permutations and their permuton limit*, arXiv:2409.01692v1, §4.1, physical p. 13, Remark 13 after Corollary 12](https://arxiv.org/pdf/2409.01692v1#page=13), [CPC 35(3) 375–413](https://doi.org/10.1017/S0963548326100376), asks for a combinatorial proof of the known expectation \(\mathbb E_\theta[\pi_1]=(\theta+N)/(\theta+1)\). Their derivation is a generalized-binomial convolution. The distribution of \(\pi_1\) is already known from their Theorem 10 and [Corsini, *The height of record-biased trees*, Corollary 2.3](https://arxiv.org/pdf/2112.05732v1#page=7). [Pivoteau's later HDR, Corollary 9](https://ligm.univ-eiffel.fr/~pivoteau/PIVOTEAU-Manuscrit.pdf#page=23) uses the same convolution. Here the identity has a direct marked deletion proof; even the whole polynomial enumerator admits the product code below.

## 1. A finite weighted count

Let \(Z_N=\sum_\pi\theta^{\operatorname{rec}(\pi)}\), and let \(L_N\) be the weight of pairs \((\pi,m)\) with \(1\le m<\pi_1\), using the same permutation weight for each mark. Deleting the value \(1\) and subtracting \(1\) from all other values preserves the record status of all surviving entries. When \(1\) was first it contributed one extra record, and otherwise it was a nonrecord and could have occupied \(N-1\) different positions. Hence
\[
 Z_N=(\theta+N-1)Z_{N-1},\qquad Z_1=\theta .
\]
For a marked pair the minimum \(1\) cannot be first. If the mark was \(1\), deletion returns an arbitrary unmarked permutation of size \(N-1\). If the mark was larger, decreasing it by \(1\) returns a marked pair of size \(N-1\). Either case records one of the same \(N-1\) possible positions. Thus
\[
 L_N=(N-1)(Z_{N-1}+L_{N-1}),\qquad L_1=0 .
\]
Induction gives \(L_N/Z_N=(N-1)/(\theta+1)\). Since every permutation contributes \(\pi_1-1\) possible marks, this proves the requested expectation. The argument is a weighted bijection for all real positive parameters.

The same counting applies to a subset of \(r\) distinct marks chosen among the entries smaller than \(\pi_1\). Below we give a direct code whose cardinality yields all the corresponding moments:
\[
 \mathbb E_\theta\binom{\pi_1-1}{r}
   =\frac{(N-1)(N-2)\cdots(N-r)}
          {(\theta+1)(\theta+2)\cdots(\theta+r)},\qquad 0\le r\le N-1 .
\tag{1}
\]

## 2. Product code for any number of marks

For a positive integer \(q\), give each record independently a color in \([q]\). The following bijection between colored permutations with \(r\) marked values smaller than the first entry and product data proves their number as a polynomial in \(q\). A product datum consists of

- an ordered list of \(r\) distinct indices in \(\{2,\ldots,N\}\),
- one color in \([q]\),
- one symbol \(d_j\in[q+j]\) for every \(j=r+1,\ldots,N-1\).

The one-element case has only its color. For \(r=0\), delete the minimum and recursively encode the remaining word. Append \(d_{N-1}\) equal to the color of the minimum if the minimum was first, or equal to \(q+p-1\) if its position was \(p>1\). These choices are disjoint and cover \([q+N-1]\). They have the inverse that inserts \(1\) in the prescribed position, with the specified color only if first.

For \(r\ge1\) the minimum is at position \(p>1\). Delete it, standardizing the remaining values and retaining all original marks and colors that survive. Encode the resulting size-\(N-1\) object recursively. In the product datum for size \(N\) put \(p\) first in the ordered index list and transfer the remaining selected indices via the increasing identification \(\{2,\ldots,N-1\}\to\{2,\ldots,N\}\setminus\{p\}\).

- If \(r=N-1\), the deleted minimum had a mark. The shorter datum has \(r-1\) selected indices and no \(d_j\). Prepending \(p\) completes the datum, and inversion inserts the marked minimum at \(p\).
- If \(1\le r\le N-2\) and \(1\) was marked, the shorter datum has \(r-1\) selected indices and symbols \(d_r,\ldots,d_{N-2}\). Store its \(d_r\) as the new \(d_{N-1}\), retaining \(d_{r+1},\ldots,d_{N-2}\). These are the first \(q+r\) possibilities for the new final symbol.
- If \(1\) was unmarked, the shorter datum has \(r\) selected indices and symbols \(d_{r+1},\ldots,d_{N-2}\). Remove the last selected index and store its rank among the unused positions relative to the preceding \(r-1\) indices. There are \(N-r-1\) choices. Add \(q+r\) to this rank to obtain \(d_{N-1}\). These are the remaining possibilities up to \(q+N-1\).

The single color from the shortest word remains untouched in all three cases. Inverting at \(1\le r\le N-2\), first read \(p\), reduce the remaining index coordinates by the inverse increasing identification, and split the final symbol at \(q+r\). In the first part, restore the former \(d_r\), decrease the shorter mark count by one and subsequently reinsert \(1\) with a mark. In the second part, restore the last selected index at its recorded rank, keep the shorter mark count and reinsert \(1\) unmarked. The recursive word recovers all positions, mark values and colors.

The product datum has size \((N-1)_{\underline r}\,q\prod_{j=r+1}^{N-1}(q+j)\). The left side is \(\sum_\pi\binom{\pi_1-1}{r}q^{\operatorname{rec}(\pi)}\). These are polynomials agreeing for every positive \(q\), so the weighted identity holds for all real \(\theta>0\). Divide it by the unmarked case to get (1). The case \(r=1\) gives the expectation again.

The companion `bouvel_nicaud_pivoteau_first_value_marked_code_check.py` enumerates every marked colored object through \(N=6\) with \(q=1,2,3\), checks both directions of the deletion code, and verifies that the distinct images fill every product block. The all-size proof is the recursive bijection above.
