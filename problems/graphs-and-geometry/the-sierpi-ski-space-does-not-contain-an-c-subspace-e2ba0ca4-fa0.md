# The Sierpiński space does not contain an ℓ₁(c₀) subspace

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/the-sierpi-ski-space-does-not-contain-an-c-subspace-e2ba0ca4-fa0.md)

**Independently checked answer**

## Original problem

Does the Sierpiński Banach space X_f contain a closed subspace isomorphic to ℓ₁(c₀)?

f:N→Q bijective, X_f is the combinatorial clique-family space of the Sierpiński graph as defined in §5. A closed linear isomorphic copy is required. Thm5.3 makes the class independent of f.

[Borodulin-Nadzieja–Farkas–Pelczar-Barwacz, §5 Question 5.9 first sentence, Theorem5.3](https://arxiv.org/pdf/2605.14072v1)

## Result

Let C be any chain in the sum of the m selected blocks. Any row in which its contribution exceeds 3ε has a mark a by §2 with either a in the convex hull of its chain coordinates or a chain coordinate in (a,a+δ). Associate to that row the representative a in the first case or the latter coordinate in the second. The hulls of C's coordinates in consecutive contributing rows are strictly ordered, so their representatives strictly increase. The representative for a given mark lies in [a,a+δ), and these intervals for distinct marks belong to disjoint, correctly ordered neighborhoods of the common mark set A_*. Consequently the assigned marks are nondecreasing. They cannot repeat: in the earlier hull of any two rows assigned a mark a there is a support coordinate strictly greater than a, since if the hull contains a its endpoints are not marks, and otherwise a coordinate in (a,a+δ) is supplied. Any representative in a later row assigned the same a is strictly below that earlier support coordinate, by the choice of the later δ. That contradicts the ordering of the hulls. Thus each row contributing >3ε yields a strictly increasing mark, and there are fewer than k such rows in any chain.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
