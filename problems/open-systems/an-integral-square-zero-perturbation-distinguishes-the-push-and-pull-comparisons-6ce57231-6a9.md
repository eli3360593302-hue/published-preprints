# An integral square-zero perturbation distinguishes the push and pull comparisons

[Read the full proof](../../proof-notes/2026-12-01/open-systems/an-integral-square-zero-perturbation-distinguishes-the-push-and-pull-comparisons-6ce57231-6a9.md)

**Independently checked answer**

## Original problem

For every strong deformation retraction (f,g,h): A \to B in a dg-category, meaning degree-0 dg-maps f:A\to B and g:B\to A and a degree-1 map h:A\to A with Df=Dg=0, Dh=1-gf, fg=1, fh=hg=h^2=0, and for every degree--1 perturbation \delta:A\to A satisfying D\delta=-\delta^2 for which 1+\delta h is invertible, let A_\delta be the \delta-perturbation of A and let \widehat f=f(1+\delta h)^{-1}, \widehat g=(1+h\delta)^{-1}g, and \widehat h=h(1+\delta h)^{-1}. Is the comparison composite \alpha\beta^{-1}\overline\alpha^{-1}\overline\beta:A_\delta\to A_\delta, obtained by the push-based and dual pull-based constructions of the perturbation lemma, equal to 1; equivalently, does [d+\delta,h]+\widehat g\widehat f=1, so that the original h is a homotopy from \widehat g\widehat f to 1 on A_\delta?

[Section 5](https://arxiv.org/abs/2412.21182)

## Result

This answers [Lukáš Vokřínek, *Enriched categorical aspects of homological perturbation theory*, arXiv:2412.21182v1, final Remark in §5 after Theorem 10](https://arxiv.org/html/2412.21182v1#S5): the comparison $\alpha\beta^{-1}\overline\alpha^{-1}\overline\beta$ need not be the identity. The old $h$ can fail to be a homotopy even over finite rank free integral complexes, with nonzero retract and with $(\delta h)^2=(h\delta)^2=0$. The two methods still produce the identical deformed SDR; that theorem is untouched.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
