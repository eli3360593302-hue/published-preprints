# The pretorsion theory on the category of pretorsion theories

[Research question card](../../../problems/open-systems/the-pretorsion-theory-on-the-category-of-pretorsion-theories-5bdc260e-863.md)

## Original problem

Let PT be the category whose objects are triples (C,T,F), where T and F are full replete subcategories of C forming a pretorsion theory: with Z=T intersection F and null morphisms the ideal of morphisms factoring through Z, every morphism T -> F is null and every object of C occurs in a short exact sequence T -> C -> F relative to this ideal; a morphism in PT is a functor preserving torsion objects, torsion-free objects, and short exact sequences whose left term is torsion and right term is torsion-free. Does PT itself admit a pretorsion theory whose torsion objects are exactly the triples (C,C,F), equivalently those for which F is a full replete epireflective subcategory of C, and whose torsion-free objects are exactly the symmetric-dual triples (C,T,C), equivalently those for which T is a full replete monocoreflective subcategory of C?

[Section 5](https://arxiv.org/abs/2311.02666)

## Result

The proposed classes form a pretorsion theory on PT. The proof is for small categories in any fixed universe (or the same construction in an enlarged universe for large categories). The construction provides strict 1-categorical kernel and cokernel factorization, with equality of functors.

## Proof and verification

Original: *A wide class of examples of pretorsion theories and related remarks*, arXiv:2311.02666, §5 first remark, https://arxiv.org/html/2311.02666#S5. Use the ordinary category PT and the paper's morphisms (functors preserving both classes and relative short exact sequences with torsion left term and torsion-free right term). The conjectural classes are exactly A=(C,C,F) and B=(C,T,C). Their intersection consists of (C,C,C).

**Scope.** The proposed classes form a pretorsion theory on PT. The proof is for small categories in any fixed universe (or the same construction in an enlarged universe for large categories). The construction provides strict 1-categorical kernel and cokernel factorization, with equality of functors.

## Preliminary facts

For an object P=(C,T,F) write Z=T∩F and choose exact sequences
\[
 T_x\xrightarrow{m_x}x\xrightarrow{e_x}F_x.
\]
Relative kernels are monic and relative cokernels epic by their universal properties. A morphism into or out of Z is null. The kernel of a null arrow is the identity on its source, and its cokernel is the identity on its target, since the null arrows form an ideal. A map t→x with t∈T composes with e_x to a null arrow, so factors uniquely through m_x. Dually e_x is universal for maps from x into F. These give a coreflector to T and a reflector f to F. By fullness, repleteness and monicity of m_x, T is closed under retracts: if x is a retract of a torsion object, its identity factors through m_x, so m_x is split epic as well as monic.

For t∈T, e_t is null and factors as t→z→F_t with z∈Z. The map t→z factors through e_t by reflectivity, so epicity of e_t makes F_t a retract of z. Thus F_t∈Z. Conversely F_x∈Z implies e_x is null, so m_x is an isomorphism and x∈T. Within T the maps e_t are still epimorphisms and give the reflection onto Z. The triple P_T=(T,T,Z) is therefore a pretorsion theory with exact sequences t→t→F_t, using the identity as first arrow. These sequences are exact also in C: the identity is a relative kernel of null e_t, and any arrow t→y null relative to Z factors as t→z→y and hence uniquely through the epic e_t. Conversely any exact sequence in C with all terms in T and last term in Z restricts to an exact sequence in T by fullness; for these terms the null ideal is the same in T as in C. This proves that the inclusion i:P_T→P is a morphism of PT and records how to restrict exact functors into it.

In PT, a morphism H:Q→Q' factors through a trivial theory (D,D,D) if and only if the underlying functor has image in Z_{Q'}. Necessity follows because a map from a trivial theory preserves both classes. For sufficiency factor through (Z_{Q'},Z_{Q'},Z_{Q'}). The sequences in this trivial theory consist of isomorphisms. An original relative short exact sequence all of whose terms belong to Z_{Q'} likewise consists of isomorphisms, by the kernel/cokernel fact above. It follows that both functors of this factorization preserve the required exact sequences. A morphism from a member of A to a member of B automatically has neutral image (all its images are torsion by the source and torsion-free by the target), proving the first meta-axiom.

## The universal functor that annihilates the torsion objects

We construct a category K with the same objects as C and a functor L:C→K identity on objects. Its defining requirements are:
1. L(e_x) is invertible for every x.
2. L(m_x) is monic for every x.
3. For every t∈T, and every arrow a:t→x in K, there is an arrow b:t→T_x with L(m_x)b=a. It is unique by (2).

There is an explicit construction and strict universal property. Start by localizing C at the e_x using formal inverses and their relations, without changing objects. At each finite stage take the presented category obtained by adding a formal arrow b:t→T_x with relation m_x b=a for each existing a:t→x with t∈T. At the same stage impose r=s for all parallel arrows to T_x from any object, when m_x r=m_x s already holds at that stage. Take the filtered colimit over the stages. Every arrow is represented at a finite stage, and every equality between its representatives eventually holds at a finite stage (filtered colimits of the hom sets with unchanged objects). Thus (1)–(3) are satisfied. Given a functor h:C→D satisfying the analogous conditions on the arrows h(e_x), h(m_x), and maps out of the objects h(t) in D (with existence in (3) for all such arrows in D), first send formal inverses to actual inverses. Extend at the next stage using the unique factors through h(m_x); imposed identifications hold by monicity. Induction and passage to the colimit give a unique functor from K factoring h strictly. The construction uses only sets in the chosen universe for small C.

Let Z_K be the replete full subcategory of K generated by the objects L(t), t∈T, under isomorphism. For every x the monomorphism L(m_x) from an object of Z_K is universal on maps from objects of Z_K by (3), transporting along an isomorphism. Therefore P_K=(K,Z_K,K) is a pretorsion theory: the sequences L(T_x)→L(x)→L(x) with the second arrow identity are relative short exact, and every arrow from Z_K is null. More explicitly, a null arrow into L(x) factors through an object of Z_K and then uniquely through L(m_x); this gives the kernel axiom. A cokernel of L(m_x) is the identity because that arrow is null.

The functor L defines a morphism \ell:P→P_K in PT. It sends torsion objects into Z_K and all F-objects into K; the image of the short exact sequence for x is exact since its second arrow L(e_x) is an isomorphism. This suffices for all exact sequences with torsion left and torsion-free right: in any pretorsion theory such a sequence at x is canonically isomorphic to the chosen one at x, by the coreflection and reflection properties proved above for either sequence.

## Relative cokernel, reflection without extra annihilation, and relative kernel

If h:P→D in PT has hi null, then h(T) lies in Z_D by the characterization of null morphisms. For every x, h(m_x) is a null relative kernel and h(e_x) is a relative cokernel of that null arrow. Hence h(e_x) is invertible, so h(x) belongs to F_D by repleteness. Moreover h(m_x) is monic and universal for maps from Z_D into h(x), since all these maps followed by h(e_x) are null. In particular h satisfies (1)–(3) in D. The unique strict factor \bar h:K→D sends Z_K into Z_D by repleteness and sends all objects into F_D (L is identity on objects). It preserves the exact sequences because it carries L(m_x) and the identity to h(m_x) and the identity, a sequence equivalent to the image under h of the original exact sequence. Thus \bar h is a PT morphism. Conversely \ell i has image in Z_K; this proves the relative cokernel universal property.

To see that no extra object of C becomes neutral under L, take x∉T and put W=F_x∈F\Z. Define a functor H:C→Set_* (pointed sets) by taking the set Hom_F(W,f(y)) with an adjoined base point, and collapsing to that base point every morphism factoring through Z. Postcomposition by f of an arrow preserves the class of such morphisms, so this is a functor. H(t) is a singleton for t∈T since f(t)∈Z. H(e_y) is an isomorphism because the reflector f inverts each reflection unit. Thus H is a morphism to the pretorsion theory (Set_*, zero objects, Set_*) and Hi is null: for the chosen sequences H(m_y) is the arrow from a zero object and H(e_y) an isomorphism, which indeed is the required short exact sequence for that target. If working with small categories, take the full small pointed-set subcategory on the values H(y) and a singleton, with its full replete subcategory of zero objects. At x the identity of W survives outside the base point; otherwise W would be a retract of a Z-object and hence in T and in Z, a contradiction. As H factors through \ell and every PT factor sends Z_K into the zero objects of the target, L(x)∉Z_K. This proves L^{-1}(Z_K)=T on objects.

Finally if k:Q→P has \ell k null, the last equality forces the image of k into T. Restrict its codomain uniquely through the full inclusion i. The restricted functor still preserves torsion and torsion-free objects (its free images lie in F∩T=Z), and it preserves the relevant exact sequences by the restriction fact in the preliminaries. Hence i is the relative kernel of \ell. Every P thus has a relative short exact sequence P_T→P→P_K with ends in A and B, as required.

## Sources and scope

The later *Rectangular Torsion Theories*, https://doi.org/10.1007/s10485-026-09867-x, treats the product, the ordinary homomorphisms as 1-cells and the rectangular subclass, including its §2 and comparison with the source. Its rectangular characterization does not give the arbitrary-object exact sequence in PT. The Gran–Janelidze successor arXiv:2608.23804 treats (near-)torsion theories of kernel and cokernel diagrams of a pointed category; arXiv:2610.05309 treats the structurally different 0-supported/subterminal classes on suitable quasi-pointed categories. arXiv:2601.11472 establishes a 2-dimensional comonadic description for bihereditary pretorsion theories with specified assumptions and does not identify this kernel/cokernel in arbitrary ordinary PT. The target above does not require t and f to commute. The relative kernel/cokernel and neutral separation, including both strict factorizations, are proved directly here.
