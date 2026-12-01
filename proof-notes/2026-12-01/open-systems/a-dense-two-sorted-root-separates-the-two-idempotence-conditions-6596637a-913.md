# A dense two-sorted root separates the two idempotence conditions

[Research question card](../../../problems/open-systems/a-dense-two-sorted-root-separates-the-two-idempotence-conditions-6596637a-913.md)

## Original problem

Do there exist ordinary categories A and E, a dense functor j:A→E (meaning that the nerve E→[A^op,Set], e↦E(j−,e), is fully faithful), and a j-relative monad T=(t,η,†), where t:A→E, η_a:ja→ta, and each f:ja→tb has an extension f†:ta→tb satisfying f†η_a=f, (η_a)†=1_ta, and (g†f)†=g†f†, such that T is idempotent—its extension operator †:E(j,t)→E(t,t) is invertible—but is not algebraically idempotent, namely, there is a T-algebra (e,⋉) whose extension operator ⋉:E(j,e)→E(t,e) is not invertible?

[Remark 2.10](https://arxiv.org/abs/2508.17794)

## Result

, [Idempotence for relative monads, arXiv:2508.17794v2](https://arxiv.org/html/2508.17794v2#S2), Remark 2.10. There exists an idempotent but not algebraically idempotent relative monad on a fully faithful dense root. Both categories can be small.

## Proof and verification

**Scope.** [Idempotence for relative monads, arXiv:2508.17794v2](https://arxiv.org/html/2508.17794v2#S2), Remark 2.10. There exists an idempotent but not algebraically idempotent relative monad on a fully faithful dense root. Both categories can be small.

Take $\mathscr A$ to be the discrete category with objects $0,1$ and $\mathscr E=\mathrm{FinSet}\times\mathrm{FinSet}$, using a small skeleton if desired. Put $J0=(1,\varnothing)$ and $J1=(\varnothing,1)$, with $1$ a singleton. The nerve sends $(X,Y)$ to the pair $(X,Y)$ under the natural identifications $\mathscr E(J0,(X,Y))=X$, $\mathscr E(J1,(X,Y))=Y$, and sends morphisms to their two component functions. Since the indexing category is discrete, maps of nerves are arbitrary pairs of functions, so this nerve is fully faithful. Also $J$ itself is fully faithful.

Let $T0=(1,1)$, $T1=J1$, with units the evident inclusion $J0\to T0$ and $\eta_1=\mathrm{id}$. For each input index $a$ and output index $b$, restriction along $\eta_a$ identifies $\mathscr E(Ta,Tb)$ bijectively with $\mathscr E(Ja,Tb)$: both sets are singletons except when $a=0,b=1$, in which case both are empty. Define $f^\dagger$ by the inverse bijection. The relative unit and associative laws follow from uniqueness of extensions: the identity extends $\eta_a$, and both $(g^\dagger f)^\dagger$ and $g^\dagger f^\dagger$ restrict along $\eta_a$ to $g^\dagger f$. The operator is pointwise invertible (and the variables are on discrete categories), so $T$ is idempotent.

Now take $e=(1,\{0,1\})$. For the unique $f:J0\to e$, define $f^\rtimes:T0\to e$ to extend $f$ with second-coordinate value $0$. For every $f:J1\to e$, use $f^\rtimes=f$ since $T1=J1$. The unit law is immediate. To check compatibility for $g:Ja\to Tb$ and $f:Jb\to e$, there are just three nonempty pairs $(a,b)$. If $a=b$ then $g=\eta_a$ and $g^\dagger=\mathrm{id}$ so the law follows from the unit. If $(a,b)=(1,0)$, then $g$ is the inclusion of the second generator and equals $g^\dagger$ because $\eta_1=\mathrm{id}$. The extension of $f^\rtimes g:J1\to e$ is itself, so $(f^\rtimes g)^\rtimes=f^\rtimes g^\dagger$. This proves that the choices are a genuine relative algebra. Its extension operator at $a=0$ is not surjective, since the map $T0\to e$ sending the second singleton to $1$ is also a lift of $f$ and was not chosen. Thus $T$ is not algebraically idempotent.

One can view the algebra as a pair of finite sets with a specified unary operation from the first set to the second. The free generator in the first sort adds one point in the second sort. The free objects have no choice of where that point goes; the two-element second sort gives a choice in the test algebra.


## Relation to Proposition 3.17 and Corollary 3.18

[Remark 2.10](https://arxiv.org/html/2508.17794v2#S2) attributes the dense-root separation to an assertion in Diers (1975), §4, for which Arkor–Slattery request an example. Direct access to the digitized 1975 issue failed, so this attribution follows their account. Their Example 2.9, Slattery's thesis Proposition 4.5, and Arkor–Saville–Slattery Example 5.5 use a nondense singleton root whose nerve identifies parallel maps. The construction above supplies an explicit dense witness.

The same \(J\) is the free finite-coproduct completion of the discrete two-object category. Each finite pair is a coproduct of copies of its two respective representables, and maps between pairs are exactly index functions within each sort. Given two objects in any category with finite coproducts, sending each pair to the corresponding coproduct gives the extension of the assignment. Coproduct injections determine both a coproduct-preserving extension and each natural transformation between such extensions from their values on the two generators. This includes the empty pair and empty coproduct. Thus the same example satisfies the hypotheses of [Corollary 3.18, §3.3](https://arxiv.org/html/2508.17794v2#S3.SS3) for the class of finite discrete diagram shapes and refutes its stated equivalence.

To locate the failure of Proposition 3.17 in the same section, consider the ordinary monad
\[
 S(X,Y)=(X,Y\amalg X).
\]
Its unit is identity on \(X\) and the first-summand inclusion on \(Y\). Its multiplication on the second component \((Y\amalg X)\amalg X\to Y\amalg X\) fixes \(Y\) and folds the two \(X\)-summands. The two unit laws follow from the two inclusions, and the two associative composites fold the three \(X\)-summands in the same way. The underlying functor has \(S=\operatorname{Lan}_J(SJ)\): for any \(F:\mathscr E\to\mathscr E\), maps \(SJa\to FJa\) extend to \(S(X,Y)\to F(X,Y)\) by composing each summand's map with \(F\) of the respective input coproduct injection. Naturality follows on those summands since every map of pairs sends each input copy to one of the same sort. Restriction gives the inverse. This establishes the Kan extension against arbitrary \(F\).

The relative restriction of \(S\) has exactly the units, free objects and unique extensions constructed above, so is idempotent. The ordinary multiplication at \(J0\) folds two distinct second-sort points, so \(S\) fails ordinary idempotence. More explicitly \(S\eta_{J0}\) and \(\eta_{SJ0}\) agree after precomposing with \(\eta_{J0}\), while their second-sort singleton maps land in different summands of \(S^2J0\). The injectivity invoked in Proposition 3.17 at this step uses the target \(S^2J0\), which lies outside the free targets \(SJb\) to which the relative-idempotence assumption applies. The companion Arkor–Saville–Slattery Theorem 8.3 supplies the ordinary extension and is consistent with this calculation.

Revision v2 preserves the dense witness from frozen v3791 and replaces its incomplete free-cocompletion comparison. The correction was contributed by the independent v3791 auditor, stable worker ending in /qdl_audit_a, in production receipt a3183. All these consequences are retained under the one original question.
