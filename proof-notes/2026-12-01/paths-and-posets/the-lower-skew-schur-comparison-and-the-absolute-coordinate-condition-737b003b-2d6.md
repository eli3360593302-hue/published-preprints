# The lower skew Schur comparison and the absolute-coordinate condition

[Research question card](../../../problems/paths-and-posets/the-lower-skew-schur-comparison-and-the-absolute-coordinate-condition-737b003b-2d6.md)

## Original problem

Determine whether the lower (skew) Schur analogue of Thm 1.6 holds in its full alcoved comparison for arbitrary pairs of partition caps. Fix the lower convention explicitly, including the ordinary lower Schur sum of Chan–Chen–Pak–Soskin and the paired two-cap analogue, and if appropriate clarify the geometric subdiagram variant.

Pairs (lambda,mu),(nu,rho) of length-n partitions with outer containing inner, and equal pair sums; compare to any integer pair in the unanchored difference-bound alcoved hull with its complementary pair, with all four legal partition pairs. Positivity means every Schur coefficient.

[Le–Nguyen arXiv:2608.13544v1 §1.4, Remark 1.7 (lower skew analogue of Theorem 1.6); comparison meaning §1.1 and §3.1](https://arxiv.org/html/2608.13544v1#S1.SS4)

## Result

For two independently lowered partition boundaries, Schur positivity fails under the full unanchored alcoved comparison. The counterexample uses four legal strictly nonempty skew caps. With the additional coordinatewise interval bounds, the comparison holds for every pair of legal caps, including the cited ordinary lower sum under the normalized ordinary comparison. For a sum over all intermediate geometric skew subdiagrams, the unanchored comparison holds. As a related source check, the literal unanchored Theorem 1.6 already fails for the shadow sum in the first nontrivial tail length. An anchored version of the shadow comparison holds by the same additional constraint.

## Proof and verification

Primary source: Tuong Le and Son Nguyen, [*Skew Hives, Skew Skeps, Skew Schur Log-Concavity*, arXiv:2608.13544v1](https://arxiv.org/html/2608.13544v1), §1.4 Remark 1.7, Theorem 1.6 and its proof in §4.2. The cited ordinary lower sum is [Chan–Chen–Pak–Soskin, arXiv:2606.06688v1, §3.4](https://arxiv.org/html/2606.06688v1#S3.SS4). The latter proves ordinary comparisons of its own section and does not define the two-cap lower skew sum. Le–Nguyen also leave the skew convention implicit. Thus the statements below specify the summation domains.

**Scope.** For two independently lowered partition boundaries, Schur positivity fails under the full unanchored alcoved comparison. The counterexample uses four legal strictly nonempty skew caps. With the additional coordinatewise interval bounds, the comparison holds for every pair of legal caps, including the cited ordinary lower sum under the normalized ordinary comparison. For a sum over all intermediate geometric skew subdiagrams, the unanchored comparison holds. As a related source check, the literal unanchored Theorem 1.6 already fails for the shadow sum in the first nontrivial tail length. An anchored version of the shadow comparison holds by the same additional constraint.

## 1. Exact comparison and lower definitions

Write $A=(\lambda,\mu)$ using two vectors of length $n$, with $\mu\subseteq\lambda$ componentwise. Let $B=(\nu,\rho), C,D$ also be legal caps and assume $T=A+B=C+D$. Let $P(A,B)$ consist of all integer vectors $u$ for which $u_i-u_j$ lies between $A_i-A_j$ and $B_i-B_j$ for all $i,j$. This is the alcoved hull from §1.1 and §3.1 of Le–Nguyen. Use $P^0(A,B)$ for the anchored version, adding $u_i$ between $A_i$ and $B_i$ for every $i$. Equivalently $(u,0)\in P((A,0),(B,0))$. In the HTML of Definition 3.1 the displayed upper bound repeats the minimum, whereas the definition as a hull and the proof of Lemma 4.2 specify the interval between the endpoint differences. The counterexamples below have identical endpoint differences, so they also satisfy the displayed comparison.

The paired analogue of taking the lower sum separately over each argument, as in the source's separate shadow sums, is
\[
F_{\downarrow\downarrow}(\lambda,\mu)
=\sum_{\substack{u\subseteq\lambda,\ v\subseteq\mu\\ v\subseteq u}}s_{u/v}.
\tag{1}
\]
At $\mu=0$ this agrees exactly with the ordinary lower Schur sum. A different lower sum takes the geometric skew subdiagrams contained between the old boundaries:
\[
F_{\downarrow\uparrow}(\lambda,\mu)
=\sum_{\mu\subseteq v\subseteq u\subseteq\lambda}s_{u/v}.
\tag{2}
\]
These are sums over partition pairs, so repeated equal symmetric functions each count with their own pair. The comparison in each case is $F(A)F(B)\leq_s F(C)F(D)$.

## 2. Strict counterexample in the full domain

The coefficient of $s_\varnothing$ in (1) counts the partitions $u=v\subseteq\mu$, since every nonempty skew shape is homogeneous of positive degree. Let
\[
 A=B=((3,3),(2,2)),\qquad
 C=((4,4),(3,3)),\qquad
 D=((2,2),(1,1)).
\]
In the four-coordinate cap vector, $C=A+\mathbf 1$ and $D=B-\mathbf 1$. All differences of coordinates are unchanged, equal pair sums hold, and all four caps have strictly nonempty skew shape with positive inner parts. For $(b,b)$ the number of contained partitions is $(b+1)(b+2)/2$, by counting $0\leq v_2\leq v_1\leq b$. Thus
\[
 [s_\varnothing]\big(F_{\downarrow\downarrow}(C)F_{\downarrow\downarrow}(D)
                    -F_{\downarrow\downarrow}(A)F_{\downarrow\downarrow}(B)\big)
 =10\cdot3-6^2=-6.
\]
This is a counterexample to the full unanchored analogue using the coordinatewise lower sums. If a bound on the number of parts is retained as in Theorem 1.6, it is admissible with $k=\ell=2$. The ordinary subdomain with the inner zero vector kept fixed is anchored automatically: differences involving any inner coordinate are bounds on absolute outer coordinates. The restriction to that ordinary subdomain thus avoids the counterexample and is covered by §3 below. If one separately compares ordinary lower sums under unanchored differences on the outer vector alone, $(2,2),(2,2)$ versus $(3,3),(1,1)$ has the same coefficient $-6$.

## 3. Anchored comparison for both lower sums

Assume $C,D\in P^0(A,B)$. Fix a target Schur index $\kappa$. We may choose a common dimension $N\geq\max(n,\ell(\kappa))$ by adjoining zero parts to the outer and inner caps. The anchor ensures that the comparison remains valid after inserting zeros. New cap rows contribute no extra lower choices. Apply Le–Nguyen's normalized skew-skep model (Theorem 2.18) on $\Delta_{2N}$. Its two incoming axes have step differences interleaving the two outer partitions and the two inner partitions, respectively. Its diagonal fixes $\kappa$.

Fix all even-index vertices, meaning vertices $(i,j)$ with $i+j$ even, at values $g^+$. One can discard even arrays with incompatible diagonal. By the source's proof of Theorem 3.12, the residual skep inequalities on the odd vertex entries $z$ are fixed difference inequalities $z_p-z_q\leq b_{pq}$. This only uses the skep inequalities and fixed output and even array. Even entries along both axes fix the pair sum $S=(\alpha,\beta)$ of the selected two boundary pairs; $S$ may depend on $g^+$ and need not equal the cap sum $T$.

For $1\leq i\leq 2N$, let $x_i=z_{j(i)}-\pi_i$ be the step difference belonging to the first selected pair, where $\pi$ is the vector of preceding even-axis entries in the displayed definition of $\pi$ in §3.2. The other member's entries are $S_i-x_i$. For arbitrary first cap $u$ the second cap is $T-u$. If coordinate $i$ has an upper cap in the relevant summation, the two bounds on the selected pair give
\[
   S_i-T_i\leq x_i-u_i\leq0.
\tag{3}
\]
For a lower cap (inner coordinates in (2)), they give
\[
   0\leq x_i-u_i\leq S_i-T_i.
\tag{4}
\]
A reversed interval just makes the fiber empty. Every such restriction is a difference constraint on $z$ and $u$, because $\pi$ is fixed.

One must still require both actual boundary pairs to be partitions with nonnegative entries and valid containment. Their row weak decrease and containment are differences between two $x_i$, with constants that may involve $S_i$. To impose nonnegativity introduce one anchor $t$ and require $t\leq x_i\leq S_i+t$. At $t=0$ these are exactly nonnegativity of $x_i$ and $S_i-x_i$. The resulting set of $(u,t,z)$ is $L$-convex, since all its conditions are difference bounds and hence persist under translating all variables together. No validity condition on the *formal* caps is needed away from the four queried vectors.

For clarity, one can make all marginal fibers finite. For this fixed $g^+$ the sets of normalized actual skeps at $(u,t)=(A,0),(B,0),(C,0),(D,0)$ are finite: there are finitely many legal pairs of selected partitions and, by Theorem 2.18, finitely many normalized skeps for each with output $\kappa$. Choose an integer $M$ bounding the absolute value of every odd entry of those finite sets; take $M=0$ if all four are empty. Adjoin $-M\leq z_j-t\leq M$ for each odd entry. This preserves $L$-convexity, leaves all four required fibers unchanged, and gives finite fibers at every projection argument.

Let $H(u,t)$ be the cardinality of the remaining fiber. By Le–Nguyen Theorem 3.8 (Speyer's marginal theorem) $H$ is $L$-log-concave. The two anchored complement caps meet the equal-sum and difference-bound hypotheses for projecting to $(u,t)$. Consequently
\[
 H(A,0)H(B,0)\leq H(C,0)H(D,0).
\tag{5}
\]
The boundary-exchange map of Le–Nguyen Theorem 2.23 preserves $g^+$ and swaps the actual selected skew pairs, and hence exchanges the cap feasibility tests. This gives $H(A,0)=H(B,0)$ and $H(C,0)=H(D,0)$ for these unchanged fibers. Now take the square root in (5). Finally sum the inequality over even arrays $g^+$. Only finitely many arrays occur for these four fibers, and Theorem 2.18 identifies the resulting totals with the respective Schur coefficients. This proves the anchored inequality for (1) and (2) for every $\kappa$. Taking the inner caps zero in (1) proves the claimed ordinary result.

The same proof applies to the original shadow sums with the anchor in cap space. For the fixed top $\ell$ row entries use the difference equality $x_i-u_i=0$, requiring $S_i=T_i$ in those top coordinates, and omit the cap condition in the freely extended tail. If extra zero rows are needed to address $\kappa$, beyond the shadow length $k$ impose $x_i=0=S_i-x_i$ by difference bounds relative to $t$ at $t=0$. The validity constraints on all rows, the finite truncation, and the exact exchange are unchanged.

## 4. Full unanchored comparison for geometric subdiagrams

Simultaneously adding an integer $c$ to every outer and inner part of a cap preserves (2), whenever both the original and transformed cap are legal. Translation of each selected pair by $c$ gives a bijection of the partitions in (2), because the translated inner cap is still nonnegative. Every translated skew diagram is the same diagram shifted horizontally, so the weight is unchanged.

For arbitrary $C,D\in P(A,B)$ put $d_i=A_i-B_i$ and $r_i=C_i-B_i$. For $d_i\leq d_j$ the difference bounds give $0\leq r_j-r_i\leq d_j-d_i$. Hence there is a nondecreasing integer-valued, 1-Lipschitz function on the finitely specified integer levels $d_i$ with values $r_i$. Extend it to level $0$: interpolate in each integer gap with increments $0$ or $1$, and use constant continuation outside the interval of specified levels. With $c=-r(0)$ we have $r_i+c$ between $0$ and $d_i$. Thus $C'=C+c\mathbf 1$ satisfies the new absolute bounds. Its complementary vector $D'=D-c\mathbf 1$ does too. Their difference bounds and sum are unchanged, so both are in $P^0(A,B)$. Each is legal, since translating both boundaries preserves their weak decrease and containment, and the new absolute bounds ensure nonnegative coordinates. The anchored result for $C',D'$ returns to the desired comparison for $C,D$ by translation invariance. This establishes the full geometric-subdiagram lower comparison.

## 5. Literal source shadow theorem, and the same missing condition

This is a related result on the exact formula in §1.4. At $\ell=1,k=2$, consider the legal one-row nominal caps
\[
 A=B=((3),(2)),\qquad C=((4),(3)),\qquad D=((2),(1)).
\]
Their two-coordinate differences are all $1$ and their sums agree. For top parts $(a,b)$ here, $a=b+1$. The shadow sum runs over legal $(a,i)/(b,j)$ with $0\leq i\leq a$, $0\leq j\leq b$, $j\leq i$. All terms have degree $1+i-j\geq1$. The degree-one terms are exactly the $b+1$ pairs $i=j$, each of value $s_{(1)}$. Therefore the degree-two homogeneous part of the difference in Theorem 1.6, under the literal comparison in the $2\ell$ top-part coordinates used in §4.2, is
\[
 (4\cdot2-3^2)s_{(1)}^2=-s_{(2)}-s_{(1,1)}.
\]
The unanchored marginal in §4.2 cannot enforce the absolute nonnegativity of the freely extended boundary rows. If the source hull is instead formed after appending actual fixed zero parts to the nominal caps, the examples do not satisfy that extra anchor and the positive shadow statement follows from §3. The lower counterexample in §2 and the distinctions in §§3–4 each concern its specified summation rule.

## 6. Sources, reuse and limits

- For the counterexamples the finite counts and Schur gradings above are direct.
- For the positive results the precise reusable port is Le–Nguyen, Theorems 2.18, 2.23, 3.8 and proof of 3.12. The original fixed-even cells retain the actual coordinatewise pair sum. Replacing exact boundaries by bounds relative to a variable cap gives (3) and (4), so one can count the hidden shapes by the original marginal theorem. An auxiliary fixed projection coordinate accounts for absolute legality. The translation argument is available only for the geometric subdiagram sum.
- The arXiv versions and author/publisher records checked show no exact prior answer to this lower analogue. GitHub issue/PR and Lean searches yielded no exact answer. The previously related Chan–Chen–Pak–Soskin §3.4 has the ordinary lower sum and its own earlier comparisons. The automated Pith summary is a different parameter description without an exact proof. The production and V4 queries supplied no same-contract theorem. These checks concern sources located so far.
