# Exact arithmetic criterion for a minimal distance centre of a semi-fast series

[Research question card](../../../problems/open-systems/exact-arithmetic-criterion-for-a-minimal-distance-centre-of-a-semi-fast-series-fbc616db-685.md)

## Original problem

Characterize the semi-fast sequences (α_p,M_p) for which the achievement set E has minimal center of distances C(E)={0}∪{α_p:p≥1}.

α_p>0 strictly decreasing to 0 with integer multiplicities M_p≥1 and α_p>∑_{j>p}M_jα_j. C(E) consists of r≥0 realizable from each x∈E by a partner y∈E at distance r.

[Piotr Nowakowski and Franciszek Prus-Wiśniowski, Problem7, after Thm5; definitions pp.2–3](https://arxiv.org/abs/2608.14395v1)

## Result

It remains to decide which finite-support candidates survive, without quantifying over E. Every y in E has a prefix in F_n at distance at most T_n. By the semi-fast inequality at n+1, T_n<B_n, and B_n tends to zero by summability. If (1) holds, x=A_n(u) itself belongs to E. Neither x+r nor x-r can belong to E, because all its members are within B_n of F_n. Conversely suppose r is excluded. Choose x in E with neither x+r nor x-r in E. The set E is compact, by uniform convergence of the digit series on the compact product of finite digit sets. Hence delta := min{dist(x+r,E),dist(x-r,E)}>0. The prefix x_n of x satisfies |x-x_n|<=T_n, and F_n is contained in E. Thus both distances dist(x_n+r,F_n) and dist(x_n-r,F_n) are at least delta-T_n. Choose n>=k large enough that B_n+T_n<delta. Its prefix tuple satisfies (1). This proves the criterion and the certificate claim, including nonzero radii arbitrarily close to a forced one.

## Proof and verification

Source: Piotr Nowakowski and Franciszek Prus-Wiśniowski, *A characterization of uniqueness of purely atomic finite measures with central Cantor set range*, [arXiv:2608.14395v1, Problem 7](https://arxiv.org/html/2608.14395v1), immediately after the proof of Theorem 5.

The input consists of positive strictly decreasing alpha_i and positive integer M_i, with sum of M_i alpha_i finite and T_i := sum_{j>i} M_j alpha_j < alpha_i. Put

    D_n = product_{i=1}^n {0,...,M_i}
    A_n(u) = sum_{i=1}^n u_i alpha_i
    B_n = (M_{n+1}+1) alpha_{n+1}.

The centre means the distances r>=0 realized from every point of the achievement set E. The following characterization involves only finite tuples, arithmetic and ordered comparisons on the input data. In particular it does not require tail sums, membership tests in E, or a bound uniform in the tested tuple.

**Criterion.** For every k and every tuple a in D_k other than zero or a unit coordinate vector, there must exist n>=k and u in D_n such that **for every** v in D_n,

    min(
      |A_n(v) - A_n(u) - A_k(a)|,
      |A_n(v) - A_n(u) + A_k(a)|
    ) > B_n.                                           (1)

Then, and only then, the centre is {0} union {alpha_i}. For every particular non-unit tuple the resulting finite-prefix tests terminate exactly when its radius is excluded. The strict margin certifies exclusion under any allowed continuation of the inspected prefix through n+1. Equivalently the whole centre is {0} plus the values of the finite tuples for which the finite exclusion test never succeeds. The same arithmetic test on an arbitrary real r, replacing A_k(a) by r and taking n>=1, decides exclusion when the finite test terminates. A simultaneous finite interval version is given below.

## Proof

Let F_n = {A_n(u) : u in D_n}. The semi-fast inequality gives unique ordinary digit representations: the first differing digit contributes at least alpha_i and all discrepancies later total at most T_i. In particular the candidate tuples excluded from (1) have exactly the forced radii. Each alpha_i is forced by increasing the i-th digit when it is below M_i and decreasing it otherwise.

Banakiewicz–Bartoszewicz–Filipczak–Prus-Wiśniowski, *Center of Distances and Central Cantor Sets*, [Results Math. 77 (2022), Lemma 3.1](https://doi.org/10.1007/s00025-022-01725-1), prove that every centre radius of a semi-fast series has finite support. The following is a short version of the argument. Since 0 belongs to E, a positive candidate r belongs to E, with digits a_i. Assume it has infinitely many nonzero digits and let k be its first nonzero digit. If a_k=M_k and k=1, then r>M_1 alpha_1. The point x=alpha_1 belongs to E and lies below r, while x+r>(M_1+1)alpha_1>M_1 alpha_1+T_1=max E. This excludes r. In the other cases set x to have all zero digits up to and including k, and tail digits M_i-a_i except at a late p>k with a_p>0, where the tail digit is increased by one. Then x<=T_k<r, and x+r=a_k alpha_k+T_k+alpha_p. If a_k<M_k, choose p late enough that it lies in the gap (a_k alpha_k+T_k,(a_k+1)alpha_k). If a_k=M_k and k>1, choose p late enough that it lies in the gap (M_k alpha_k+T_k,alpha_{k-1}); its length is positive by the inequality at k-1. In both cases any sum with an earlier nonzero digit lies at or above the relevant upper endpoint, and sums with the indicated prefix lie at or below the lower one. Thus x has no partner at distance r.

It remains to decide which finite-support candidates survive, without quantifying over E. Every y in E has a prefix in F_n at distance at most T_n. By the semi-fast inequality at n+1, T_n<B_n, and B_n tends to zero by summability. If (1) holds, x=A_n(u) itself belongs to E. Neither x+r nor x-r can belong to E, because all its members are within B_n of F_n. Conversely suppose r is excluded. Choose x in E with neither x+r nor x-r in E. The set E is compact, by uniform convergence of the digit series on the compact product of finite digit sets. Hence delta := min{dist(x+r,E),dist(x-r,E)}>0. The prefix x_n of x satisfies |x-x_n|<=T_n, and F_n is contained in E. Thus both distances dist(x_n+r,F_n) and dist(x_n-r,F_n) are at least delta-T_n. Choose n>=k large enough that B_n+T_n<delta. Its prefix tuple satisfies (1). This proves the criterion and the certificate claim, including nonzero radii arbitrarily close to a forced one.

For an interval implementation, for each u at depth n form the union of intervals [d-B_n,d+B_n] and [-d-B_n,-d+B_n] over d=A_n(v)-A_n(u) and v in D_n, intersected with the nonnegative half-line. Intersect these unions over u and then over depths 1,...,n. These are finite unions of closed bounded intervals (sort the explicit endpoints and test at endpoints and between consecutive ones). They decrease with n to exactly the centre by the same strict-margin argument. In particular any compact interval disjoint from the centre is discarded at a finite stage, by compactness of the nested closed sets. This also handles simultaneous rejection without enumerating candidates in that interval.

## A sharp simplification on a checkable subclass

If alpha_i>2T_i for every i, the signed digit representation with integers in [-M_i,M_i] is unique wherever it exists, by first discrepancy and the bound 2T_i. Every centre radius lies in E, so its ordinary nonnegative digits are its signed digits as well. A radius with two or more nonzero digits cannot occur from every point. Take the test point x with its digit equal to M_i at one such position and to zero at another. Uniqueness of signed differences prevents x+r by the first position and x-r by the second. For a single positive digit a at i, for each digit j in [0,M_i] the partner exists precisely when j<=M_i-a or j>=a. These cover all integer digits exactly if 2a<=M_i+1. Consequently on this subclass the centre is exactly

    {0} union union_i {a alpha_i : 1 <= a <= floor((M_i+1)/2)}.

In particular it is minimal here exactly if every M_i<=2. The stronger separation is needed for this simplified formula, not for (1).

## Prior results and scope

The 2022 Lemma 3.1 supplies the finite candidate list, but it does not decide membership for candidates of finite support. Banakiewicz, [Results Math. 78 (2023), Theorem 2](https://doi.org/10.1007/s00025-023-02012-3), specifies three exact forbidden patterns for fast series (M_i=1). The present criterion covers arbitrary positive multiplicities and exact exclusion by a strictly positive finite certificate; it is countable and need not be a bounded list of local forbidden ratios. Bartoszewicz et al., [Topol. Methods Nonlinear Anal. 63 (2024), 413–427](https://doi.org/10.12775/TMNA.2023.023), study semicontinuity of the centre operator on compact sets, which is a separate statement from the stated finite arithmetic test with a computable tolerance from the generating input. Source, title and same-scope search did not locate this criterion in a later public proof. No claim of a finite-time decision for an arbitrary sequence supplied by an oracle is made.
