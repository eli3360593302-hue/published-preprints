# The specified Gurski walking biadjoint biequivalence is contractible

[Research question card](../../../problems/quantum-information/the-specified-gurski-walking-biadjoint-biequivalence-is-contractible-12525f04-07f.md)

## Original problem

In strict 3-categories, call a two-object 3-category a fully coherent walking 2-equivalence when its unique map to the terminal 3-category is a weak equivalence in the canonical model structure. The walking adjoint equivalence provides the corresponding model in strict 2-categories, and a known coherent walking ω-equivalence has a contractible intelligent 3-truncation. Does Gurski's specific 3-category biE^adj have two objects and is its unique map to the terminal 3-category a weak equivalence in that canonical model structure?

[Introduction](https://arxiv.org/abs/2404.14509)

## Result

The specified Gurski walking biadjoint biequivalence is contractible.

Ozornova–Rovelli, *What is an equivalence in a higher category?*, Bull. Lond. Math. Soc. 56(1), original Conjecture 1.4.10 (printed p.28), using exactly Construction 1.3.14 (p.22) and the canonical strict 3-category weak equivalences in Definition 1.4.1 and Remark 1.4.2. The specific strict 3-category $B=\mathrm{bi}\mathcal E^{\mathrm{adj}}$ has two objects and its map to the terminal strict 3-category is a weak equivalence. In particular this addresses the specified presentation rather than just giving another contractible model.

## Proof and verification

**Scope.** Ozornova–Rovelli, *What is an equivalence in a higher category?*, Bull. Lond. Math. Soc. 56(1), original Conjecture 1.4.10 (printed p.28), using exactly Construction 1.3.14 (p.22) and the canonical strict 3-category weak equivalences in Definition 1.4.1 and Remark 1.4.2. The specific strict 3-category \(B=\mathrm{bi}\mathcal E^{\mathrm{adj}}\) has two objects and its map to the terminal strict 3-category is a weak equivalence. In particular this addresses the specified presentation rather than just giving another contractible model.

## 1. The original category as a pushout based on Araújo's adjunction

Let \(D\) be the strict 3-category of Araújo, Definition 6.2, with two objects \(a,b\), arrows \(f:a\to b\), \(g:b\to a\), directed 2-cells \(u:1_a\to gf\) and \(c:fg\to1_b\), and invertible cusps \(cf\circ_1 fu\Rightarrow1_f\) and \(gc\circ_1 ug\Rightarrow1_g\). Its defining swallowtail is one of the two in Ozornova–Rovelli Definition 1.3.10. Equivalently, writing \(p,q\) for the indicated cusp maps, the two diagrams impose
\[
 c\circ_1(fq)=c\circ_1(pg), \qquad (gp)\circ_1 u=(qf)\circ_1 u.
\]
The common sources use the strict interchange law for \(u\) with itself and \(c\) with itself. Araújo Definition 6.2, §6.2 and Proposition 6.10 (pp.20–24) identify the presentation with the one imposing both swallowtails (and the inverse-oriented versions), so using \(D\) already imposes these exact two equations. Cusps oriented from identity rather than toward identity are identified by inversion.

Let \(J=\Sigma\mathcal C_1\) (the walking 2-cell, including the lower boundary). Let \(L=\Sigma\mathcal E^{\mathrm{adj}}\), so that \(J\to L\) adjoins a chosen right adjoint equivalence structure to that 2-cell in its hom-2-category. The two copies \(J\to D\) name \(u,c\). Then the presentation of Construction 1.3.14 gives
\[
 B\ \cong\ D\amalg_{J\amalg J}(L\amalg L). \tag{1}
\]
Indeed the original iterated pushout adds the two directed 2-cells and their adjoint equivalence structures through suspension, adds the two cusp isomorphisms by double suspension of the walking isomorphism, and imposes the two swallowtails by folding parallel 3-cells. The order can be exchanged: a map out of either presentation is exactly a choice of \(f,g,u,c\), invertible cusps satisfying the two specified equations, and adjoint equivalence structures for \(u,c\). Reading a distinguished generator in the reverse direction gives the isomorphic walking adjoint equivalence with interchanged arrows and inverted unit and counit. The relations involving the new inverses individually are their own adjunction triangles and the invertibility of their two 3-cells. No connecting relation involves one of the introduced inverses. The presentation adds no 0-cells other than \(a,b\) and no relation identifies 0-cells (also the functor to the walking isomorphism sending \(f,g\) to inverse arrows distinguishes \(a,b\)). Denote the canonical map \(D\to B\) by \(j\).

## 2. Extend the contraction across the extra data

Use the strict Gray oplax internal Hom convention of Araújo §2.6. A 1-transfor from strict maps \(F,G:A\to C\) gives 1-cell components \(h_x:F(x)\to G(x)\), and in each hom-2-category the induced pseudonatural comparison between \(P(v)=h_y F(v)\) and \(Q(v)=G(v)h_x\). This statement is exactly the data in §2.6.1: a 2-cell component at \(v:x\to y\), an invertible 3-cell comparison at \(\xi:v\Rightarrow w\), and a commuting equation at every 3-cell, compatible with composition. We use the directions \(P(v)\to Q(v)\) and \(Q(\xi)s_v\Rightarrow s_w P(\xi)\); choosing the inverses of the naturality comparisons exchanges the customary orientations.

Write \(k:B\to B\) for the constant at \(a\). In \(\mathrm{Map}^{L}(\theta(1),B)\) the restrictions of \(j\) and \(kj\) are connected by the square between \(f\) and \(1_a\) with components \(1_a\) and \(g\), using the weak unit equivalence \(u\) (in the appropriate direction). Its components and comparison are equivalences. Indeed \(g\) is a weak inverse to \(f\), and \(u,c\) have the adjoint equivalence structures of \(B\), so the square is in the underlying 3-groupoid of §2.6. By Araújo Theorem 6.1, evaluation at the left arrow from \(\mathrm{Map}(D,B)\) to this groupoid is a weak equivalence, in particular injective on \(\pi_0\). Hence \(j\) and \(kj\) have a 1-transfor \(\alpha:j\to kj\) in \(\mathrm{Map}(D,B)\), with 1-equivalence components and invertible higher comparisons. No assertion about a prespecified lift of that particular square is needed.

Here is the additional step for \(B\). In any strict 2-category, let \(f\dashv r\) and \(g\dashv s\) be adjoint equivalences. Denote their units by \(\eta_f,\eta_g\) and counits by \(\epsilon_f,\epsilon_g\). For arrows \(A,B'\) joining the respective endpoints and an invertible comparison \(\sigma:gA\Rightarrow B'f\), define the invertible right mate
\[
 \rho:Ar \xRightarrow{\eta_g Ar}sgAr
             \xRightarrow{s\sigma r} sB'fr
             \xRightarrow{sB'\epsilon_f} sB'.
 \tag{2}
\]
The chosen comparison at the right adjoints is \(\rho^{-1}:sB'\Rightarrow Ar\). The needed unit and counit naturality equations are precisely the following equivalent forms:
\[
 (\rho f)(A\eta_f)=(s\sigma)(\eta_g A), \qquad
 (B'\epsilon_f)(\sigma r)=(\epsilon_g B')(g\rho).
 \tag{3}
\]
For the first, substitute (2), commute \(\eta_g\) past \(A\eta_f\), and then commute \(\sigma\) past \(\eta_f\); the remaining \(f\eta_f\) followed by \(\epsilon_f f\) cancels. For the second, substitute (2), commute \(\epsilon_g\) past \(\epsilon_f\) and then past \(\sigma\), and cancel \(g\eta_g\) followed by \(\epsilon_g g\). These are ordinary 2-categorical interchange and the two triangle identities. The equations for the inverse unit and counit follow by inversion. Thus the two additional 3-isomorphisms of the specified adjoint equivalence have their naturality equations paid using exactly the comparison \(\rho^{-1}\), with no choice of extra higher cells.

Apply this lemma in the relevant hom-2-category for each of the two attached copies of \(L\), using for \(f,r\) the images under postwhiskered identity on \(B\) of the 2-cell and its chosen adjoint, and for \(g,s\) their images under the prewhiskered constant functor. The known comparison \(\sigma\) is the comparison of \(\alpha\) at \(u\) or \(c\) on the intersection \(J\). Formula (2) extends this comparison over the other directed 2-cell in \(L\), and (3) verifies the relations at its two invertible 3-cells; the adjunction triangles there are already relations in the two sets of images. Under the suspension, the components of these pseudonatural transformations are exactly the existing comparison 2-cells at the two endpoint 1-arrows of \(u\) or \(c\). Thus these are two extensions of the 1-transfor on \(J\), with the same given object and 1-arrow components. To check the gluing with all pastings, a 1-transfor is a map out of the Gray tensor \(\theta(1)\otimes(-)\), with its endpoints fixed. The tensor, as a left adjoint, carries (1) to a pushout. The extensions of \(\alpha\) on the two \(L\)'s therefore give one 1-transfor
\[
                    \bar\alpha:1_B\Rightarrow k. \tag{4}
\]
It retains its object equivalences, and the extra comparisons are invertible by (2). In particular (4) is on the specific 3-category of the conjecture. In a syntax description one can equivalently extend the components on the generators and use (3) on the added unit and counit, extending to every composite by interchange.

## 3. Return from the 1-transfor to every original cell

For \(x,y\in\{a,b\}\) the hom-2-category is nonempty (use \(f,g\) and the identities). Postcomposition with \(h_y:y\to a\), a 1-equivalence by (4), induces a biequivalence \(P:B(x,y)\to B(x,a)\). To see the precise local force of this fact, postcompose with a weak inverse and use the whiskered equivalences for its composites. Their components are equivalences and their naturality is supplied by strict interchange. In particular \(P\) is locally an ordinary equivalence of categories, fully faithful on 3-cells and essentially surjective on the 2-cells in each relevant hom-category. Likewise composition with any equivalence comparison \(s_v\) in the hom-2-category is fully faithful and full on the pertinent ordinary hom-categories.

For a pair of 1-cells \(v,w:x\to y\), their \(P\)-images are 2-equivalent via their comparison equivalences \(s_v:P(v)\to h_x\) and \(s_w:P(w)\to h_x\). The local equivalence of \(P\) gives a 2-cell \(v\to w\) representing \(s_w^{-1}s_v\) up to 3-isomorphism. All 2-cells of \(B\) are equivalences: the generating \(u,c\) and their adjoints are equivalences, and these are closed under whiskering and composition. For parallel 2-cells \(\xi,\zeta:v\Rightarrow w\), after postwhiskering by \(h_y\) and composing on the left by \(s_w\), both have invertible comparisons to the same \(s_v\) by (4), since \(k\) sends 2-cells to identities. The full faithfulness just proved yields an invertible 3-cell \(\xi\to\zeta\). For any two parallel such 3-cells \(\Gamma,\Delta:\xi\to\zeta\), naturality at each 3-cell in (4) gives the same equation: after the same whiskerings their values are the unique composite of the two invertible comparisons at \(\xi,\zeta\), since \(k(\Gamma)=k(\Delta)=1\). Faithfulness of those whiskerings gives \(\Gamma=\Delta\). This argument applies to every choice of \(x,y,v,w,\xi,\zeta\), including empty words and identity cells. Each ordinary hom-category of a \(B(x,y)\) is consequently nonempty and has exactly one arrow between each ordered pair of its objects. Each \(B(x,y)\to *\) is a 2-equivalence by the source's Definition 1.4.1. Applying the same definition one dimension up gives the required 3-equivalence \(B\to *\).

## Prior scope and verification

[Ozornova–Rovelli VOR DOI](https://doi.org/10.1112/blms.12947) and [arXiv:2303.00567](https://arxiv.org/abs/2303.00567) are the exact conjecture. [Gurski TAC 26(14)](https://tac.mta.ca/tac/volumes/26/14/26-14abs.html), Theorem 4.5, rectifies individual biequivalences but does not compute the strict walking presentation. [Hadzihasanovic et al. arXiv:2404.14509](https://arxiv.org/abs/2404.14509), Theorem and intelligent truncation corollary, give a different two-object contractible model. [Ozornova–Rovelli–Walde arXiv:2608.28355](https://arxiv.org/abs/2608.28355) treat the Roberts–Street nerve of the coinductive shape, with a different nerve/truncation contract. [Araújo VOR](https://compositionality.episciences.org/13516), Definition 6.2, Proposition 6.10 and Theorem 6.1, are the main inherited results. Theorem 6.1 only applies to the source \(D\) and gives a transfor on \(D\). Equations (2)–(3) and the typed pushout prove the actual extension to \(B\); merely using different left and right inverse choices or knowing an alternative coherent shape does not supply this return. The audit should assess how directly the published coherence theorem with the general mates calculus already pays the stated original contract for novelty counting. Exact title, conjecture number, and synonyms checked across author publication lists, primary papers and GitHub/Lean/Rocq. UniMath's formal biadjoint data concern biequivalences of bicategories, with no found theorem of contractibility for this particular strict presentation.
