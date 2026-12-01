# The plucking polynomial of the delayed star $1^2 4^k 1^2$ is unimodal for every $k\ge7$

**Mathematics checked, prior coverage under review**

## Original problem

For every integer k >= 7, let T_k be the plane hedgehog rooted tree consisting of one root and k+4 leaves ordered from left to right, and give these leaves the delay function f_k with delay word 1^2 4^k 1^2 (that is, delays 1,1, then k consecutive delays 4, then delays 1,1). Let Q(T,f) be defined by Q(single-vertex tree)=1; Q(T,f)=0 if some leaf has delay at least 2 when no delay-1 leaf is available; and otherwise Q(T,f)=sum over v with f(v)=1 of q^{r(T,v)} Q(T-v,f_v), where r(T,v) is the number of edges to the right of the path from v to the root, T-v removes v and its incident edge, and f_v decreases by 1 each surviving old leaf delay but not below 1 (while a newly created leaf has delay 1). Is Q(T_k,f_k) unimodal, meaning that its coefficients are weakly increasing up to some index and weakly decreasing thereafter? This is the proposed continuation of the observed non-unimodality for k=2,3,4,5,6 and computed unimodality for k=1,7,8,9,10.

Source: not unimodal for k=2..6, unimodal for k=1,7,8,9,10 (checked), conjectured for k>6; Garstka gave another non-unimodal hedgehog example.

[Section 3, Calculations and Examples](https://arxiv.org/abs/2311.18059)

## Result

Every integer $k\ge7$ in Example 3.1 of [Ibarra–Landry–Montoya-Vega–Przytycki, arXiv:2311.18059v1, §3](https://arxiv.org/html/2311.18059v1#S3). Coefficient unimodality is allowed to have a plateau.

Evidence · Proof checked independently within the stated scope.

Journal body with underlying Proposition 3.2 inaccessible; independently verified mathematical answer uses the exact recurrence

[Browse topics](../README.md)
