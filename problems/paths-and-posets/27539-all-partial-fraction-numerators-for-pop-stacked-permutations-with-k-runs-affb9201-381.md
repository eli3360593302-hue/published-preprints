# 27539 — All partial-fraction numerators for pop-stacked permutations with k runs

**Independently checked answer**

## Original problem

For all k≥1 give the general partial fraction expansion for P_k(z), the ordinary generating function of nonempty pop-stacked permutations with exactly k runs. Specifically settle original eq.(4) with polynomial part −1, dominant 1/(1−kz), and explicit N_{k,j}(z) at all poles (1−(k−j)z)^{j+1}, 1≤j<k, including the observed degree bounds in z and in k for fixed j. If experimental assertions fail, give exact original-scope mismatch and state the correct range.

Original scanline language both scattered orders for every neighboring letter over [k], nonempty; include k=1. Distinct pole values 1/(k−j); polynomial degree in k is a family statement for fixed j over k≥j+1. A determinant or generic DFA inverse without actual coefficient/pole/dependence payments is only partial.

[Asinowski–Banderier–Hackl, Flip-sort and combinatorial aspects of pop-stack sorting, DMTCS 22:2, §2.2 printed p.11, equation (4) and following request for the general N_{k,j}. arXiv:2003.04912 parallel. Proposition 4 gives original scanline language.](https://dmtcs.episciences.org/7411/pdf#page=11)

## Result

A scanline word is nonempty, uses every letter of [k], and on each neighboring pair it contains both ordered scattered pairs. The source gives the bijection with the requested permutations. For s≥1, for a permutation $\pi$ of [s], form $S_i=\{\pi_1,\dots,\pi_i\}$. Put

$$
a_i(\pi)=\#\{u\in S_i:\ \text{no path-neighbor of }u\text{ in }S_i\text{ appears later than }u\text{ in }\pi\}.
$$

Here path-neighbors differ by one. Form a finite rational function

$$
K_s(z)=(-1)^{s-1}\sum_{\pi\in\mathfrak S_s}
       \frac{z^s}{\prod_{i=1}^s(1-a_i(\pi)z)}.
$$

For integer $1\le a\le \lceil s/2\rceil$, write $K_s$'s polar part at $z=1/a$ as $\sum_{r\ge1}c_{s,a,r}/(1-az)^r$. Equivalently each summand with $a$ of multiplicity $M$ contributes to $c_{s,a,r}$ the coefficient of $u^{M-r}$ in

$$
(-1)^{s-1}\frac{((1-u)/a)^s}{\prod_{i:a_i\ne a}(1-(a_i/a)(1-u))},
$$

and a summand with $M<r$ contributes zero. Define

$$
h_{s,a}(t)=\sum_{r\ge1}c_{s,a,r}\sum_{\ell=0}^{r-1}
       \binom{r-1}{\ell}\frac{(at)^\ell}{\ell!}\quad(a\ge1),
 \qquad h_{s,0}(t)=-2^{s-1}.
$$

In particular $h_{1,1}=1$. For $0\le j\le k$ let

$$
H_{k,j}(t)=[x^ky^j]\left(1-\sum_{s\ge1}x^s
             \sum_{a=0}^{\lceil s/2\rceil}h_{s,a}(t)y^{s-a}\right)^{-1}.
 \tag{1}
$$

The answer for $1\le j<k$ is

$$
\boxed{N_{k,j}(z)=
        \sum_{d=0}^j d!\,[t^d]H_{k,j}(t)\,z^d(1-(k-j)z)^{j-d}.} \tag{2}
$$

Every coefficient of interest has a finite prescription in (1). In fact only $s\le 2j+1$, plus singleton neutral pieces, are used for fixed j at all k. A formula featuring that cutoff without coefficient extraction in $x$ is as follows. Sum over ordered sequences $(s_1,a_1),\ldots,(s_r,a_r)$ with $s_i\ge2$ and $0\le a_i\le\lceil s_i/2\rceil$, with $D_0=\sum_i(s_i-a_i)\le j$. Write $S=\sum_i s_i$, $b=j-D_0$ and $I=k-S$. Each sequence contributes

$$
(-1)^b \binom{I+r}{r}\binom I b \prod_{i=1}^r h_{s_i,a_i}(t)
 \tag{3}
$$

when $I\ge b$, and contributes zero otherwise. The empty ordered sequence is included. This is a general local formula of bounded defect, given directly by permutations of bounded path pieces and derivatives of specified rational functions. It needs neither enumeration in n nor interpolation in k.

Every integer k≥1 and every 1≤j<k in Asinowski–Banderier–Hackl's equation (4), with exact numerator, pole order, bidegree in the stable range and the sharp threshold for a single polynomial in k. The first displayed sample and the unqualified polynomial-in-k assertion are false. The three common-numerator properties on the next page also follow, with the third valid for k≥2.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
