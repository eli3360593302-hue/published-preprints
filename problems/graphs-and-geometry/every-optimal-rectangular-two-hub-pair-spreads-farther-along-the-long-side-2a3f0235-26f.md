# Every optimal rectangular two-hub pair spreads farther along the long side

[Read the full proof](../../proof-notes/2026-12-01/graphs-and-geometry/every-optimal-rectangular-two-hub-pair-spreads-farther-along-the-long-side-2a3f0235-26f.md)

**Independently checked answer**

## Original problem

For every a>0 with a≠1, let X and Y be independent uniform points in the width-one, length-a rectangle [0,1]×[0,a]. Locate two hubs p1=(p11,p12) and p2=(p21,p22) in this rectangle to minimize E[min{i=1,2} {||X-pi||_1+||Y-pi||_1}], and, without loss of the northeast ordering used in the two case formulations, impose p21≥p11 and p22≥p12. Define Δ1=p21-p11 and Δ2=p22-p12. Is it true that the global minimum over the Case 1 feasible set Δ1≥Δ2 is smaller than the global minimum over the Case 2 feasible set Δ1<Δ2 for every 0<a<1, whereas the Case 2 minimum is smaller than the Case 1 minimum for every a>1?

[Appendix 10.7, Two Hubs in a Non-Square Rectangle](https://arxiv.org/abs/2501.08439v1)

## Result

Wu–Geunes–Nie, arXiv:2501.08439v1 Appendix 10.7, unconditional conjecture immediately preceding Table 3 (publisher version Appendix G, DOI 10.1080/24725854.2026.2621996). For every nonsquare rectangle with uniform independent endpoints and the original two-hub Manhattan route cost, every minimizing pair is centered across the rectangle center, and its absolute coordinate gap is strictly larger along the longer side. More strongly the best value is strictly less than even the infimum in the contrary gap regime. This answers the original dichotomy, including the noncompact interpretation of the strict case, without needing to express the two values in radicals.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
