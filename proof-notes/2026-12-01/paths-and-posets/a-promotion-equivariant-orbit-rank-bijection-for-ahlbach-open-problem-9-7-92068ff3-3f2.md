# A promotion-equivariant orbit-rank bijection for Ahlbach Open Problem 9.7

[Research question card](../../../problems/paths-and-posets/a-promotion-equivariant-orbit-rank-bijection-for-ahlbach-open-problem-9-7-92068ff3-3f2.md)

## Original problem

For every b,r positive and 3≤a≤2b−2 give a bijection intertwining ordinary promotion between standard tableaux of the anti-diagonally placed a-quotient of the rectangle (ar)^b and the standard tableaux of (ar)^b fixed by p^(br), or show it cannot exist.

Use the specified original promotion on both sets. The source arrow and subsequent argument reverse each other, which is immaterial since an intertwining bijection has an intertwining inverse. The preceding paragraph seeks a natural construction, distinguished from the literal requirement of a bijection.

[Ahlbach arXiv:1907.00105v2 p.57, Open Problem 9.7; thesis counterpart 5.9.7; Lemma 2.22 and Theorem 7.7 describe the quotient and its fixed points.](https://arxiv.org/pdf/1907.00105v2#page=57)

## Result

[Ahlbach arXiv:1907.00105v2, p.57, Open Problem 9.7](https://arxiv.org/pdf/1907.00105v2#page=57) (also thesis Open Problem 5.9.7). For every $a,b,r\ge1$, this gives an explicit bijection for the two indicated promotion actions, including the requested $3\le a\le2b-2$. The map ranks promotion orbits and may require enumerating standard tableaux. The question's surrounding discussion asks for an extension of the local natural maps for small or large width. This construction establishes the literal equivariance and existence requirement.

## Proof and verification

Scope: [Ahlbach arXiv:1907.00105v2, p.57, Open Problem 9.7](https://arxiv.org/pdf/1907.00105v2#page=57) (also thesis Open Problem 5.9.7). For every \(a,b,r\ge1\), this gives an explicit bijection for the two indicated promotion actions, including the requested \(3\le a\le2b-2\). The map ranks promotion orbits and may require enumerating standard tableaux. The question's surrounding discussion asks for an extension of the local natural maps for small or large width. This construction establishes the literal equivariance and existence requirement.

## 1. Set-up and fixed-point comparison

Put \(d=br\), \(\lambda=(ar)^b\), \(X=\operatorname{Fix}_{\operatorname{SYT}(\lambda)}(p^d)\) and \(Y=\operatorname{SYT}(Q_a(\lambda))\). In \(Y\) the quotient components are put anti-diagonally, as in Ahlbach Definitions 2.12 and 2.17 and Lemma 2.22. Write these component rectangles as \(\rho_i=(r)^{b_i}\), with \(i=1,\ldots,a\). Here \(b_i\) are \(\lfloor b/a\rfloor\) and \(\lceil b/a\rceil\) with total \(b\); allow empty components. Put \(m_i=rb_i\). In the clockwise versus anticlockwise sense used to order the cycle, use the original promotion \(p\) on both sets. The source displays the map \(X\to Y\) but writes its identity on \(Y\). The construction below gives both directions.

For every divisor \(k\mid d\) put \(e=d/k\). We prove
\[
   \big|\operatorname{Fix}_X(p^e)\big|
   =\big|\operatorname{Fix}_Y(p^e)\big|
   =
   \begin{cases}
      \#\operatorname{SYT}(Q_{ak}(\lambda)) & \text{if }k\mid r\text{ or }ak\mid b,\\
      0 & \text{otherwise}.
   \end{cases} \tag{1}
\]
The equation on \(X\) is the rectangular root-of-unity count in [Rhoades, Corollary 9.1](https://arxiv.org/abs/1005.2568), as given in Ahlbach Corollary 1.12. Since \(e\mid d\), imposing \(p^e=1\) on the rectangle already forces membership in \(X\); the ribbon size is \(|\lambda|/e=ak\). By Ahlbach Lemma 2.19 the \(ak\)-core of the rectangle is empty exactly when \(ak\) divides \(ar\) or \(b\). This is the condition in (1).

On \(Y\) use Ahlbach Theorem 7.7, which treats promotion on disconnected standard tableau shapes. If \(k\) fails to divide some \(m_i\), the fixed set is empty. Otherwise a fixed filling has a component-membership word of length \(d\) which consists of \(k\) repetitions of an interleaving of length \(e\), with \(m_i/k\) positions of type \(i\) in the interleaving. Each component tableau is fixed by \(p^{m_i/k}\) after standardizing its own labels. As a consequence,
\[
  \big|\operatorname{Fix}_Y(p^e)\big|
    =\binom{e}{m_1/k,\ldots,m_a/k}
       \prod_{i:\,m_i>0}
          \big|\operatorname{Fix}_{\operatorname{SYT}(\rho_i)}(p^{m_i/k})\big|
  \qquad (k\mid m_i\text{ for every }i). \tag{2}
\]
An empty component contributes 1. For each nonempty rectangle on the right, Corollary 1.12 and Lemma 2.19 apply again. This local fixed factor is nonzero exactly when \(k\mid r\) or \(k\mid b_i\), in which case the factor is \(\#\operatorname{SYT}(Q_k(\rho_i))\). If \(k\mid r\), every local factor and the component divisibility condition succeed. If \(k\nmid r\), success for every \(i\) requires \(k\mid b_i\) for all \(i\), with \(k\mid0\) automatic. Here \(k>1\). If both neighboring heights occur, they cannot both be divisible by \(k\), including heights 0 and 1. If all heights equal, they equal \(b/a\), so success is precisely \(ak\mid b\). This proves simultaneous vanishing and its converse. The successful condition also supplies the component-size divisibility needed for (2).

## 2. The nested quotient returns the same ordinary shapes

The finite boundary word of the rectangle of width \(ar\) and height \(b\) is \(1^{ar}0^b\), with leading zeros and trailing ones understood. The \(a\)-quotient retains the subsequences at each residue modulo \(a\). These have finite words \(1^r0^{b_i}\) in the source order, up to the harmless runner-order convention. Taking the \(k\)-quotient of a component keeps the subsequences at every residue modulo \(k\) **within that first subsequence**. Thus the two levels take exactly one subsequence at each residue modulo \(ak\) of the original word, since \((i,j)\mapsto i+aj\) is a bijection of the runners in zero-based residues. Quotient boundary words are read with arbitrary padding of initial zeros and terminal ones. Retaining the inherited indexing does not change the shapes. If a different initial origin is used in one subsequence it only permutes its \(k\) residues; for an empty component all subcomponents are empty. Therefore the successive and one-step quotient component multisets coincide.

In the positive case each standard filling counted by the product in (2) fills the nested shapes using that chosen pool of \(m_i/k\) labels. Interleaving the pools allows all standard fillings on the disjoint anti-diagonally placed nested shapes. The preceding paragraph identifies their count as \(\#\operatorname{SYT}(Q_{ak}(\lambda))\), since ordering disjoint components does not change that count. This proves (1) for every divisor.

For a closed form, if \(\mathcal R_k\) is the multiset of partitions from the \(ak\) runners, the positive value in (1) is \(e!/\prod_{\nu\in\mathcal R_k}\prod_{u\in\nu}h_\nu(u)\), where \(h_\nu(u)\) is the ordinary hook length. In particular the formula resolves all subordinate fixed-point layers, including cases where both the source and the target are nonempty but only some powers have fixed points.

## 3. The actual bijection at the stated promotion, with inverse

Every orbit of \(X\) has length dividing \(d\) by definition, and every orbit of \(Y\) has length dividing \(d\) by Theorem 7.7 for \(k=1\) and the rectangular order on each component. For a finite set \(Z\) of this kind, write \(o_Z(\ell)\) for its number of length-\(\ell\) orbits. The fixed count at \(p^e\) is \(\sum_{\ell\mid e}\ell o_Z(\ell)\). Hence (1) implies \(o_X(\ell)=o_Y(\ell)\) for every divisor \(\ell\) of \(d\), either by induction over the divisors or by Möbius inversion.

Use lexicographic order on the labels read row-major on the rectangle. In the quotient concatenate row-major lists in the fixed runner order of Lemma 2.22. In each orbit choose its least tableau in the given order, and within each length \(\ell\) sort orbits by those distinct representatives. For \(S\in Y\), let \(j\in\{0,\ldots,\ell-1\}\) be its forward promotion distance from its orbit representative, and \(t\) the rank of that orbit among the length-\(\ell\) orbits of \(Y\). Let \(T_0\) be the representative of the length-\(\ell\) orbit of rank \(t\) in \(X\). Set \(R_a(S)=p^j(T_0)\).

Every input has well-defined \(\ell,j,t\); equality of orbit counts supplies exactly one target representative. This map is invertible by exchanging the roles of \(X,Y\) with the same rules. Promotion advances \(j\) modulo \(\ell\) without changing the rank or length, so \(R_a(p(S))=p(R_a(S))\) for the actual operators. The inverse fulfills the direction in the displayed question. The rank lists can be computed from linear extensions of the two fixed shapes and literal promotion, recording one minimum per orbit and keeping rectangle orbits with length dividing \(d\). No bound on map computation was assumed in the result.

## 4. Reproduction and scope of the prior results

CORESEARCH_27284_ORBITS.py uses a separate beta-set implementation to check the runner nesting and the core agreement for 23,508 tuples \((a,b,r,k)\). It replays literal promotion of the standard tableaux on both original objects at seven legal parameter choices with total rectangle size at most 18, including \(r>1\) and \(k\nmid r\) with \(ak\mid b\). It visits 206,028 rectangle states and checks both return and shifted matching for all 258 elements in the seven quotient sets.

This proof uses the old rectangular cyclic sieving count and the original theorem on disjoint-shape promotion. Ahlbach's Corollary 1.15 and Corollary 1.17 already give natural constructions for \(a\ge2b-1\) and \(a=2\). The binding step in (1) is comparison of those two old fixed counts on every divisor using the core agreement and nested quotient; the rank definition then gives a specified commuting bijection across the missing range. Ahlbach's paper, thesis, current author bibliography, the related literature on promotion-fixed sets and ribbon quotients, and public GitHub/Lean exact-statement searches were checked. An earlier explicit all-window promotion-equivariant map was not located.
