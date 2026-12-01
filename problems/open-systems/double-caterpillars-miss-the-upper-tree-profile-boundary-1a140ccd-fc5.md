# Double caterpillars miss the upper tree-profile boundary

**Independently checked answer**

## Original problem

For every integer k >= 4 and every p in [0,1], is the point (p^k+(1-p)^k+k[p(1-p)^{k-1}+p^{k-1}(1-p)], 20p^3(1-p)^3) on the upper boundary of Profile(Cat_k,E_6), where all trees are leaf-labeled rooted binary trees; Cat_k is the k-leaf caterpillar whose inner vertices form a path; E_6 is the 6-leaf even tree, meaning that at every inner vertex its two descendant subtrees differ in number of leaves by at most 1; and Profile(Cat_k,E_6) is the set of pairs (lim_{n->infinity} p(Cat_k;T_n),lim_{n->infinity} p(E_6;T_n)) over increasing sequences (T_n) of rooted binary trees, with p(S;T) the probability that a uniformly chosen |S|-subset of leaves of T induces a tree isomorphic to S? Equivalently, prove that the sequence DCat^{p,1-p}_infinity=(DCat^{p,1-p}_n)_{n>=2}, in which DCat^{p,1-p}_n is obtained by joining at the root caterpillars with floor(pn) and ceil((1-p)n) leaves, realizes a point on that upper boundary for every such k and p.

[Section 5.2](https://arxiv.org/abs/2404.12838)

## Result

The version of record still states the quantifier $k\ge4$, supplies both original density formulas, and rigorously verifies the middle point for $k=4,5,6$; the construction above leaves those verified points intact. The paper's numerical SOS assertion does not give a theorem excluding this three-branch perturbation. Adjacent citing records arXiv:2606.00290 (six-vertex graph inducibility), arXiv:2511.04364 (ordered and canonical Ramsey numbers), and DOI 10.1007/s10107-026-02384-8 (issue preface) give no overlapping result located in this check. The author's available TreesAussois slides and FlagSOS.jl issue/PR index were checked alongside focused phrases for the conjecture and a counterexample; no exact prior three-branch counterexample was found in those checks.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
