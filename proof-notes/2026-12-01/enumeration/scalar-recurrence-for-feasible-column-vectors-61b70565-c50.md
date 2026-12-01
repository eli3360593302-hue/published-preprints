# Scalar recurrence for feasible column vectors

[Research question card](../../../problems/enumeration/scalar-recurrence-for-feasible-column-vectors-61b70565-c50.md)

## Original problem

Give a recurrence for |T(m)|, the number of feasible six-label column vectors of length m. Original states no recurrence known after m=1–7 counts.

Feasible here means avoids precisely the consecutively printed pairs and triples; same alphabet and column order as original. This is not fixed-height optimization or unweighted stone columns.

[§3, printed p13, immediately after definition and examples of T(m), prose after Figure 14 and before Definition 3.1.](https://arxiv.org/html/2502.00134v1#S3)

## Result

For all $m\ge0$, with the empty vector included at $m=0$, the number $t_m=|T(m)|$ has generating function

$$
T(z)=
\frac{1+z-4z^2-2z^4+z^5}
     {1-5z+3z^2+2z^3+3z^4+2z^5-z^6}.
$$

Equivalently $t_0,\ldots,t_5=1,6,23,95,389,1595$ and for every $m\ge6$

$$
t_m=5t_{m-1}-3t_{m-2}-2t_{m-3}-3t_{m-4}-2t_{m-5}+t_{m-6}.
$$

The order six is minimal among eventual constant-coefficient linear recurrences.

## Proof and verification

**Scope.** For all \(m\ge0\), with the empty vector included at \(m=0\), the number \(t_m=|T(m)|\) has generating function
\[
T(z)=
\frac{1+z-4z^2-2z^4+z^5}
     {1-5z+3z^2+2z^3+3z^4+2z^5-z^6}.
\]
Equivalently \(t_0,\ldots,t_5=1,6,23,95,389,1595\) and for every \(m\ge6\)
\[
t_m=5t_{m-1}-3t_{m-2}-2t_{m-3}-3t_{m-4}-2t_{m-5}+t_{m-6}.
\]
The order six is minimal among eventual constant-coefficient linear recurrences.

## Six-state construction

Write \(A,B,C,D,E,F\) for the original letters \(\alpha_2,\alpha_{11},\alpha_{10},\alpha_{02},\alpha_{01},\alpha_{00}\), respectively. The printed allowed followers subject to the pair restriction alone are
\[
A:ABD,\quad B:ABDE,\quad C:DE,\quad
D:ABCDEF,\quad E:BCDEF,\quad F:DEF.
\]
The four forbidden triples say that an \(E\) immediately preceded by \(B\) or \(C\) cannot be followed by \(B\) or \(C\). Every other triple is subject only to the pair restrictions. Therefore it suffices initially to store the final letter, distinguishing this restricted form of \(E\). The restricted form of \(E\) and the final letter \(F\) have the same allowed continuations: the letters \(D,E,F\), and upon appending \(E\), it is unrestricted. Combine these two states into \(Y\). Using the state order \(A,B,C,D,E,Y\), the successors are
\[
\begin{array}{c|c}
\text{state}&\text{successor states}\\\hline
A&A,B,D\\
B&A,B,D,Y\\
C&D,Y\\
D&A,B,C,D,E,Y\\
E&B,C,D,E,Y\\
Y&D,E,Y
\end{array}
\]
Every row has one distinct letter per listed successor. In the rows \(B,C\) the successor \(Y\) means actual letter \(E\); in all other rows \(Y\) means actual letter \(F\). After the first letter all six states occur once; the first-letter state \(Y\) is the letter \(F\). This checks both that the row counts are unweighted and that every valid word contributes exactly once.

Write \(M_{ij}=1\) for a listed edge and zero otherwise. With \(\mathbf1\) the all-ones column, the six continuation series form \(U=\mathbf1+zMU\), solved uniquely as formal series with constant term \(\mathbf1\). Then \(T=1+z\mathbf1^\top U\).

## Exact algebra and replay

Put \(Q=1-5z+3z^2+2z^3+3z^4+2z^5-z^6\). In the state order above the following explicit entries give a polynomial vector \(p\).
\[
\begin{array}{c|l}
A&1-2z+z^2-2z^3+z^4\\
B&1-z-z^2-z^4\\
C&1-3z+2z^2+z^4\\
D&1+z-4z^2-2z^4+z^5\\
E&1-2z^2-z^3\\
Y&1-2z+2z^2-2z^3
\end{array}
\]
Row substitution gives \((I-zM)p=Q\mathbf1\), hence \(U=p/Q\). Adding \(Q+z\mathbf1^\top p\) gives the numerator in the statement. To check minimality, reduce the numerator and denominator modulo \(2\). They become \(1+z+z^5\) and \(1+z+z^2+z^4+z^6\). The latter minus \(z\) times the former is \(1+z^4\), and the former modulo \(1+z^4\) is \(1\). The reductions are coprime and both degrees are preserved, so the original polynomials have no nonconstant common factor. Any eventual scalar recurrence of order \(r\) would express \(T\) with denominator of degree at most \(r\), proving \(r\ge6\).

The seven table values match exactly, and the next two are \(109872,450410\). The companion lee_liu_column_recurrence_check.py checks the six polynomial identities, all printed initial values, uniform prefix extension against the literal lists through \(m=7\), and separate pair-memory counts versus the scalar recurrence through \(m=45\).

## Prior scope

The authors define the exact label language and state that they lack a count recurrence. Generic finite-automaton or cluster-method enumeration applies to finite forbidden consecutive factors. It does not by itself specify the six-state quotient or scalar recurrence for this column language. The fixed-height optimization of TrureTuring LeeLiuThreeRowIntegerDomination and Fang's height-five Hexagon preprint have different outputs and do not enumerate this varying-height language. Bounded exact-source and semantic GitHub Left to Solve, TrureTuring, OEIS, Davis and broader web checks found no matching scalar recurrence; the guessed direct Left to Solve slug was unavailable. [Exact primary gap](https://arxiv.org/html/2502.00134v1#S3) · [Hexagon fixed-height five](https://hexagonmath.org/2611.01344v1) · [TrureTuring fixed-height three](https://the-omega-institute.github.io/trureturing-mdbook/Blueprint/D5/S3/Combinatorics/Graph/Domination/LeeLiuThreeRowIntegerDomination.html).
