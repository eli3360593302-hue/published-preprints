# WNT 024:18, subquestion 1. An early maximal non-coprime window for odd thin moduli

[Research question card](../../../problems/arithmetic/wnt-024-18-subquestion-1-an-early-maximal-non-coprime-window-for-odd-thin-moduli-0dffc070-396.md)

## Original problem

Let L(n) be the maximal count of consecutive integers each individually having a nontrivial common factor with n>1. For squarefree thin n with k=omega(n) odd and k less than the least prime divisor, L(n)=k. The source uses centered additive permutations to put the first positive witness for k=3 before n/3, and asks in subquestion 1 to compute an improved bound for odd k.

All squarefree n>1 with positive odd k and all prime divisors exceeding k. Positive witness means a length-k interval of non-coprimes in the first period, with its smallest member positive. Report center and first member separately; k=1 is a boundary.

[https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=6](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=6)

## Result

For $k\ge3$, every $C(a)$ is nonzero modulo $n$, since a nonzero offset has magnitude at most $j<p_i$. The set $\mathcal C$ is closed under negation, by replacing $a$ with $-a$. If $h$ is the least positive center, $h$ thus equals the minimum circular distance of $\mathcal C$ from zero, measured in integer units. Also $h\ge j+2$. Indeed if $1\le h\le j+1$ then the witness interval contains 1. In particular $s(n)=h-j$.

## Proof and verification

**Scope.** 原第 1 子问的全部模数。Let \(n>1\) be squarefree, \(\omega(n)=k=2j+1\), and every prime dividing \(n\) exceed \(k\). Write \(s(n)\) for the least positive first member of a longest consecutive run of integers each non-coprime to \(n\). For \(k=1\), \(s(n)=n\). For \(k=3\) and for all \(k\ge5\) odd, respectively, the following bounds hold:
\[
\begin{array}{rl}
s(n)+j & < n/3 \qquad(k=3),\\
s(n)+j & < \dfrac{n}{3}\left(1-\dfrac1{k^2}\right)
\qquad(k\ge5\text{ odd}).
\end{array}
\]
At \(k=5,7\) one can replace the respective right hand side by \(n/4\). The proof gives first-member bounds by subtracting \(j\) from each center bound.

The question and the \(k=3\) example are [Gerhard Paseman, Western Number Theory 2024, 024:18 subquestion 1, PDF p. 6](https://westcoastnumbertheory.org/wp-content/uploads/2025/12/problems-2024-w_cover.pdf#page=6). The length fact \(L(n)=k\) in the thin setting appears in that source and in [Paseman's related 2019 MathOverflow answer](https://mathoverflow.net/questions/320900/upper-bound-of-consecutive-integers-which-are-not-coprime-with-n/320914). [OEIS A128707](https://oeis.org/A128707) records the earlier coprime endpoint of the first maximal gap, one less than our \(s(n)\) when \(k\ge3\). [Donovan–Grannell](https://doi.org/10.26493/1855-3974.1098.ca0) study centered additive permutations as combinatorial objects. [The perfect difference matrix literature](https://arxiv.org/pdf/2510.20446#page=19) surveys a stronger combinatorial condition used in §4. These sources and the exact GitHub issue, PR, and Lean search did not supply the claimed all-odd position bounds. The printed even-\(k\) and arbitrary squarefree subquestion 2 is separate.

## 1. CRT description of the full set of possible centers

Let \(p_1,\dots,p_k\) be the distinct prime divisors of \(n\), and put \(I=\{-j,\ldots,j\}\). In a run of \(k+1\) consecutive integers a prime \(p_i>k\) can divide at most one member. Only \(k\) primes are available, so no such run is fully covered. For a run with \(k\) members, covering them requires a bijection between these primes and their offsets from the center. Hence the exact set of center residues modulo \(n\) is
\[
\mathcal C = \{C(a): a\text{ is a permutation of }I\},\qquad
C(a)\equiv -a_i\pmod{p_i}\quad(1\le i\le k).
\tag{1}
\]
The Chinese remainder theorem defines each \(C(a)\) and proves \(L(n)=k\). When \(k=1\), the positive witnesses are exactly the positive multiples of the prime \(n\).

For \(k\ge3\), every \(C(a)\) is nonzero modulo \(n\), since a nonzero offset has magnitude at most \(j<p_i\). The set \(\mathcal C\) is closed under negation, by replacing \(a\) with \(-a\). If \(h\) is the least positive center, \(h\) thus equals the minimum circular distance of \(\mathcal C\) from zero, measured in integer units. Also \(h\ge j+2\). Indeed if \(1\le h\le j+1\) then the witness interval contains 1. In particular \(s(n)=h-j\).

## 2. Three residues force a center below \(n/3\)

For a permutation \(a\) of \(I\), define \(b\) by
\[
b_i=\begin{cases}
a_i+j,&a_i\le0,\\
a_i-j-1,&a_i>0.
\end{cases}
\]
The two ranges are \(0,\ldots,j\) and \(-j,\ldots,-1\), so \(b\) permutes \(I\). The values \(a_i+b_i\) in the two cases are, respectively, \(-j,-j+2,\ldots,j\) and \(1-j,3-j,\ldots,j-1\). Thus \(a+b\) permutes \(I\). By (1), \(C(a+b)=C(a)+C(b)\) as residues modulo \(n\).

The three distinct circle points \(0,C(a),C(a+b)\) have pairwise differences, up to sign, \(C(a),C(b),C(a+b)\), all legal residues. One of the three successive clockwise gaps is at most \(n/3\). Its length is a positive residue in \(\mathcal C\). Since \(3\nmid n\) for every eligible \(k\ge3\), the bound is strict. This also recovers the form of the source's three-prime comparison.

## 3. A uniform improvement for every odd \(k\ge5\)

Set \(d=1/(3k^2)\) and \(r=1/3-d\). Suppose \(h/n>r\), so all normalized residues of (1) lie in \((r,1-r)\) when represented in \([0,1)\). In §2 every permutation \(a\) can be the initial one. For such a triple let \(x=C(a)/n\), \(y=C(b)/n\), with fractional representatives \(x,y\in(r,1-r)\) and \(\{x+y\}\in(r,1-r)\). In the case \(x+y<1\) this implies \(x<1-2r\). In the case \(x+y\ge1\) it implies \(x>2r\). Hence every witness fraction is within \(2d\) on the circle of \(1/3\) or \(2/3\).

Write \(E_i\) for the CRT projector which is \(1\bmod p_i\) and \(0\bmod p_l\) for \(l\ne i\), and set \(\beta_i=-E_i/n\bmod1\). Then \(C(a)/n=\sum_i a_i\beta_i\bmod1\). Choose any two coordinates, put the consecutive offsets \(0,1\) there, and compare this permutation with the one swapping those two offsets. The difference of their witness fractions is \(\pm(\beta_i-\beta_l)\). Both fractions are within \(2d\) of the grid \(\{0,1/3,2/3\}\), so every \(\beta_i-\beta_l\) is within \(4d\) of that grid. In particular we can write
\[
\beta_i=\beta_1+t_i/3+\epsilon_i\bmod1,\qquad
t_i\in\{0,1,2\},\qquad |\epsilon_i|\le4d.
\tag{2}
\]

For any such labels \(t_i\) there is a permutation \(a\) of \(I\) with \(\sum_i t_i a_i=0\bmod3\). To see this, partition the coordinates by label. If exactly one class has odd size, assign 0 to it and distribute whole opposite pairs \(\{-u,u\}\) among the remaining, even capacities. If all three classes have odd sizes, one class has size at least 3 because \(k\ge5\). Subtract that class's label from all the labels modulo 3. This preserves the target because \(\sum_i a_i=0\). Its new label is 0. Give this class \(0,2,-1\). Give each of the two other classes one of \(-2,1\), which have equal residue modulo 3. Their labels \(1,2\) then give weighted sum zero modulo 3. All unassigned offsets are again full opposite pairs and all remaining capacities even. This gives the permutation in either case.

For this choice of \(a\), the common \(\beta_1\) term and the grid part of (2) vanish modulo 1. Thus the distance of its witness fraction to zero is at most
\[
\left|\sum_i a_i\epsilon_i\right|\le4d\,j(j+1)
=(k^2-1)d=r,
\]
contrary to \(h/n>r\). This proves the weak bound \(h\le nr\). It is strict because the reduced denominator of \(r=(k^2-1)/(3k^2)\) has a prime factor dividing \(3k\), whereas \(n\) has no such prime factor. This yields the claimed position in the original window rather than merely a relation among unreduced CRT residues.

## 4. More points from exact integer difference matrices

If \(m\) integer vectors \(U_0,\ldots,U_{m-1}\) of length \(k\) have every pairwise difference a permutation of \(I\), use \(C\) of (1) as a linear map on arbitrary integer vectors. The \(m\) images \(C(U_i)\) are distinct and a minimum of their \(m\) circular gaps is at most \(n/m\). Each gap is a positive valid center residue since it is the residue of some pairwise difference. This gives \(s(n)+j\le n/m\) whenever the integer difference condition holds.

The following concrete matrices each have four rows. The three nonzero rows and their three pairwise differences are permutations of \(I\), as is directly checked.

| \(k\) | Nonzero rows (the other row is zero) |
| --- | --- |
| 5 | \((-2,-1,0,1,2),\ (-2,0,2,-1,1),\ (-1,-2,2,1,0)\) |
| 7 | \((-3,-2,-1,0,1,2,3),\ (-3,-1,1,3,-2,0,2),\ (-3,1,-2,2,-1,3,0)\) |

Their bounds are strict since \(n\) is odd. The interface requires each pairwise difference to be an integer permutation of the centered interval. Pairwise difference permutations only modulo \(k\) do not prove this hypothesis. The argument here gives explicit upper bounds and does not assert optimality. As an endpoint check, for the source's \(n=385\) the six CRT centers have positive representatives \(21,99,120,265,286,364\), with first member \(20\) as printed.
