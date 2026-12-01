# circular Dyck cyclic sieving at each circular-peak count

**Independently checked answer**

## Original problem

Refine Theorem 22 for circular Dyck paths CDP(n,w) under one-step area-sequence rotation by the count k of circular peaks a_{i+1}<=a_i. Test the natural refinement by the original binary-word major-index polynomial on each fixed-k set.

Every n,w>=1, k and nth root, original ALP area constraints, pair x,b representation with last bit 1 and boundary strips, same rotation and same major-index convention.

[Published §9 first paragraph (p.30) and Theorem 22, same exact statistic called valleys in arXiv v1 and circular peaks in publication.](https://www.combinatorics.org/ojs/index.php/eljc/article/download/v26i4p16/pdf/#page=30)

## Result

Let the east step increase $H$ and the north step decrease it. Rotating the bits left one position and taking the new starting height at the first visited vertex is a bijection of the enlarged set. Modulo $d$ it replaces $m_{\rm cyc}$ by $m_{\rm cyc}-k$. The sum over that set is therefore zero when $d\nmid k$. Height reflection $H\mapsto w+2-H$ complements every bit and exchanges the two last-bit classes. It takes cyclic descents to cyclic ascents. The difference between the sums of the cyclic ascent and descent positions is
$\sum_{i=1}^L i(b_{i+1}-b_i)=L b_1-n$, divisible by $d$. So reflection preserves the $\xi$-weight, and each last-bit class contributes exactly half the enlarged sum. This proves the second case of (1).

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
