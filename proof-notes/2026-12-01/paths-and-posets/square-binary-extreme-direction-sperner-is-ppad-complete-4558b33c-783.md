# Square binary extreme-direction Sperner is PPAD-complete

[Research question card](../../../problems/paths-and-posets/square-binary-extreme-direction-sperner-is-ppad-complete-4558b33c-783.md)

## Original problem

Let A be an $n \times n$ 0-1 matrix, and suppose that the facets of the polyhedron $P=\{x: A x \leq {\mathbf 1},\ x \leq {\mathbf 1}\}$ are coloured by $n$ colours such that a facet with extreme direction $-e_i$ does not get colour $i$, and every colour appears twice. Can we find in polynomial time a vertex that is incident to facets of every colour (a panchromatic vertex)?

As in the source; definitions in the surrounding section of the source.

[Open-problem page: Extreme direction Sperner for square 0-1 matrix (UnsolvedMath AMR-029-0035;](https://oldlemon.cs.elte.hu/egres/open/List_of_open_problems)

## Result

Square binary extreme-direction Sperner is PPAD-complete.

the EGRES square 0–1 problem with exactly two genuine facets per colour is PPAD-complete. Hardness already holds with at most three ones per row of the square binary matrix. The at-most-two case is in FP by Király–Pap, Proposition 3.3. Thus a polynomial-time algorithm for the original general problem would imply that all PPAD search problems have polynomial-time algorithms.

## Proof and verification

**Scope.** the EGRES square 0–1 problem with exactly two genuine facets per colour is PPAD-complete. Hardness already holds with at most three ones per row of the square binary matrix. The at-most-two case is in FP by Király–Pap, Proposition 3.3. Thus a polynomial-time algorithm for the original general problem would imply that all PPAD search problems have polynomial-time algorithms.

## Source and prior scope

The [EGRES Open square binary question](https://lemon.cs.elte.hu/egres/open/Colouring#Polychromatic_colouring) specifies \(P=\{x\in\mathbb R^n:Ax\le\mathbf1,\ x\le\mathbf1\}\), square binary A, n colours each used on two facets, and colour i forbidden on a facet containing recession direction \(-e_i\). It asks for a vertex incident to every colour. The reduction retains the original signed domain and all facet hypotheses.

[Király–Pap, Discrete Mathematics (2013), author report 2012-04](https://egres.elte.hu/tr/egres-12-04.pdf) gives PPAD membership in Proposition 2.2. Theorem 3.1 gives hardness for binary matrices with an unrestricted number of rows, including three ones per row. Theorem 4.2 uses exactly two facets per colour with rational coefficients. Each known hardness proof relaxes one of the simultaneously imposed restrictions. [Papadimitriou–Peng, §5.1 and Theorem 5.1](https://arxiv.org/pdf/2106.00718#page=10) gives hardness for directed goods with lower-clipped response \(\max(0,1-\sum_jx_j)\) on nonnegative inputs. [Kanellopoulos–Melissourgos, arXiv:2610.26772v1, §F.1](https://arxiv.org/html/2610.26772v1#A6.SS1) gives approximate results for that response. For EGRES, the reduction must realize the response through upper clipping on the signed domain, while providing two distinct genuine facets per colour. Exact-topic, structural, author, recent-preprint, GitHub and Lean searches found no published reduction paying these simultaneous conditions. The starting theorem below is [Deligkas–Fearnley–Hollender–Melissourgos, Pure-Circuit, Definition 1 and Theorem 2.1](https://repository.essex.ac.uk/33603/1/Pure-Circuit%20-%20Strong%20Inapproximability%20for%20PPAD.pdf#page=7).

## 1. Geometric realization of the gate equations

For each coordinate i, make row i have support \(\{i\}\cup D_i\), where \(D_i\) is a nonempty set of distinct indices other than i. The construction below gives distinct row supports. The two intended facets of colour i are this row and \(x_i=1\).

For any support J of the system, including a singleton, set \(x_j=1/|J|\) on J and \(x_j=-2\) off J. Its inequality is tight. A proper subset has sum below 1. A different support meeting the complement of J contributes at most 1 from J and at most −2 from its complement. Every other inequality is therefore strict. A small relative neighbourhood in the tight hyperplane shows that each such inequality gives a separate genuine facet. The origin is strictly feasible. The recession cone is exactly the negative orthant, since it is constrained by the coordinate inequalities, and every nonpositive vector satisfies all the binary-row recession inequalities. A facet of support J contains \(-e_\ell\) exactly when \(\ell\notin J\). The colour of each facet belongs to its support, as required.

In this instance a point x is feasible and incident to a facet of every colour exactly when, coordinatewise,
\[
 x_i=N((x_j)_{j\in D_i}),\qquad
 N(u_1,\dots,u_\ell)=\min(1,\,1-u_1-\dots-u_\ell).
 \tag{1}
\]
The inequalities of colour i are exactly the two upper bounds in the minimum. Incidence to at least one forces equality to the minimum. This includes signed coordinates.

## 2. Pure-Circuit, including every signed intermediate

For \(u\le1\), unary \(N(u)=\min(1,1-u)\) is in \([0,1]\) and \(C(u)=N(N(u))=\max(0,u)\). Also \(N(C(u))=N(u)\) for every \(u\le1\). These facts do not require a lower bound on u.

Compile the two types of Pure-Circuit gates as a network of unary and binary N gates, giving every intermediate occurrence a fresh variable. Each original signal is the final output of its designated gate. In the formal formula \(N(u,u)\) there are two separate input ports.
\[
\begin{array}{c|l|l}
\text{source gate}&\text{formula of basic gates}&\text{real function on }[0,1]\text{ inputs}\\
\hline
\operatorname{NOR}(u,v)\to w & w=C(N(u,v)) & w=\max(0,1-u-v)\\
\operatorname{PURIFY}(u)\to(v,w) &
 v=C(N(N(u),N(u))),\quad w=N(C(N(u,u))) &
 v=\max(0,2u-1),\quad w=\min(1,2u).
\end{array}
\]
Each original signal is produced by a unary final gate. Every binary gate takes its inputs from original signals or other unary outputs. Any signed intermediate is used only by unary N. These facts hold syntactically and therefore apply to cyclic networks.

For each input port wire \(e=(s\to t)\), insert fresh wire nodes \(a_e=N(x_s)\), \(b_e=N(a_e)\), and use \(b_e\) in place of that port at t. The supports are
\[
 \{a_e,s\},\qquad\{b_e,a_e\},\qquad
 \{t\}\cup\{b_e:e\text{ is an input port of }t\}.
\]
The first type has a formal-network label and a first wire label. The second has two wire labels. The third has a formal-network label and one or two second wire labels. Different types give different supports. Within each type indices or wire identifiers distinguish the supports. The ports in each row use distinct labels, even if the formal source signal was repeated. The resulting matrix is square, binary, and has at most three ones per row. The size is polynomial, with constant blow-up in the number of gate variables.

At any returned panchromatic vertex equation (1) holds everywhere. All unary gates produce values in \([0,1]\), using only the upper bound 1 on their input. Each wire has \(b_e=C(x_s)\). For binary gates the inputs came from unary outputs, hence wires carry the actual signals. For unary gates, \(N(C(x_s))=N(x_s)\) even when the source is negative. Therefore every original formal equation holds, and the table describes every original signal simultaneously.

## 3. Decode every panchromatic vertex

Decode signal 0 or 1 as the corresponding bit, with \(\perp\) for every strictly intermediate value. The NOR formula is 1 on two zero inputs and 0 whenever either input is 1, including if the other input decodes as garbage. The PURIFY formula copies every pure input to both outputs. If \(u\le1/2\) then v is 0, and if \(u\ge1/2\) then w is 1. At least one output is a pure bit in the whole interval. These are exactly Definition 1's obligations. The equality tests take polynomial time on the rational vertex coordinates, which have polynomial bit lengths by Cramer's rule.

The search reduction therefore proves PPAD-hardness for the exact original contract, even with three ones per row. Király–Pap Proposition 2.2 supplies the PPAD membership for all original inputs. Their Proposition 3.3 gives the polynomial at-most-two-ones boundary.

The same wiring construction also simulates the older lower-clipped directed-goods system by using \(t=C(N(u_1,\dots,u_\ell))\) at each source coordinate. This supplies a separate transfer of its hardness if the three-ones bound is dropped. In both transfers the separate rows, genuine facets, signed solutions and two occurrences per colour are checked by §§1–2.


The accompanying exact rational replay checks the signed-wire identities, both gate truth requirements, and a cyclic Pure-Circuit instance compiled to a 42×42 binary matrix. It verifies all 84 genuine facets against strict witnesses, computes a full-rank active facet matrix at a panchromatic point, and checks the decoded solution. The full proof is the all-input reduction in §§1–3.
