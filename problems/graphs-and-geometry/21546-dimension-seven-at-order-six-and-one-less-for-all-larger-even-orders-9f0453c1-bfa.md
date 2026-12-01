# 21546 — Dimension seven at order six and one less for all larger even orders

**Independently checked answer**

## Original problem

Work in S(n), the space of real symmetric n x n matrices with the trace inner product. Let CP(n) = cone{ x x^T : x in R^n_+ } be the cone of completely positive n x n matrices; its dual is the copositive cone COP(n) = { X in S(n) : t^T X t >= 0 for all t in R^n_+ }. Call a nonempty convex subset F of CP(n) a face if, whenever x, y are in CP(n) and alpha x + (1 - alpha) y lies in F for some alpha in (0,1), both x and y lie in F; call a face F a maximal face of CP(n) if F is not equal to CP(n) and there is no face F' of CP(n) with F' not equal to CP(n) and F properly contained in F'. Let dim(F) be the dimension of the affine hull of F, and define low(n) := min{ dim(F) : F is a maximal face of CP(n) }, the tight lower bound on the dimensions of the maximal faces of CP(n). The following is known: low(n) >= n for every integer n > 2; low(n) = n for every odd n >= 5; low(n) <= (n^2 - 5n + 8)/2 for every n >= 6; and low(n) <= n + 3 for every even n >= 6, this last bound being obtained by exhibiting a single maximal face of dimension exactly n + 3, namely the intersection of CP(n) with the hyperplane orthogonal to one explicit matrix that generates an exposed extreme ray of COP(n). Combining these facts, the current state of knowledge in the even case is 6 <= low(6) <= 7 and n <= low(n) <= n + 3 for even n >= 8, and no exact value is known for any even n >= 6. Question: for even n >= 6, determine the exact value of low(n), thereby closing this gap; failing that, strictly improve at least one of the two bounds n <= low(n) <= n + 3, i.e. either prove a lower bound strictly greater than n on the dimension of every maximal face of CP(n) for even n, or exhibit a maximal face of CP(n) of dimension strictly less than n + 3 for even n.

Maximal faces of CP(n) are CP(n) intersected with hyperplanes orthogonal to exposed extreme rays of COP(n).

[Section 5, Conclusion](https://arxiv.org/abs/2603.09633)

## Result

Rows 14–18 already have at least seven distinct minimal supports; the other cases (NE and O5) were discharged by the elementary analysis above. The generic extended-support table suffices also at the nongeneric parameters of each fixed minimal-support class. Hildebrand–Afonin §2 identifies the remaining matrices as boundary matrices of the corresponding main pieces, with the same minimal support class and additional zero equalities. One can also see preservation directly: normalize the zeros on the two fixed supports along the approximating sequence and take limits on the simplex. Their limits are zeros of the limit matrix on these supports and cannot lose a positive coordinate, as each prescribed support is still minimal in that class. There is only one normalized minimal zero per support (a second independent kernel vector would yield a smaller support by a perturbation until a coordinate becomes zero). Thus the pairing remains zero by continuity. The two open pieces 9.1/9.2 and 13.1/13.2 both appear in the table, so a boundary in either is covered. This proves the lower bound seven, over all maximal faces.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
