# Sharp maximal central section of the three-dimensional elliptope

**Independently checked answer**

## Original problem

Let E = { (x,y,z) in R^3 : [[1,x,y],[x,1,z],[y,z,1]] is positive semidefinite }. For every unit vector u in S^2, let H_u = {p in R^3 : u dot p = 0}, and let vol_2 denote Euclidean area in H_u. The degree-30 approximation of the radial function of the intersection body of E numerically estimates the maximum of vol_2(E intersect H_u) as 3.7260 near u = (0.7089,-0.0026,-0.7052), while the candidate direction u_0 = (1/sqrt(2),0,-1/sqrt(2)) (so H_{u_0} is x = z) yields the value 8sqrt(2)/3. Prove or disprove that vol_2(E intersect H_u) <= 8sqrt(2)/3 for every u in S^2, and characterize all u for which equality holds; in particular, determine rigorously whether the x = z section, bounded by a parabola and a line segment, is a largest-area central plane section.

[Section 5.1.1, Example 5.6](https://arxiv.org/abs/2505.24352v1)

## Result

**Theorem.** Let $E\subset\mathbb R^3$ consist of $(x,y,z)$ for which the correlation matrix with off-diagonal entries $x,y,z$ is positive semidefinite. For every two-dimensional plane $H$ through the origin,

$$
\operatorname{area}(E\cap H)\le \frac{8\sqrt2}{3}.
$$

Equality holds precisely for the six planes obtained by equating one coordinate to a second coordinate or to its negative. Equivalently the unit normals are precisely the permutations of $(\pm1,\pm1,0)/\sqrt2$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
