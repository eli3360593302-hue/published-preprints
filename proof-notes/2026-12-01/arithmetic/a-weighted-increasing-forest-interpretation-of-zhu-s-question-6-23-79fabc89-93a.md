# A weighted increasing-forest interpretation of Zhu’s Question 6.23

[Research question card](../../../problems/arithmetic/a-weighted-increasing-forest-interpretation-of-zhu-s-question-6-23-79fabc89-93a.md)

## Original problem

For every positive integer r, i=0,...,r and j=0,1, give a combinatorial interpretation of the exact array n!/k! t^n^i(1+f)^j f^k, its row polynomial A_n^(i,j)(q), and its column-zero polynomial T_n^(i,j)(x), including the two distinguishable weight variables and n=0.

The source uses the unique formal f in (6.144), equivalently f(0)=0 and f'=(1+xf)^r(1+f) by (6.147). k ranges from 0 to n.

[https://arxiv.org/html/2202.03793v2#Thmquestion6.23](https://arxiv.org/html/2202.03793v2#Thmquestion6.23)

The mathematical answer has been independently checked. Its relation to prior work remains under review.

## Result

Answers all three requests in Zhu’s Question 6.23 for every $r\ge1$, $0\le i\le r$, $j\in\{0,1\}$, and $n\ge0$. The array interpretation retains the full column index $k$ and each coefficient of $x$.

Ding–Mu–Zhu 2026 full paper inaccessible; exact full overlap of three models remains to be ruled out

## Proof and verification

**Scope.** Answers all three requests in Zhu’s Question 6.23 for every \(r\ge1\), \(0\le i\le r\), \(j\in\{0,1\}\), and \(n\ge0\). The array interpretation retains the full column index \(k\) and each coefficient of \(x\).

## 1. Exact target

In Bao-Xuan Zhu, *Coefficientwise Hankel-total positivity of the row-generating polynomials for the output matrices of certain production matrices*, Adv. Math. 444 (2024), 109695, [arXiv:2202.03793v2, §6.4, (6.144), (6.147), Proposition 6.22 and Question 6.23](https://arxiv.org/html/2202.03793v2#S6.Thmthm23), the three objects are
\[
B_{n,k}^{(i,j)}(x)=\frac{n!}{k!}[t^n]\,(1+xf(t))^i(1+f(t))^j f(t)^k,\qquad
A_n^{(i,j)}(q)=\sum_k B_{n,k}^{(i,j)}(x)q^k,\qquad
T_n^{(i,j)}(x)=B_{n,0}^{(i,j)}(x).
\]
Here \(f(0)=0\), and (6.147), evaluated at \(f(t)\), gives the equivalent formal initial value problem
\[
f'(t)=(1+xf(t))^r(1+f(t)).
\tag{1}
\]
Indeed \(\bar f'(f(t))f'(t)=1\). The right side of (1) and the zero initial condition determine \(f\) coefficient by coefficient over \(\mathbb Q[x]\); this formulation includes \(x=0\) and \(x=1\).

## 2. One forest class gives all three interpretations

Build a forest on \([n]\) with edges directed away from roots and labels increasing along every edge. Each labeled vertex has \(r+1\) distinct child slots, one unmarked slot numbered \(0\) and \(r\) marked slots numbered \(1,\ldots,r\). Each slot is empty or holds the root of one subtree. In addition there is a fixed boundary with \(i\) numbered marked slots and \(j\) numbered unmarked slots, distinguished from the slots at labeled vertices. Each boundary slot is empty or holds the root of one tree. Every component whose root occupies no boundary slot is called free. The free components form an unordered set. The boundary carries no label, occupies no place in \([n]\), and is never counted as a component.

Write \(M\) for the number of occupied marked slots, including the marked boundary slots. A placement of a child or component root in such a slot contributes \(x\) once. Write \(K\) for the number of free components. Then:

- \(B_{n,k}^{(i,j)}(x)\) enumerates these forests with exactly \(k\) free components, with weight \(x^M\).
- \(A_n^{(i,j)}(q)\) enumerates the entire class with weight \(x^M q^K\).
- \(T_n^{(i,j)}(x)\) enumerates the same class with every component at the boundary, with weight \(x^M\).

For instance, on \([1]\) the unique vertex can start a free tree, use one of the \(i\) marked boundary slots, or use one of the \(j\) unmarked boundary slots. The row polynomial is \(q+ix+j\). On \([0]\) the empty forest has weight \(1\) and \(K=0\); \(K>n\) is impossible since every free component is nonempty. If \(i=j=0\), the column \(k=0\) therefore has only the empty forest.

## 3. Proof of the enumerators

Let \(Y(t)\) be the EGF for a single nonempty tree with the vertex slot rule above but no boundary, weighted by \(x\) for each occupied marked child slot. The root has the smallest label. Given its label, distribute the remaining labels among the \(r+1\) distinguished slots, using their inherited orders within the subtrees. The unmarked slot contributes \(1+Y\) and each marked slot contributes \(1+xY\). For a tree on \([n+1]\), the label of the root is fixed to \(1\), so the multinomial split of the remaining \(n\) labels proves \(Y'=(1+Y)(1+xY)^r\). Since \(Y(0)=0\), (1) gives \(Y=f\).

Apply the same labelled product for the boundary. Each of its \(i\) marked and \(j\) unmarked slots contributes \(1+xf\) and \(1+f\), respectively. Finally, an ordered list of \(k\) nonempty free trees contributes \(f^k\). Its relabelled forest has \(k!\) different orders because the free trees have disjoint nonempty label sets. Thus the unordered set contributes \(f^k/k!\): this divisor acts only on free trees, never on the individually distinguished boundary slots. Including the weight \(q\) per free tree gives the single mixed EGF
\[
\sum_{n,k}\frac{t^n}{n!}q^k\!\sum_{\substack{F\text{ on }[n]\\K(F)=k}}\!x^{M(F)}
=(1+xf)^i(1+f)^j e^{qf}.
\]
Taking the coefficient of \(q^k\), keeping the full expression, and setting \(q=0\) give exactly the three formulas in §1.

## 4. Direct recursion from inserting and deleting the largest label

Let \(G_{n,k,a}\) count forests with \(K=k\) and \(M=a\); out-of-range indices have count zero. There are \(rn+i-a\) vacant marked slots. Exactly \(n-k\) vertices occupy a slot: all nonroot vertices and all boundary component roots. Hence the occupied unmarked slots number \(n-k-a\) and the vacant unmarked slots number \(n+j-(n-k-a)=j+k+a\). A new largest label can occupy any vacant slot or start the singleton free component. These operations are inverted by deleting the largest label, which has no children. In the three cases the pre-insertion statistics are respectively \((k,a-1)\), \((k,a)\), or \((k-1,a)\). Thus
\[
G_{n+1,k,a}=(rn+i-a+1)G_{n,k,a-1}+(j+k+a)G_{n,k,a}+G_{n,k-1,a}.
\tag{2}
\]
Equivalently, if \(G_{n,k}(x)=\sum_a G_{n,k,a}x^a\), then
\[
G_{n+1,k}=(j+k+(rn+i)x)G_{n,k}+x(1-x)\partial_x G_{n,k}+G_{n,k-1},\qquad
G_{0,k}=\delta_{k0}.
\]
For example \(G_{2,0}=(ix+j)(ix+j+rx)+(1-x)ix\), while \(G_{2,1}=(2i+r)x+2j+1\) and \(G_{2,2}=1\). The signed derivative form of the recurrence comes from the two nonnegative available-slot counts, not from signed weights.

The included pure-Python replay checks 504 entire coefficient polynomials for \(1\le r\le3\) and \(0\le k\le n\le6\), including all admissible \(i,j\) in that sample. It computes the array once by divided-power multiplication and (1), and once by the integer transitions (2).

## 5. Relation to prior models

For \(i=r,j=1,k=0\), the boundary may itself be regarded as an extra smallest labeled root. That recovers the usual \((r+1)\)-ary increasing tree model for \(A_{n+1}^{(r)}(x)\) from (1). The ordinary higher Eulerian model and ordered forests of uniformly branching trees are prior [Barbero–Salas–Villaseñor, arXiv:1307.5624v3, §§2–4](https://arxiv.org/html/1307.5624v3#S3). The general root-decomposition differential equation for weighted outdegree varieties is prior [Bergeron–Flajolet–Salvy, *Varieties of increasing trees*, Theorem 1](https://algo.inria.fr/flajolet/Publications/BeFlSa92.pdf). The interpretation here takes the exact source's mixed collection of boundary slots and also allows unordered free components, with the complete \(i,j,k,x,q\) statistics in one object. It does not require any new claim about the classical tree species or positivity from Proposition 6.22.

The title/DOI of [Ding–Mu–Zhu (2026)](https://doi.org/10.1016/j.aam.2026.103077) is related. Its publisher-accessible abstract addresses generalized Eulerian numbers from order parameters and rows of that triangle. No full-article access was available for this search, so possible overlap beyond those displayed results remains a source-coverage limitation.
