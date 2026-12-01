# Product-preserving exchange of exact left-peak layers: Siegl Problem 6.13

**Independently checked answer**

## Original problem

For every n>=1 and 0<=i,j<=floor(n/2), find a bijection from pairs of permutations with left-peak counts i,j to pairs with counts j,i that preserves their product in S_n pointwise.

A left peak is 1<=p<n with pi(p-1)<pi(p)>pi(p+1), pi(0)=0. Use exact counts of both factors and the same individual product. The source looks for a bijective proof of the known algebraic commutativity.

[Section 6.4 Problem 6.13, following Theorem 6.10 and Conjecture 6.11](https://arxiv.org/html/2610.25036v1#S6.SS4)

## Result

Apply this operation $2(i+j)$ times, moving one last bit from the retained word into the two-element factor each time. The word of bits is initially ordered by first/second factors and by increasing peaks, taking the designated-cut bit and the auxiliary sign bit at each peak. At each stage it is enough that the remaining total bit length is fixed on both sides; the split into the factor colours is only used by the initial map. Hence the graph operation reaches the *uncoloured* original pairs, with an inverse at every stage. All cycle edges live inside the fixed product fibre by construction. This proves Problem 6.13 for the original exact uncoloured layers without presupposing equal fibre sizes. The construction is finite; there is no claim of a polynomial runtime. The use of lexicographic order is local to choosing an alternating matching in a specified degree-two component, not rank-comparison between the original two fibres.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
