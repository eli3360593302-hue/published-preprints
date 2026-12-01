# When the weighted Hoffman bound excludes a transposition tile

**Independently checked answer**

## Original problem

Fix n >= 5 and work in the symmetric group S_n. For nonempty subsets X, Y of a group G, call (X,Y) a tiling of G if every element of G can be written uniquely as xy with x in X, y in Y. Let T_n be the identity together with all transpositions of S_n, and let T_n* be the set of all transpositions. It is conjectured (Conjecture 4.1) that for n >= 4 neither T_n nor T_n* tiles S_n. Reformulated via Cayley graphs: a tiling (T_n,Y) exists iff S_n contains an independent set of size n!/(1+n(n-1)/2) in Sigma_n = Cay(S_n, C1 union C2 union C3), and a tiling (T_n*,Y) exists iff S_n contains an independent set of size 2(n-2)! in Sigma_n* = Cay(S_n, C2 union C3), where C1, C2, C3 are the conjugacy classes of transpositions, 3-cycles, and double transpositions, respectively. The weighted (ratio) Hoffman bound assigns real weights beta_1, beta_2, beta_3 to these three classes, forming a weighted adjacency operator whose eigenvalues, indexed by partitions lambda of n, are ell_lambda = beta_1*w1(lambda) + beta_2*w2(lambda) + beta_3*w3(lambda), where w1, w2, w3 are the normalized characters of S_n on the three classes (explicit polynomials in the content sums of lambda); with d = beta_1*d1 + beta_2*d2 + beta_3*d3 the weighted degree and ell_min the minimum eigenvalue, any independent set Y satisfies |Y|/n! <= -ell_min/(d - ell_min). The open problem is: does there exist a choice of real weights beta_1, beta_2, beta_3 (allowed to depend on n) for which this weighted Hoffman bound is STRICTLY smaller than the tiling density 1/|T_n| = 2/(n^2-n+2) (respectively 2/(n^2-n) for T_n*), thereby yielding a contradiction that proves no tiling exists and hence establishes Conjecture 4.1 -- or, alternatively, prove that no choice of real beta_1, beta_2, beta_3, however chosen and however n-dependent, can ever make this weighted Hoffman bound drop below the tiling density (the known choices (2,3,2) and (0,3,2) only achieve equality), so that the weighted-Hoffman-bound method is inherently insufficient to prove Conjecture 4.1?

[Section 4.2, Eigenvalues of Cayley graphs](https://arxiv.org/abs/2506.00360)

## Result

Let $T_n$ consist of the identity and all transpositions of $S_n$, and let $T_n^*$ consist of the transpositions alone. Among $n\ge4$, real weights on the permitted conjugacy classes give a strict improvement below the tiling density exactly for $n\in\{4,5,6,7,8,9,10,12,13,15,16,21,28\}$ for $T_n$ and $n\in\{4,5,6,7\}$ for $T_n^*$. In the other ranks the best weighted bound equals the tiling density. The result classifies the power of the weighted Hoffman method in this setup. The tiling question in those remaining ranks stays open here.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
