# A locally finitely presentable category with FP ACC and without global ACC

[Research question card](../../../problems/open-systems/a-locally-finitely-presentable-category-with-fp-acc-and-without-global-acc-055b2bb6-95d.md)

## Original problem

Does a locally finitely presentable category exist which satisfies the ascending chain condition on its finitely presentable objects but fails the ascending chain condition on all objects? ACC is for strong connectivity of the morphism preorder, not subobjects.

Locally finitely presentable category. Two objects are strongly connected iff each admits a morphism to the other.

[slide 24, Open problem 2](https://ykawase5048.github.io/yutokawase/slides/cattokyo1st_handout.pdf#page=24)

## Result

A locally finitely presentable category with FP ACC and without global ACC.

Kawase, *Universal algebra over locally presentable categories*, slide 24, Open problem 2. The specified category is the category of models of a one-sorted finitary partial Horn theory.

## Proof and verification

**Scope.** Kawase, *Universal algebra over locally presentable categories*, slide 24, Open problem 2. The specified category is the category of models of a one-sorted finitary partial Horn theory.

Original question (public author handout): https://ykawase5048.github.io/yutokawase/slides/cattokyo1st_handout.pdf#page=24. ACC is the morphism strong-component condition in the author's slide 18. The question is separate from Kawase's JPAA 107794 Remark 5.17 (#23664), which concerns filtered colimit elimination once FP ACC holds. In particular the JPAA Remark 5.10 example has countably many constants whose partial identifications yield a strictly ascending chain even among finitely presentable objects. The handout's listed examples of ordinary algebraic and presheaf categories do not exhibit the requested split. Exact phrase search and equivalent strong-component/finite-presentable morphism-preorder search of primary papers and author index found no earlier explicit witness. The witness below, combined with #23664, also answers positively the handout's adjacent Open problem 1 in the finitary case; that immediate corollary is not counted separately here.

## Theory

For each \(i\in\mathbb N\), take a unary relation \(P_i\), and for each finite subset \(F\subseteq\mathbb N\), take a total constant \(c_F\). Use the following finitary Horn axioms:
\[
\begin{aligned}
 &P_i(c_F) &&(i\in F),\\
 &c_F=c_G\ \Longrightarrow\ x=y &&(F\ne G),\\
 &P_i(c_F)\ \Longrightarrow\ x=y &&(i\notin F).
\end{aligned}
\]
Here \(x,y\) are arbitrary elements of the one sort in those sequents. Include the standard definedness axioms for the constants if the language takes all symbols to be partial by default. There are no other operation symbols or axioms. The model category \(\mathcal C\) is locally finitely presentable by the general finitary partial Horn theorem (Kawase, arXiv:2309.05304v1, Theorem 2.7). Its singleton model \(1\) has all predicates true because every i appears in some finite F. Every other model has all constants distinct and has the exact profile F at \(c_F\). At every nonconstant element its predicate profile is arbitrary.

Let \(C\) have precisely the points \(c_F\) with the prescribed profiles. This is initial: the required constant-preserving map into any model exists and is unique. There is no map \(1\to M\) when \(M\) is nonsingleton, because such a map would have to send its unique point to all of the distinct \(c_F\) in M.

## ACC on finitely presentable objects

Let M be a nonsingleton model. Present it as a directed colimit of models built by taking all its \(c_F\), finitely many of its nonconstant elements, and retaining only finitely many of the true \(P_i\)-facts at each selected nonconstant element. The relations at the constants remain exact. Index by these finite lists of elements and true facts, ordered by enlarging the lists. The natural maps are model homomorphisms. Their colimit has all the points and precisely the true facts of M, so it is M. Explicitly, any compatible cocone defines one function on all the points, and every true predicate of M is already witnessed at a stage, hence the function is a homomorphism.

Each such stage maps to C: fix all constants and send a nonconstant with the stage's finite retained profile H to \(c_H\). Suppose M is finitely presentable. Then its identity factors through one stage of the directed colimit. Composing that factor map with the stage-to-C map gives \(M\to C\). Since \(C\to M\) exists, all nonsingleton finitely presentable objects are mutually strongly connected. The singleton, if present in the finitely presentable subcategory, is the only other possible component. A poset with at most two elements satisfies ACC.

## Global ACC fails

For each \(n\ge 0\), let \(R_n\) have all of C and one additional element \(a_n\) of infinite profile
\[
 H_n=\{2j:j\ge0\}\ \cup\ \{2j+1:0\le j<n\}.
\]
The strict inclusions \(H_n\subsetneq H_{n+1}\) allow a morphism \(R_n\to R_{n+1}\) fixing all constants and sending \(a_n\) to \(a_{n+1}\). There is no map \(R_{n+1}\to R_n\): the image of \(a_{n+1}\) cannot be any constant, whose profile is finite, and cannot be \(a_n\), whose profile is missing the new odd index. Consequently the \(R_n\) give an infinite strictly ascending chain of strong components in \(\mathcal C\). This proves the original existence statement.

## Relation to the other Kawase question

The proof of this existence statement is independent of filtered colimit elimination. If the implication in #23664 is used, its input for this precise theory is just the FP ACC proved above. Its output gives closure under filtered colimits for every extension under the stated hypothesis, including the identity extension and the pure quotients of \(\mathcal C\). Together with the global chain, this also gives the example specified in slide 24 Open problem 1 at \(\kappa=\omega\). The explicit category and its two different chain behaviors are the new step here; the relative closure implication is supplied by the separately frozen proof.
