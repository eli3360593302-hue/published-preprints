# A cubic whose second critical stem first appears in generation two

[Research question card](../../../problems/open-systems/a-cubic-whose-second-critical-stem-first-appears-in-generation-two-1e110c80-09c.md)

## Original problem

Does a polynomial of degree three admit a stem of a critical-point type appearing for the first time strictly after the first generation of the inverse Poincare function?

Polynomial exactly degree three, nonzero attracting multiplier at the chosen fixed point. Stem and sheet generation are those of Definitions 2.1-2.3; retain an actual analytic continuation and the failed first-generation stem condition.

[arXiv:2611.12213v1, section 6 first paragraph; section 2 Definitions 2.1-2.3 and Example 2.6](https://arxiv.org/pdf/2611.12213v1#page=31)

## Result

A cubic whose second critical stem first appears in generation two.

Meng arXiv:2611.12213v1 §6, first paragraph, interpreting “such an example” by Definitions 2.1–2.3 and the feasible delay $k=2$ in Example 2.6. The answer to whether delay is impossible in degree three is negative. The construction uses a negative nonzero attracting multiplier, which is allowed by the stated problem.

## Proof and verification

**Scope.** Meng arXiv:2611.12213v1 §6, first paragraph, interpreting “such an example” by Definitions 2.1–2.3 and the feasible delay \(k=2\) in Example 2.6. The answer to whether delay is impossible in degree three is negative. The construction uses a negative nonzero attracting multiplier, which is allowed by the stated problem.

## Cubic and its basin

Use the real cubic

$$
 R(z)=-\frac1{16}\left(z-\frac{13}{24}z^2+\frac{z^3}{36}\right),
 \qquad
 \lambda=R'(0)=-\frac1{16}.
$$

Its derivative is \(\lambda(1-z)(1-z/12)\), so its two finite critical points are \(1\) and \(12\), each simple. Write

$$
 a=R(1)=-35/1152,\qquad s=R(12)=9/8 .
$$

Monotonicity on \([0,1]\) and \([1,12]\) gives \(R([0,12])=[a,s]\subset[-2,2]\). On the entire complex disk \(|z|\le2\),

$$
 |R(z)|\le \frac{1+13/12+1/9}{16}|z|<\frac{|z|}{6}
 \quad(z\ne0).
$$

Thus \([0,12]\) lies in the immediate basin \(B\) of zero, since the entire interval is connected to zero and all its points are attracted. The image \(s\) is in \((1,12)\). Its next image satisfies

$$
 a<R(s)\le a+\frac1{16}\int_1^{9/8}(u-1)\,du
 =a+\frac1{2048}<\frac{a}{2}<0.
$$

Consequently the two critical points lie on distinct forward orbits in the sense required by Meng's Lemma 2.1. The orbit of \(1\) is immediately of modulus \(<1/20\). The orbit of \(12\) first visits \(s\ne1\) and then stays of modulus \(<1/20\).

## Koenigs coordinate and the two critical coordinates

Let \(\phi\) be the Koenigs coordinate on \(B\), with \(\phi(0)=0\), \(\phi'(0)=1\), and \(\phi(R(z))=\lambda\phi(z)\). The local Koenigs function extends by \(\lambda^{-n}\phi(R^n(z))\) to all of \(B\). Its inverse germ at zero is exactly the normalized \(g\) of Meng's (2.1).

For real \(|u|\le1/20\), differentiating the Koenigs limit gives

$$
 \phi'(u)=\prod_{j=0}^{\infty}(1-R^j(u))(1-R^j(u)/12),\qquad
 \frac9{10}<\phi'(u)<\frac{11}{10}.
$$

Indeed \(\sum_j |R^j(u)|\le 3/50\) by the disk contraction. Multiplying factors \(1-a_\ell\) for the lower bound gives at least \(1-13/200\). Multiplying \(1+a_\ell\) for the upper bound gives at most \(\exp(13/200)\le 200/187\). The product formula follows from the iterated derivative identity and \(\phi'(R^n(u))\to1\).

On \([0,s]\) we have \(R(t)\in[a,0]\), so

$$
 \phi'(t)=\phi'(R(t))\,R'(t)/\lambda.
$$

Thus \(\phi\) increases strictly from \(0\) to \(W=\phi(1)\) on \([0,1]\), has a nondegenerate local maximum at \(1\), and decreases strictly on \([1,s]\). Set \(w_*=\phi(s)\). The sign of \(R(s)\), its comparison with \(a/2\), and the derivative bounds imply

$$
 0<w_*<W,\qquad
 \frac{w_*}{W}
 =\frac{\phi(R(s))}{\phi(a)}
 >\frac{9}{22}>|\lambda|.
$$

The coordinate of the distant critical point is \(w_c=\phi(12)=w_*/\lambda\). At this point \(\phi'(12)=0\) and \(\phi''(12)=\phi'(s)R''(12)/\lambda\ne0\), so the inverse has a square-root branch there. Its predecessor at \(w_*\) is regular because \(\phi'(s)<0\).

## Principal branch excludes the first generation

For definiteness take the slit domain

$$
 D=\mathbb C\setminus\bigl((-\infty,W/\lambda]\cup[W,\infty)\bigr).
$$

It contains a neighborhood of zero, contains \((0,W)\), and \(\lambda D\subset D\). Its intersections \(U_n=D\cap\{|w|<\delta|\lambda|^{-n}\}\), for small \(\delta>0\), are star-shaped about zero.

We show that the germ \(g_0\) continues as a single inverse branch on \(D\), with
\(\phi(g_0(w))=w\) and \(g_0(w)\in B\). Start on \(U_0\) where this holds by local inversion. On any \(U_n\) where it holds, \(g_0\) agrees on \([0,W)\cap U_n\) with the real inverse of the restriction \(\phi:[0,1)\to[0,W)\). Both are locally analytic along this interval and coincide near zero. In particular, if \(w_*\in U_n\), the value \(g_0(w_*)\) lies in \((0,1)\) whereas \(s>1\).

For \(w\in U_{n+1}\), \(\lambda w\in U_n\). The function \(g_0(\lambda w)\) avoids both critical values of \(R\). If it equals \(a\), applying \(\phi\) gives \(\lambda w=\lambda W\), which is excluded by \(w\in D\). If it equals \(s\), applying \(\phi\) gives \(\lambda w=w_*\), but its value at \(w_*\) is the real inverse in \((0,1)\). Hence the inverse covering of the cubic over the complement of its two critical values lifts \(g_0(\lambda w)\) holomorphically on the simply connected \(U_{n+1}\), choosing the root zero at \(w=0\). The lift agrees with the previous branch near zero and then on \(U_n\). Its image is a connected subset of the attracting basin containing zero, because its image under \(R\) lies in \(B\). It therefore lies in \(B\). Applying the Koenigs equation gives \(\phi(g_0(w))=w\). Induction proves the claim on \(D\).

In particular \(g_0\) never attains \(s\) there. Thus no member of the first generation, defined by \(R(g_j(w))=g_0(\lambda w)\), can have a stem of type \(12\). This exclusion also covers all radial boundary determinations of these sheets. A limiting precursor equal to \(s\) would have, by \(\phi(s)=w_*\), coordinate \(w_*\), which is inside \(D\) where the precursor is regular and takes a different value. The slit is conjugation-symmetric and uses the actual boundary point \(W\) of the Taylor germ, where \(g_0\) tends to 1 along \((0,W)\).

## Actual second-generation stem

On the real interval \((1,s]\), the local inverse of \(\phi\) at \(\phi(t)\) is the first-generation branch \(g_1\) satisfying \(g_1(\phi(t))=t\), distinct from \(g_0\). To see its sheet assignment, first detour around \(W\) on the square-root inverse of \(\phi\) at \(1\). It interchanges the two real inverses at coordinates just below \(W\). Follow the second inverse along the interval of coordinates down to \(w_*\) using \(\phi'(t)<0\). The predecessor equation throughout is \(R(g_1(w))=g_0(\lambda w)\). On the real interval it holds because \(R(t)\in[a,0]\) is in the regular near-zero inverse branch, and \(\phi(R(t))=\lambda\phi(t)\). More explicitly, \(\phi\) is strictly increasing and locally invertible on \([a,0]\); its image is a real interval in \(D\), since \(\phi(a)=\lambda W>W/\lambda\). The inverse on that interval agrees with \(g_0\) by continuation from zero. The real equality then gives the predecessor equation on complex neighborhoods.

In particular, \(g_1(w_*)=s\) and \(g_1'(w_*)=1/\phi'(s)\ne0\). Solve

$$
 R(g(w))=g_1(\lambda w)
$$

near \(w=w_c\) with \(g(w_c)=12\). The left side has local degree two at \(12\), while the right side equals \(s+\lambda g_1'(w_*)(w-w_c)+O((w-w_c)^2)\). This yields two local branches glued at \(w_c\), both successors of the first-generation sheet \(g_1\). They are actual continuations of the normalized initial inverse germ. In fact \(\phi\) is holomorphic throughout the connected basin \(B\), its derivative has a discrete zero set there, and a path from zero to a regular point arbitrarily close to \(12\) can avoid that zero set. Continuing the inverse along the image of this path reaches one of the two inverse germs, and a small loop around \(w_c\) reaches the other.

Any sheet taking the value \(12\) must do so at \(w_c\). To check this over an arbitrary finite continuation path, choose \(n\) large enough that multiplication by \(\lambda^n\) puts its entire projected path into the initial inverse disk about zero. The identity \(R^n(g(w))=g_0(\lambda^n w)\) holds for the initial germ and then along the path by analytic continuation, with its limiting value at an endpoint of a ramified branch. Its right side lies in \(B\). Thus the values of \(g\) stay in the attracting basin, and the continuous value path starts at zero, so its image lies in \(B\). Applying \(\phi\) and its functional equation gives \(\phi(g(w))=w\) along the path and at that endpoint. Therefore the first occurrence of type \(12\) is a stem of generation two.

## Source and distinction

The first paragraph of §6 explicitly asks whether the delayed-stem phenomenon can occur in degree three. Example 2.6 uses a positive multiplier and a monotone polynomial with a critical point of even derivative multiplicity. This cubic instead uses a negative multiplier and a fold that sends \(1\) and \(s\) back to the same contracting region with strictly different images. The fold places \(s\) on the other branch over \(w_*\), which gives both the first-generation exclusion and the explicit predecessor for generation two. The source's lower-degree examples exhibit first-generation stems and direct critical orbit collisions, neither of which is used for the distant critical point here. Focused source and successor checks on the author's title, delayed stems and complex-dynamical critical orbit relations found no explicit same-contract cubic. Finite delay \(k=2\) answers the impossibility question without prescribing every later generation.

[Meng, arXiv:2611.12213v1 §6, p. 31](https://arxiv.org/pdf/2611.12213v1#page=31). [Definitions 2.1–2.3, pp. 4–5](https://arxiv.org/pdf/2611.12213v1#page=4). [Example 2.6, pp. 13–15](https://arxiv.org/pdf/2611.12213v1#page=13).
