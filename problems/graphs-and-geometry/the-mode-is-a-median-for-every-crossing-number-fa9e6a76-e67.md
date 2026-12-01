# The mode is a median for every crossing number

**Independently checked answer**

## Original problem

For each integer c >= 3, let K_c be the set of 2-bridge knots with crossing number c, counting only one representative of a knot and its mirror image. Set n = ceil((c+1)/2), and for each integer b with 2 <= b <= n let k_{c,b} be the number of knots in K_c with braid index b. An integer m in this range is a median index if sum_{b=2}^m k_{c,b} >= |K_c|/2 and sum_{b=m}^n k_{c,b} >= |K_c|/2. It is proved that m_c = ceil(c/3)+1 is a mode, meaning k_{c,m_c} >= k_{c,b} for every integer b with 2 <= b <= n, and the median claim has been checked for 3 <= c <= 10,000. Is m_c also a median index for every integer c >= 3?

Mode proved; mean ~c/3+11/9, variance ~2c/27-10/81 proved; median checked for 3<=c<=10000.

[Section 4, The mode of the braid indices of 2-bridge knots](https://arxiv.org/abs/2401.08388)

## Result

Every integer crossing number $c\ge3$, counting 2-bridge knots up to mirror, with precisely the two inclusive median inequalities in Clark–Frank–Lowrance Conjecture 4.3. The asserted mode $m_c=\lceil c/3\rceil+1$ is a median. It is the unique median index except at $c=5$, when both 2 and 3 are median indices.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
