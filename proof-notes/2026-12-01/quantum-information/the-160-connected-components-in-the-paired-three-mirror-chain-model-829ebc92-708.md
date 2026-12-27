# The 160 connected components in the paired three-mirror chain model

[Research question card](../../../problems/quantum-information/the-160-connected-components-in-the-paired-three-mirror-chain-model-829ebc92-708.md)

## Original problem

Let x=(d1,d2,d3,Ω1,Ω2)∈R^5 satisfy the first-order focal and Petzval polynomial equations f1(x)=f2(x)=0, (−1)^k d_k>0, c_k(x)≠0 (k=1,2,3), with obscuration-free and non-grazing polygonal chain; label by the signs of Ω1,Ω2,c1,c2,c3 together with the obscuration-free topological name. Does this semi-algebraic set have exactly 160 connected components?

Planar three-mirror focal systems; f1,f2 as in the authors’ ref. [7] (first-order optical polynomial equations); components in the Euclidean topology of R^5.

[Conclusion and prospects ("we conjecture that there are 160 connected components")](https://arxiv.org/abs/2505.09621v1)

## Result

The 160 connected components in the paired three-mirror chain model.

Franck–Drogoul arXiv:2505.09621v1 §5 and conclusion. The exact paired on–off axis chain model includes both focal signs, the focal and Petzval equations, nonzero curvatures, non-obscuration, non-grazing, and the axial symmetry used for the GOFFA enumeration.

## Proof and verification

**Scope.** Franck–Drogoul arXiv:2505.09621v1 §5 and conclusion. The exact paired on–off axis chain model includes both focal signs, the focal and Petzval equations, nonzero curvatures, non-obscuration, non-grazing, and the axial symmetry used for the GOFFA enumeration.

[Original, §5 and conclusion](https://arxiv.org/pdf/2505.09621v1#page=23). [Focal/Petzval equations and axis-only results](https://arxiv.org/pdf/2412.11546v2#page=18). [Off-axis-only classification](https://arxiv.org/pdf/2501.04748v1#page=10). Search on 2026-12-01 covered the exact wording, quantity and synonyms, author lists, the cited arXiv papers and their successors, GitHub, GitLab, Lean and a research repository. The two cited classifications treat the separate factors. Figure 8 of the source samples the 160 names. The missing upper bound is whether each paired name has one component. We prove this and nonemptiness directly.

## 1. The original pairing

In §5 the input is an admissible chain \((a_i)_{i=0}^4\). Evaluate the axis equations at \(d_k=(-1)^k|a_{k+1}-a_k|\) and magnifications \(\Omega_1,\Omega_2\). The paper fixes the incoming half-axis ending at \(a_1\), and samples \(a_2\) on one side of this axis. This is the axial-symmetry quotient used in their count; the turn at the first mirror cannot vanish (a vertex ahead gives grazing and a vertex behind gives incoming obscuration). We choose the representative with positive first turn. Write \(A=-d_1,\ B=d_2,\ C=-d_3>0\). Let \(\mathcal L\) be the admissible chains with this representative, \(\pi:\mathcal L\to(0,\infty)^3\) their three lengths, and \(E_f\) the axis equation set at the normalized focal sign \(f=\pm1\). The paired space of §5 is the fiber product of \(\mathcal L\) and \(E_f\) over the three lengths: the on-axis name is evaluated at the exact lengths of the off-axis input. Common proper rotations, translations, and the positive length of the marker along the incoming half-line, if left in the parametrization, are connected factors. The paper's linkage to a physical beam uses the possibility of a sufficiently small pupil giving the prescribed signed ratios in eq. (2) and Corollary 4.22. Our count concerns that paired chain model. It does not include an independently fixed positive pupil diameter or a deformation constrained to retain additional finite-width optics.

We use the fact that an open continuous surjection onto a connected base with connected fibers has connected total space. In a separation, each fiber lies wholly on one side and the images would separate the base. An open map remains open under base change, as the image of a basic product intersection with the fiber product is \(V\cap g^{-1}(\pi(U))\). All sets here are semialgebraic, so connected sets are path connected.

## 2. Length projections and fibers of the off-axis classes

Take \(a_1=0,\ a_2=u,\ a_3=u+v,\ a_4=(1+p)u+(1+q)v\). The consecutive links \(u,v\) must be independent: collinearity yields grazing or puts a vertex on a nonadjacent ray. The analogous condition for the next pair gives \(p\ne0\). With \(s=\operatorname{sign}\det(u,v)\), the incoming half-line directed from \(a_1\) towards the source has normalized direction \((r,s)\) in the affine basis \(u,v\), \(r\in\mathbb R\). This choice makes the first turn positive. The next turn signs are \(s,-s\operatorname{sign}(p)\). Let \((i,j,k)\) record the three crossings: ray 2 with ray 0, ray 3 with ray 0, and ray 3 with ray 1.

Ray 2 joins \((1,0),(1,1)\), so \(i=1\) iff \(s=+1,r>1\), with \(r=1\) forbidden when \(s=+1\). For \(q>-1\), \(k=0\); \(j=1\) iff \(s=+1\) and \(r\) is strictly between \(1\) and \((1+p)/(1+q)\). In the equal-slope case this interval is empty and its endpoint on the incoming half-line remains forbidden. For \(q<-1\) the horizontal intercept is \(1-p/q\). Zero is forbidden and \(k=1\) iff \(q<p<0\). On the upper portion the incoming slope ranges from \(1\) toward the infinity with sign given by the intercept, and on the lower portion it ranges from \((1+p)/(-1-q)\) toward the same signed infinity. Use the upper portion when \(s=+1\) and the lower when \(s=-1\). For \(q=-1\), the endpoint \(1+p\) must lie outside \([0,1]\); the upper slope rule applies and there is no lower portion. All these tests exclude obscuration of an endpoint. Consequently the table lists all possible triples. For each allowed \((p,q)\) the allowed \(r\)'s form one nonempty open interval, possibly unbounded.

| \(s\) | Sign of \(p\) | \((i,j,k)\) | Additional planar condition | Admissible lengths |
|---|---|---|---|---|
| \(+\) | \(+\) | \(000\) | all | all |
| \(+\) | \(+\) | \(110\) | \(q<p\) | all |
| \(+\) | \(+\) | \(100\) | \(q>-1\) | all |
| \(+\) | \(+\) | \(010\) | \(p<q\) | all |
| \(+\) | \(-\) | \(000\) | \(q>-1\) | all |
| \(+\) | \(-\) | \(100\) | \(q>-1\) or \(p<q\) | all |
| \(+\) | \(-\) | \(010\) | \(p<q\) | all |
| \(+\) | \(-\) | \(110\) | \(-1<q<p<0\) | \(C<A+B\) |
| \(+\) | \(-\) | \(001,111\) | \(q<-1,\ q<p<0\) | \(B<A+C\) |
| \(-\) | \(+\) | \(000\) | all | all |
| \(-\) | \(+\) | \(010\) | \(q<-1\) | all |
| \(-\) | \(-\) | \(000\) | \(q>-1\) or \(p<q\) | all |
| \(-\) | \(-\) | \(010\) | \(p<q<-1\) | \(A<B+C\) |
| \(-\) | \(-\) | \(001,011\) | \(q<-1,\ q<p<0\) | \(B<A+C\) |

These are the sixteen distinct GOFFA classes (turns and crossings) in the axial quotient. To verify the last column and the length-fiber topology, fix \(A,B,C>0\). At \(pq\ne0\), the equation \(C^2=p^2 A^2+q^2 B^2+2pqABt\) gives one legal turn cosine \(t\) exactly when
\[
 \big|\,|p|A-|q|B\,\big|<C<|p|A+|q|B .
\]
Each planar conjunction in a given sign of \(q\) therefore cuts out a convex polygonal region. The two union rows have overlapping admissible arms in each sign: for \(q<0\), use small \(q\) and \(p\) near \(-C/A\) with \(p<q\), for example from \(t=0\); for \(q>0\) both arms hold. In rows admitting \(q=0\) the point \((p,q)=(\operatorname{sign}(p)C/A,0)\) is interior to the stated planar conditions. Here the cosine \(t\) is free in \((-1,1)\). The \(p\) derivative of the length equation at each such point is \(2p A^2\ne0\), giving paths from the degeneracy to both signs of \(q\) with \(t\) fixed. This glues the convex pieces. The remaining rows have just one sign of \(q\).

The rows admitting \(q=0\) have all length triples. For \(0<p<q\), scale a fixed ratio \(p/q\in(0,1)\) to put \(C\) between the sum and difference. For \(p>0,q<-1\), balance \(pA=|q|B\) with large \(|q|\). In \(-1<q<p<0\) the sum is less than \(A+B\); when \(C<A+B\), choose \(\rho=|p|/|q|<1\) close to 1 so that \(\rho A+B>C\), then choose \(|q|\) between \(C/(\rho A+B)\) and \(\min(1,C/|\rho A-B|)\). A quotient by zero here indicates no second upper bound. For \(q<-1,q<p<0\), if \(B\ge A+C\) the length difference is greater than or equal to \(C\). Conversely, if \(B<A+C\), choose \(0<\rho<1\) with \(|\rho A-B|<C\) and fit \(|q|>1\) between the sum/difference bounds. The same argument for \(p<q<-1\) chooses \(\rho>1\) and gives exactly \(A<B+C\). This proves every length range shown in the table.

Reinstating \(r\) is an open projection with interval fibers: actual ray incidences are strict conditions throughout the admissible set, even if auxiliary \(q\) is 0 or \(-1\). Hence each fixed-length fiber in each class is connected. The full off-axis length map in each row is open: locally vary all three positive link lengths independently, keeping successive directions and the incoming half-line fixed and reconstructing the vertices successively. Strict admissibility and the crossing/turn data persist locally. This gives local continuous sections through every admissible input.


## 3. The clipped on-axis signatures

We now show that all ten on-axis signatures are nonempty and connected after imposing any one of the three length restrictions in the table. Separate on- and off-axis connectedness by itself would leave this obligation open.

Put \(m=\Omega_1,\ n=\Omega_2=f C/m\), by the focal equation (5), so \(m,n\ne0\). Read the curvatures directly from eq. (1) of [arXiv:2412.11546v2](https://arxiv.org/pdf/2412.11546v2#page=3), with object at infinity and \(v'_3=1/d_3\):
\[
 2c_1=(m-1)/A,\qquad
 2c_2=(m-1)/(mA)+(1-n)/B,\qquad
 2c_3=(1-n)/(nB)-1/C .
\]
Thus \(2(-c_1+c_2-c_3)=-(m-1)^2/(m A)-(n-1)^2/(n B)+1/C\). Multiplication by \(fmABC\), nonzero throughout, yields exactly
\[
 A\{fBm-(m-fC)^2\}=fBC(m-1)^2.
\]
Also the curvature exclusions are precisely
\[
 Q_1=m-1\ne0,\quad Q_2=A(C-fm)+fB(1-m)\ne0,\quad Q_3=fm-C-B\ne0 .
\]
In fact \(Q_1=2Ac_1,\ Q_2=-2 f m ABc_2,\ Q_3=2BCc_3\). This provides a direct substitution check independent of the sign convention in the auxiliary second equation of the printed Gröbner form (30). Since \(Q_1\ne0\), the coefficient of \(A\) cannot vanish for legal data. Solving for \(A\) retains the full locus, including legal double roots in \(m\).

### Positive focal length

The equation forces \(m>0\). Use coordinates
\[
 x=m-1\in(-1,\infty)\setminus\{0\},\quad y=1-C/m<1,\quad z>0,\quad
 \alpha=\frac{y^2}{1-y},\quad\beta=\frac{x^2}{1+x}.
\]
The exact parametrization is \(C=m(1-y),\ B/C=\alpha+z,\ A/C=(\beta/z)(\alpha+z)\); the inverse uses \(z=\beta B/A\). The signs of \(Q_1,Q_2,Q_3\) are the signs of \(x,-x(z+xy),y-z\), respectively. In fact \(Q_3/C=y-z\); the multiplier in \(Q_2/B=(1-m)m[B+(C-1)(m-C)]/[Bm-(m-C)^2]\) has the sign of \(1-m\), and the bracket equals \(C(z+xy)\).

Inside a signed \(y\) sector, set \(s_0=z/|y|>0\) and \(\gamma=|y|/(1-y)\). For \(y>0\), \(Q_3>0\) iff \(s_0<1\). Here \(Q_2<0\) if \(x>0\), while for \(x<0\) one has \(Q_2>0\) iff \(s_0>|x|\). For \(y<0\), \(Q_3<0\). Here \(Q_2>0\) if \(x<0\), while for \(x>0\) one has \(Q_2>0\) iff \(s_0<x\). For prescribed signs these are nonempty convex regions of the \((x,s_0)\) base whenever the indicated sector occurs. The lengths are
\[
 A/C=(\gamma+s_0)\beta/s_0,\qquad B/C=(\gamma+s_0)|y|.
\]
As \(\gamma\) increases from zero, \(|y|=\gamma/(1+\gamma)\) for \(y>0\), or \(\gamma/(1-\gamma)\) for \(y<0\) where \(0<\gamma<1\). For \(B<A+C\), the difference \(B/C-A/C\) starts negative and is increasing wherever nonnegative: both factors of \((\gamma+s_0)(|y|-\beta/s_0)\) then increase. Thus the difference restriction leaves nonempty interval fibers over the full signed base. For \(C<A+B\), the sum increases and tends to infinity at the right end of either \(\gamma\) interval. This again leaves nonempty interval fibers. The uncut sector and these two restricted sectors are connected, by their open projections.

For \(A<B+C\) shrink \(x\mapsto\lambda x\) for \(0<\lambda\le1\). Keep \(s_0\) fixed unless the sign sector requires \(s_0<|x|\), in which case scale \(s_0\mapsto\lambda s_0\) as well. Every sign restriction persists. In particular the only positive-\(y\) sector requiring \(s_0<|x|\) has \(x<0\) and \(|x|<1\). Both \(s_0\) and \(\beta/s_0\) are nonincreasing along each contraction; for the ratio this follows directly from the function \(\lambda^2/(1+\lambda x)\) or \(\lambda/(1+\lambda x)\). Consequently \((\gamma+s_0)(\beta/s_0-|y|)<1\) persists, whether or not the second factor is positive. For any two points, connect their original base coordinates by a compact path in the signed base. Apply a common sufficiently small \(\lambda\) to the path, so everywhere on it \(\beta/s_0<1/2\) and \((1+s_0)\beta/s_0<1\). This is possible uniformly since the original path is compact in \(s_0>0\), and both contraction rules are continuous in that sign sector. The contracted base then allows all \(\gamma\): for \(\gamma\le1\) use the latter bound, and for \(\gamma>1\) use \(|y|>1/2\) (this occurs only for \(y>0\)). The original points can therefore be joined by their contractions followed by a lift of the contracted base path and a change of \(\gamma\). Each sector is nonempty by the same bounds.

The only signatures meeting \(y=0\) have \(Q_3<0\) and \(Q_2\) of sign \(-x\). Both sides occur in these cases. At \(y=0\), \(A/C=\beta\) and \(B/C=z\). Choose small \(\beta\) with \(z=1/2\) for the uncut and difference restrictions or \(z=2\) for the sum restriction. Small variations of \(y\) keep the signature and all strict inequalities, gluing the two sectors. Every other point on \(y=0\) attaches to the neighboring sectors by the same strictness argument at its own \(x,z\). There are six signatures, three per sign of \(x\), and they all remain connected under any listed restriction.

### Negative focal length

For \(m>0\), put \(t=C/m>0,\ z=B/C>0,\ \alpha=t+1/t+2,\ \beta=(m-1)^2/m\). The exact solution is \(A/C=\beta z/(\alpha+z),\ B/C=z\). Here \(Q_3<0\) and \(Q_2\) has the sign of \(m-1\). This follows by substituting \(A/B=C(m-1)^2/[mB+(m+C)^2]\) in \(Q_2\). For either \(0<m<1\) or \(m>1\), \(\beta\) independently ranges homeomorphically over \((0,\infty)\). At fixed \(t,z\), \(A<B+C\) cuts out a nonempty interval with a positive upper bound on \(\beta\). Each of the other two restrictions gives an interval open towards large \(\beta\) or is automatic. This proves connectedness and nonemptiness for the two signatures by open projection to \((t,z)\).

For \(m<0\), put \(w=-m>0,\ t=C/w,\ \alpha=t+1/t-2,\ \beta=(w+1)^2/w,\ \tau=B/(C\alpha)\). The exact equation requires \(t\ne1,\ 0<\tau<1\), and gives
\[
 A/C=\beta\tau/(1-\tau),\qquad B/C=\alpha\tau .
\]
Indeed to solve for positive \(A\) one needs \(B<(C-w)^2/w=C\alpha\). Here \(Q_1<0\); with \(r'=C-w\), \(Q_2\) has the sign of \(B+(C+1)r'\) and \(Q_3=-r'-B\). Thus \(t>1\) gives \(Q_2>0,Q_3<0\), while \(t<1\) gives \(Q_2<0,Q_3>0\), since \(B<(w-C)^2/w<w-C\). On either side of \(t=1\), \(\alpha\) independently ranges homeomorphically over the positive axis. At fixed \(w,\tau\), \(B<A+C\) gives a positive upper bound on \(\alpha\), and the other two restrictions give lower bounds or are automatic. The fibers over \((w,\tau)\) thus stay nonempty intervals. This proves connectedness of the two remaining negative-focal signatures. The two focal signs are distinct by the sign of the nonzero product of the magnifications.

## 4. Total count

For every off-axis row and every on-axis signature restrict the latter to the length range of the row. Section 3 gives one nonempty connected base. Its pullback is connected by the open projection and connected fibers from Section 2. Distinct choices cannot be joined, since the crossing/turn data and the signs used in Section 3 are continuous discrete invariants. The answer is exactly \(16(6+4)=160\) connected components.
