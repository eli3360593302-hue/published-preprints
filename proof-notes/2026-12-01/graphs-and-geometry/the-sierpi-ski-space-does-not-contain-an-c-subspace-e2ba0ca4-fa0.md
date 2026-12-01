# The Sierpiński space does not contain an ℓ₁(c₀) subspace

[Research question card](../../../problems/graphs-and-geometry/the-sierpi-ski-space-does-not-contain-an-c-subspace-e2ba0ca4-fa0.md)

## Original problem

Does the Sierpiński Banach space X_f contain a closed subspace isomorphic to ℓ₁(c₀)?

f:N→Q bijective, X_f is the combinatorial clique-family space of the Sierpiński graph as defined in §5. A closed linear isomorphic copy is required. Thm5.3 makes the class independent of f.

[Borodulin-Nadzieja–Farkas–Pelczar-Barwacz, §5 Question 5.9 first sentence, Theorem5.3](https://arxiv.org/pdf/2605.14072v1)

## Result

Let C be any chain in the sum of the m selected blocks. Any row in which its contribution exceeds 3ε has a mark a by §2 with either a in the convex hull of its chain coordinates or a chain coordinate in (a,a+δ). Associate to that row the representative a in the first case or the latter coordinate in the second. The hulls of C's coordinates in consecutive contributing rows are strictly ordered, so their representatives strictly increase. The representative for a given mark lies in [a,a+δ), and these intervals for distinct marks belong to disjoint, correctly ordered neighborhoods of the common mark set A_*. Consequently the assigned marks are nondecreasing. They cannot repeat: in the earlier hull of any two rows assigned a mark a there is a support coordinate strictly greater than a, since if the hull contains a its endpoints are not marks, and otherwise a coordinate in (a,a+δ) is supplied. Any representative in a later row assigned the same a is strictly below that earlier support coordinate, by the choice of the later δ. That contradicts the ordering of the hulls. Thus each row contributing >3ε yields a strictly increasing mark, and there are fewer than k such rows in any chain.

## Proof and verification

Original contract: Piotr Borodulin-Nadzieja, Barnabás Farkas and Anna Pelczar-Barwacz, Geometric duality, perfect graphs, and the Sierpiński space, arXiv:2605.14072v1, §5, Question 5.9, first sentence, https://arxiv.org/html/2605.14072v1#S5. The question is isomorphic containment, with no requirement that the copy be a coordinate subspace or complemented. The next interrogative sentence, about a general description of all subspaces with unconditional bases, is a separate original target. Here the binary containment question is answered negatively for every source bijection.

**Scope.** 对每个双射 f:N→Q，无论实或复标量，其 Sierpiński 空间都不含 ℓ₁(c₀) 的闭线性同构副本。只回答 Q5.9 第一问的精确存在合同。

## 1. Two orders and the hypothetical block family

Let q_k be the image of f(k) under any strictly increasing map R→(0,1). The norm, for finitely supported x, is the maximum of ∑_{k∈C}|x(k)| over C increasing in both the natural index k and the coordinate q_k. Only the relative q order matters. Assume a copy of ℓ₁(c₀) embeds, with canonical images y_{n,k} for row n and column k. For each fixed n the column sequence is weakly null, because the unit vector sequence of c₀ is weakly null.

Choose an infinite schedule visiting every row infinitely often. At each step take a sufficiently far unused column in that row, with norm of its initial ambient coordinates below the chosen tolerance, and then truncate its tail. Weak nullity provides the first bound on each finite-dimensional coordinate projection, and the Schauder basis convergence provides the second. The surviving block vectors x_{n,k} after relabeling have pairwise disjoint, successive finite supports in schedule order and successive support in k in each fixed row. If the sum of the errors is less than half the original lower isomorphism constant, then there are constants 0<λ≤Λ<∞ such that for every finitely supported scalar array,

    λ∑_n max_k |c_{n,k}| ≤ ||∑_{n,k} c_{n,k}x_{n,k}|| ≤ Λ∑_n max_k |c_{n,k}|.             (1)

Indeed the error is bounded by the total tolerance times the largest absolute coefficient, which is at most the displayed sum of row maxima. In particular an arbitrary finite sum in one row has norm ≤Λ, and each individual block has norm ≤Λ. From any prescribed finite ordering of distinct rows, one can choose a sufficiently late block in each row so that their ambient supports occur in that ordering, subject to any finite set of lower cutoffs chosen at that step.

## 2. Finite threshold points for a single row

Fix one row and suppress n. For an open real interval I⊂(0,1), let P_I restrict to q_k∈I and set b(I)=limsup_j ||P_I x_j||. If I₁,…,I_l are successive disjoint open intervals ordered left to right, then

    ∑_{i=1}^l b(I_i) ≤ Λ.                                                           (2)

In fact pick a block index for each I_i successively, arbitrarily far down the row, whose projection norm approaches b(I_i). The natural index order is then the same as the interval order. Concatenate the maximizing increasing subchains from the projections. The result is a single legal increasing chain in the sum of the chosen row vectors, bounded by Λ in (1). This proves (2) by arbitrarily close choices.

Define the nondecreasing function F(t), 0≤t≤1, as the supremum of the sums in (2) over finite successive families of open intervals contained in (0,t), including the empty family. Thus F(0)=0 and F≤Λ. Appending the open interval (s,t) to a family in (0,s) gives

    b((s,t)) ≤ F(t)−F(s) ≤ μ([s,t]),                                                (3)

where μ is the Stieltjes measure of the right-continuous version F(t+) (at t=1 take F(1), extend by zero below 0 and by F(1) above 1). The last inequality follows from μ([s,t])=F(t+)−F(s−) with those endpoint conventions.

A separate one-sided bound is essential. For every t∈(0,1],

    lim_{s ↑ t} b((s,t))=0.                                                         (4)

Otherwise choose positive ε₀ strictly below this limit. Inductively choose a block arbitrarily far after all previously used blocks and an increasing subchain within (s,t) of mass >ε₀. Then reset s to exceed the greatest q coordinate in that subchain while staying below t. The next choice is possible because b((s,t))>ε₀ for every s<t. Concatenate arbitrarily many of these subchains in the row and contradict (1).

Fix ε=λ/8. Let A contain 0, 1 and the μ-quantile points at levels ε,2ε,… up to μ([0,1]), taking the leftmost crossing of each level and removing duplicates. The number of marks is at most L=2+⌊Λ/ε⌋, uniformly across rows. Each open gap (a,b) between consecutive marks has μ((a,b))≤ε. Indeed, if the increase strictly inside the gap exceeded ε, there would be two points inside with the cumulative masses differing by more than ε. A positive multiple of ε strictly between them would have its first crossing inside the gap.

For any fixed δ>0 shorter than all these gaps, there is an index after which, simultaneously for all gaps,

    ||P_{[a+δ,b)} x_j|| ≤ 3ε.                                                       (5)

For each gap use (4) to choose η>0 with b((b−η,b))≤ε, and with b−η>a+δ. The remaining portion [a+δ,b−η] is contained in the open interval (a+δ/2,b−η/2) whose closure lies inside the gap. Its limsup projection norm is ≤ε by (3). The limsup for the whole part [a+δ,b) is ≤2ε by the triangle inequality, so (5) holds eventually for the finitely many gaps. Thus if an increasing subchain in a late block has mass >3ε, there is a mark a in the numerical convex hull of that subchain, or a support value of the subchain in (a,a+δ) for a mark a. If neither held, the whole hull would lie inside one gap and all selected entries in the part bounded by (5).

## 3. Order the rows before selecting the blocks

Take a large integer m and any m distinct rows, with each finite mark set A_n attached. There is an ordering of these rows in which no increasing subsequence of length k=⌈m^{3/4}⌉ can be assigned one strictly increasing mark from each of its rows. To see this, randomly order the m rows. Fix any unordered k-set of rows, and fix choices of one mark for each. If these marks are distinct, their relative increasing order occurs with probability 1/k!, and if they have coincidences they cannot form a strictly increasing tuple. Thus the expected total number of forbidden choices is bounded by

    (m choose k) L^k / k!  ≤  (e² L m / k²)^k  < 1

for m sufficiently large. A good ordering exists.

Select one block from each row in this good ordering, so that the natural supports occur successively. For this finite collection let A_* denote the union of the mark sets. Because all q coordinates are distinct, ignore the finitely many ambient positions that have q in A_*. At each step, first choose a positive δ smaller than every gap between distinct marks of A_* and small enough that for every already selected support value q and every mark a∈A_* with q>a we have δ<q−a. This is possible because only finitely many strict positive distances are involved. Choose a late enough block in the current row after all earlier supports, beyond all positions with q∈A_*, and satisfying (5) for its own row and the just chosen δ.

Let C be any chain in the sum of the m selected blocks. Any row in which its contribution exceeds 3ε has a mark a by §2 with either a in the convex hull of its chain coordinates or a chain coordinate in (a,a+δ). Associate to that row the representative a in the first case or the latter coordinate in the second. The hulls of C's coordinates in consecutive contributing rows are strictly ordered, so their representatives strictly increase. The representative for a given mark lies in [a,a+δ), and these intervals for distinct marks belong to disjoint, correctly ordered neighborhoods of the common mark set A_*. Consequently the assigned marks are nondecreasing. They cannot repeat: in the earlier hull of any two rows assigned a mark a there is a support coordinate strictly greater than a, since if the hull contains a its endpoints are not marks, and otherwise a coordinate in (a,a+δ) is supplied. Any representative in a later row assigned the same a is strictly below that earlier support coordinate, by the choice of the later δ. That contradicts the ordering of the hulls. Thus each row contributing >3ε yields a strictly increasing mark, and there are fewer than k such rows in any chain.

The chain total is therefore at most Λ(k−1)+3εm. It bounds the norm of the sum of the selected m blocks. But (1) requires this norm to be at least λm. With 3ε=3λ/8 and k/m→0 this is impossible for all sufficiently large m. This contradicts the assumed isomorphic embedding and answers the first part of Question 5.9.

## Prior scope and reusable conclusion

2605.14072v1 §5 opening definitions and Proposition 5.1/Theorem 5.3 sets the ambient chain norm and shows independence of the rational bijection. Its Lemmas 5.5, 5.7 and Theorem 5.8 exclude the *opposite* sum c₀(ℓ₁). Their proof takes one increasing ℓ₁ witness from each row and concatenates witnesses in compatible order, which does not exclude the ℓ₁ sum of c₀ rows here. Source §6 emulates several unconditional sequence spaces, so a general noncontainment based on unconditionality alone would fail. The present proof uses the availability of arbitrary row orders plus a uniformly bounded finite choice of strict marks for significant mass in each row. The interval concatenation input is elementary within the same norm, and the upper bound relies on the specific one-sided natural-order/real-order relation.

Checked arXiv version and related preprints, bibliographic and journal title channels, the listing by Borodulin-Nadzieja at https://www.math.uni.wroc.pl/~pborod/preprints/, Farkas and Pelczar-Barwacz channels, and exact question/title/identifier plus ℓ₁(c₀) aliases across GitHub/Lean, MathDB and clawrXiv; found no competing direct response to this exact scope. Same-version independent audit pending.
