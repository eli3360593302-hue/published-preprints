# Hom-count matrix determinant detects isomorphism of finite groups

**Independently checked answer**

## Original problem 1

Work in the category of finite groups and group homomorphisms, and for finite groups A and B write h_A(B) for the cardinality of the set of all group homomorphisms from A to B (every homomorphism is counted, including the trivial one and non-injective and non-surjective ones, so h_A(B) is a positive integer). Given any two finite groups G1 and G2, set a_{i,j} = h_{G_i}(G_j) for i, j in {1, 2} and form the 2-by-2 integer matrix M = (a_{i,j}), whose rows are indexed by the source group and whose columns are indexed by the target group, so that det M = h_{G_1}(G_1) h_{G_2}(G_2) - h_{G_1}(G_2) h_{G_2}(G_1). If G1 and G2 are isomorphic then the two columns of M coincide and det M = 0, so one implication is immediate. Prove or disprove the converse, in full generality and with no additional hypotheses on G1 and G2 (no assumption of simplicity, solvability, nilpotency, commutativity, equal order, or the existence of any homomorphism between them beyond the trivial one): does det M = 0, that is h_{G_1}(G_1) h_{G_2}(G_2) = h_{G_1}(G_2) h_{G_2}(G_1), imply that G1 and G2 are isomorphic? Equivalently, decide whether for all finite groups G1 and G2 the two conditions 'G1 is isomorphic to G2' and 'det M = 0' are equivalent.

[Section 5](https://arxiv.org/abs/2506.01501)

## Original problem 2

For arbitrary finite groups G and H let h(X,Y)=|Hom(X,Y)|, counting every group homomorphism. Conjecture 5.3 asks whether the following are equivalent: (i) G is isomorphic to H; (ii) the two rows of [h(G,G),h(G,H);h(H,G),h(H,H)] are equal entrywise; (iii) the two columns of the same matrix are equal entrywise.

Arbitrary finite groups, every group homomorphism and exactly the two tests using the two input groups. Each row or column equality alone is posited to imply isomorphism.

[§5 Conjecture 5.3 (i)–(iii), contrasted with separately numbered 5.9.](https://arxiv.org/html/2506.01501v2)

## Result

### Counterexample to the finite-group hom-count determinant conjecture

strict counterexample to Ceres–Costoya–Viruel, [arXiv:2506.01501v2](https://arxiv.org/html/2506.01501v2), §5, Conjecture 5.9. All homomorphisms are counted, including trivial maps. The result addresses the determinant conjecture. Conjecture 5.3 asks for a different equality and is not claimed here.

Evidence · Counterexample checked independently within the stated scope.

### Two nonisomorphic groups with equal self-test homomorphism counts

strict counterexample to Ceres–Costoya–Viruel, [arXiv:2506.01501v2](https://arxiv.org/html/2506.01501v2), §5, Conjecture 5.3, answering the stated three-way equivalence in the negative by disproving (ii) ⇒ (i). All homomorphisms are counted. The dual implication (iii) ⇒ (i) is a different assertion and this witness does not decide it.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
