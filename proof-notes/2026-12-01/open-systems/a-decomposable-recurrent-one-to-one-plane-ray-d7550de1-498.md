# A decomposable recurrent one-to-one plane ray

[Research question card](../../../problems/open-systems/a-decomposable-recurrent-one-to-one-plane-ray-d7550de1-498.md)

## Original problem

Let f:[0,\infty)\to\mathbb R^2 be a continuous one-to-one map, and put X=f([0,\infty)). Assume f is recurrent, meaning that \overline{f([n,\infty))}=X for every n<\omega, where closure is taken in X. Must X be indecomposable, i.e. must it be impossible to write X as the union of two proper closed connected subsets of X? (Without the restriction X\subseteq\mathbb R^2, the paper notes that the answer is no.)

[Section 10](https://arxiv.org/abs/1707.05007)

## Result

Lipham §10 Question 4, with recurrence in the image subspace and decomposition into proper subsets closed in that same subspace. The same crosscut construction also supplies the bi-recurrent line in the adjacent Question 5; that strengthening is recorded with this witness.

## Proof and verification

**Scope.** Lipham §10 Question 4, with recurrence in the image subspace and decomposition into proper subsets closed in that same subspace. The same crosscut construction also supplies the bi-recurrent line in the adjacent Question 5; that strengthening is recorded with this witness.

Primary source: David Lipham, *One-to-one composant mappings of [0,∞) and (−∞,∞)*, arXiv:1707.05007v1, §§1–2 and §10, https://arxiv.org/html/1707.05007v1#S10. The source's plane examples in §9 are indecomposable and its nonplanar precedent is explicitly three-dimensional (F. Burton Jones, *One-to-one continuous images of a line*, Fund. Math. 67 (1970), 285–292). Lipham's later arXiv:1804.05440 and 1806.10828 distinguish planar embeddings and decomposable ambient continua but do not provide the recurrent decomposable plane image under this contract. Current exact source-formulation, manuscript ID, author-index and follow-up searches did not locate an earlier answer to Questions 4/5. The construction uses only the crosscut theorem for a Jordan disk (equivalently apply Jordan–Schoenflies and then the Jordan curve theorem). The closure of the ambient image is not used to establish decomposability.

## A crosscut within an arbitrary boundary collar

Let D be a closed Jordan disk. Let p and q be distinct points of its boundary and J one of the two closed boundary arcs from p to q. Write \(K=\partial D\setminus\operatorname{int}_{\partial D}J\) for the complementary closed arc. For any \(\varepsilon>0\) there is a simple arc L from p to q with interior in \(\operatorname{int}D\) and with every point of K within \(\varepsilon\) of L. Moreover \(K\cup L\) is the boundary of a closed Jordan disk \(D'\subseteq D\).

Indeed, take a homeomorphism of the closed unit disk onto D by Jordan–Schoenflies. Parametrize the inverse image of K by a circular interval of angular length less than \(2\pi\). Replace its unit radius by a continuous positive radius, equal to 1 at the ends, strictly less than 1 in the interior and uniformly sufficiently close to 1. This gives an injective crosscut before mapping back, and uniform continuity supplies the desired distance. The stated \(D'\) is the disk on the K side of the crosscut. This follows by the Jordan curve theorem in the unit disk and transport by the homeomorphism; it is the closure of the portion between K and the new arc. Thus every earlier boundary point outside the open arc J stays on the new disk boundary.

## Construction

Use two original closed rectangles \(D_-=[-1,0]\times[0,1]\) and \(D_+=[0,1]\times[0,1]\). Set \(p_n=(0,\tfrac12+\pi^{-1}\arctan n)\) for every integer n. The points are distinct and strictly ordered along their common vertical side. Write \(J_n=[p_n,p_{n+1}]\) for the corresponding boundary segment. Assign even n to the left disk and odd n to the right disk. Construct arcs \(L_n\) between \(p_n\) and \(p_{n+1}\) in stages, one at a time, in order \(0,-1,1,-2,2,-3,3,\dots\). At stage \(j\ge1\) use the assigned side’s current Jordan disk and its uniformly indexed accuracy \(2^{-j}\).

At each stage the current disk boundary on that side is obtained from the rectangle boundary by replacing the open segments of the previously used \(J_n\) with the corresponding crosscuts. The assertion holds initially. In a fixed side the intervals \(J_n\) in use are pairwise disjoint because their indices have the same parity. So the new \(J_n\) is still a boundary arc, and all previously drawn arcs on this side, as well as every reference point \(p_k\), are in the complementary arc K. Apply the crosscut step and replace that disk by \(D'\). This gives the same boundary description for the next stage. The interior of each new arc lies in the open half-plane of its side and avoids all earlier arcs, including their endpoints, except for the forced shared endpoints on the opposite side. In particular, no nonconsecutive arcs intersect. At stage j the new arc is within \(2^{-j}\) of each earlier same-side point in the sense that every point of an earlier arc on this side is within that distance of the new arc. Every \(p_k\) is also within \(2^{-j}\) of the new arc.

Map each time interval \([n,n+1]\) homeomorphically to \(L_n\) in endpoint order. The resulting \(f:\mathbb R\to\mathbb R^2\) is continuous (the consecutive endpoints match and only finitely many time intervals meet any compact time interval) and injective (the just stated intersection property). The same map restricted to \([0,\infty)\) remains continuous and injective.

## Recurrence and the actual decomposition

Let X be either the full image or the restricted nonnegative-time image. For each side there are arbitrarily late construction stages with assigned-side indices arbitrarily large positive, in particular indices above any specified integer \(N\). Thus for any point x of X, including a point on the common vertical line, every ambient neighborhood of x meets \(f[N,\infty)\). If x is interior to \(L_k\), take a stage subsequent to \(L_k\) on its side with index at least N and accuracy less than the neighborhood radius. For a reference endpoint use either side. This proves positive recurrence in the relative topology of X. For the full image the same reasoning uses arbitrarily large negative indices of both parities to establish negative recurrence.

For either X put \(X_-=X\cap\{x_1\le0\}\), \(X_+=X\cap\{x_1\ge0\}\). These two sets are relatively closed, each is proper because arcs occur in both open half-planes, and their union is X. If either set admitted a separation, choose one point in each nonempty relatively open piece and small ambient neighborhoods whose intersections with that set lie in the respective pieces. On that side, one single sufficiently late crosscut with positive index and sufficiently small accuracy comes into both neighborhoods: every chosen point either lies in an earlier arc on that side or is one of the reference endpoints. The whole late arc is in the same set, and an arc cannot meet both sides of a separation of that set. This contradiction proves both \(X_-\) and \(X_+\) connected. They therefore exhibit decomposability of the image itself, proving the negative answer to the ray question and to the bi-recurrent line question.
