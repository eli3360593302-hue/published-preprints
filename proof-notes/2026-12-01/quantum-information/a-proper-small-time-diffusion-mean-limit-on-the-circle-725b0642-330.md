# A proper small-time diffusion mean limit on the circle

[Research question card](../../../problems/quantum-information/a-proper-small-time-diffusion-mean-limit-on-the-circle-725b0642-330.md)

## Original problem

Is there a complete Riemannian manifold M and a law P on M such that the t→0 limit set of diffusion mean sets is a proper subset of the intrinsic Fréchet mean set?

[Section 3.4, Diffusion means on manifolds](https://arxiv.org/abs/2402.12290)

## Result

For $|y-v|\le1/48$, $d(0,y)\le11/48$ and $d(a,y)\le3/48$. At the reflected point, $d(a,Ry)\ge13/48$. In fact the corresponding distances at the centers are $5/24,1/24,7/24$, respectively. Applying (1) and using nonnegativity of the remaining term at $Ry$ gives

$$
H_t(Ry)-H_t(y)
 \ \ge\ \tfrac18 e^{-(11/24)/(2t)}
       -\tfrac34 C e^{-(13/24)/(2t)}
 \ >\ 0
$$

for every sufficiently small $t>0$, uniformly in the full neighborhood. Thus (2) strictly improves there on reflection. No diffusion mean at those times can belong to that neighborhood of $v$. The mean sets are nonempty and compact by continuity and compactness. Uniform convergence and the exclusion imply all their elements converge to $u$, uniformly over the set as $t\downarrow0$, since a sequence of elements staying away from $u$ would have a cluster point at $v$ or outside the intrinsic mean set. In particular the upper and lower Kuratowski limits along any sequence $t_k\downarrow0$ are both $\{u\}$, strictly contained in $\{u,v\}$.

## Proof and verification

**Original question.** Shayan Hundrieser, Benjamin Eltzner and Stephan Huckemann, [A lower bound for estimating Fréchet means, Annals of the Institute of Statistical Mathematics, DOI 10.1007/s10463-026-00989-6, §3.4, paragraph after the diffusion mean definition](https://link.springer.com/article/10.1007/s10463-026-00989-6#Sec9), ask whether the small-time limit of the diffusion mean set can be a proper subset of the intrinsic mean set. See also [arXiv:2402.12290 §3.4](https://arxiv.org/html/2402.12290#S3.SS4). The answer is yes on the complete unit-circumference Riemannian circle, with three atoms and positive rational weights.

**Scope.** 完整回答原存在问题。对下面同一个 \(P\)，两个内蕴 Fréchet 均值准确并列；任意 \(t\downarrow0\) 序列的扩散均值集上下 Kuratowski 极限皆为其中一个点，且实际上按 Hausdorff 距离收敛。

## 1. Exact intrinsic tie

On \(\mathbb R/\mathbb Z\) with its length metric, set \(a=1/4\), \(b=7/12\), and
\[
 P=\tfrac12\delta_0+\tfrac14\delta_a+\tfrac14\delta_b.
\]
Write \(F(y)=\int d(x,y)^2\,dP(x)\). The cut points in one period are \(1/12\), \(1/2\), \(3/4\). In each interval between successive cut points the three squared distances are ordinary squared distances to fixed lifts of \(0,a,b\). On the indicated lifts of the intervals, the three quadratics have the following natural centers and values there:
\[
\begin{array}{c|c|c|c}
\text{interval}&\text{lifts}&\text{weighted center}&\text{minimum}\\ \hline
(-1/4,1/12)&(0,1/4,-5/12)&u=-1/24&11/192\\
(1/12,1/2)&(0,1/4,7/12)&v=5/24&11/192\\
(1/2,3/4)&(1,1/4,7/12)&17/24&19/192
\end{array}
\]
These entries follow by completing the square with weights \(1/2,1/4,1/4\); equivalently the variance for lifts \(x_i\) is \(\sum_{i<j}p_i p_j(x_i-x_j)^2\). At the common cut endpoints the neighboring quadratics agree by continuity, and the same completed squares give strictly larger values than \(11/192\). Thus the intrinsic Fréchet mean set is \(\{u,v\}\) modulo one.

## 2. Exact wrapped kernel and uniform bounds

For Brownian generator \(\frac12\Delta\) as in the source, put \(q=d(x,y)\in[0,1/2]\). The heat kernel is the periodization of the Gaussian, hence
\[
 K_t(x,y)=(2\pi t)^{-1/2}e^{-q^2/(2t)} S_t(q),\qquad
 S_t(q)=\sum_{k\in\mathbb Z}
      \exp\!\left[-\frac{k^2+2kq}{2t}\right].
\]
It satisfies the heat equation with the required periodic point-mass initial condition by periodizing the line kernel. This also follows from the wrapped formula [Bendikov–Saloff-Coste, Eq. (2.1)](https://www.numdam.org/item/10.1016/j.anihpb.2003.02.001.pdf#page=4) by matching the time and length normalizations.

Set \(h_t(q)=\log S_t(q)\). For \(0<t\le1\), \(0\le q\le1/2\), one has
\[
 0\le h_t(q)\le C,\qquad C:=2\sum_{k=1}^\infty e^{-k(k-1)/2}<\infty .
\]
Indeed \(k^2+2kq\ge |k|(|k|-1)\) and \(\log(1+x)\le x\). More precisely, for \(0\le q\le D\le1/2\),
\[
 h_t(q)\le C e^{-(1-2D)/(2t)},\qquad
 h_t(q)\ge \tfrac12 e^{-(1-2q)/(2t)}.
 \tag{1}
\]
For the upper bound, \(k^2-2|k|D-(1-2D)=(|k|-1)(|k|+1-2D)\ge |k|(|k|-1)\) for \(k\ne0\). For the lower bound take the single term \(k=-1\) in \(S_t(q)-1\) and use \(\log(1+x)\ge x/2\) for \(0\le x\le1\).

After removal of the spatially constant Gaussian normalization and multiplication by \(2t\), the objective minimized by the diffusion means is
\[
 F_t(y)=F(y)-2t H_t(y),\qquad H_t(y)=\int h_t(d(x,y))\,dP(x).
 \tag{2}
\]
The first bound gives uniform convergence \(F_t\to F\). Therefore every cluster point of minimizers as \(t\downarrow0\) belongs to \(\{u,v\}\).

## 3. Exclusion of one intrinsic mean

Consider the reflection \(R(y)=2b-y\) modulo one. It fixes atom \(b\), maps \(v\) to \(u\), and maps the radius \(1/48\) neighborhood of \(v\) to that of \(u\) while both neighborhoods lie strictly within their respective quadratic intervals. In these neighborhoods \(F(Ry)=F(y)\), because the two quadratic minima tie and \(R\) reverses the centered coordinates. Also the \(b\)-term of \(H_t\) is identical at \(y\) and at \(Ry\).

For \(|y-v|\le1/48\), \(d(0,y)\le11/48\) and \(d(a,y)\le3/48\). At the reflected point, \(d(a,Ry)\ge13/48\). In fact the corresponding distances at the centers are \(5/24,1/24,7/24\), respectively. Applying (1) and using nonnegativity of the remaining term at \(Ry\) gives
\[
 H_t(Ry)-H_t(y)
 \ \ge\ \tfrac18 e^{-(11/24)/(2t)}
       -\tfrac34 C e^{-(13/24)/(2t)}
 \ >\ 0
\]
for every sufficiently small \(t>0\), uniformly in the full neighborhood. Thus (2) strictly improves there on reflection. No diffusion mean at those times can belong to that neighborhood of \(v\). The mean sets are nonempty and compact by continuity and compactness. Uniform convergence and the exclusion imply all their elements converge to \(u\), uniformly over the set as \(t\downarrow0\), since a sequence of elements staying away from \(u\) would have a cluster point at \(v\) or outside the intrinsic mean set. In particular the upper and lower Kuratowski limits along any sequence \(t_k\downarrow0\) are both \(\{u\}\), strictly contained in \(\{u,v\}\).

## Source boundary

The exact question appears in both the Annals version of record (online 22 June 2026) and the public arXiv version. Brownian normalization is as in the original. The nearest direct mechanism is the short-time inclusion and the wrapped Gaussian formula. [Brun–Westin–Herberthson–Knutsson, ICASSP 2007, Eq. (5) and discussion of Figs. 2–4](https://dihana.cps.unizar.es/proceedings/ICASSP/2007/pdfs/0301053.pdf), already use the circle heat kernel and examine short-time convergence for their sampled configurations. That paper gives no proper-subset result when two exact intrinsic minima tie. The Düsberg examples cited in the source concern the opposite limit \(t\to\infty\) and the extrinsic mean set. The author bibliographies (Hundrieser and Göttingen), publisher, arXiv, recent searches on the short-time/small-time proper-subset equivalent, and exact paper-ID searches in GitHub/Lean did not surface a same-range short-time example. The strict whole-neighborhood comparison here uses the next Gaussian image, with a uniform exponential gap at identical intrinsic cost. No numerical or asymptotic remainder conjecture is required.
