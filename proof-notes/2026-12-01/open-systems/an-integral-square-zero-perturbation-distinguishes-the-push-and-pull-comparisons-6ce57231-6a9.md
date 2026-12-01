# An integral square-zero perturbation distinguishes the push and pull comparisons

[Research question card](../../../problems/open-systems/an-integral-square-zero-perturbation-distinguishes-the-push-and-pull-comparisons-6ce57231-6a9.md)

## Original problem

For every strong deformation retraction (f,g,h): A \to B in a dg-category, meaning degree-0 dg-maps f:A\to B and g:B\to A and a degree-1 map h:A\to A with Df=Dg=0, Dh=1-gf, fg=1, fh=hg=h^2=0, and for every degree--1 perturbation \delta:A\to A satisfying D\delta=-\delta^2 for which 1+\delta h is invertible, let A_\delta be the \delta-perturbation of A and let \widehat f=f(1+\delta h)^{-1}, \widehat g=(1+h\delta)^{-1}g, and \widehat h=h(1+\delta h)^{-1}. Is the comparison composite \alpha\beta^{-1}\overline\alpha^{-1}\overline\beta:A_\delta\to A_\delta, obtained by the push-based and dual pull-based constructions of the perturbation lemma, equal to 1; equivalently, does [d+\delta,h]+\widehat g\widehat f=1, so that the original h is a homotopy from \widehat g\widehat f to 1 on A_\delta?

[Section 5](https://arxiv.org/abs/2412.21182)

## Result

This answers [Lukáš Vokřínek, *Enriched categorical aspects of homological perturbation theory*, arXiv:2412.21182v1, final Remark in §5 after Theorem 10](https://arxiv.org/html/2412.21182v1#S5): the comparison $\alpha\beta^{-1}\overline\alpha^{-1}\overline\beta$ need not be the identity. The old $h$ can fail to be a homotopy even over finite rank free integral complexes, with nonzero retract and with $(\delta h)^2=(h\delta)^2=0$. The two methods still produce the identical deformed SDR; that theorem is untouched.

## Proof and verification

This answers [Lukáš Vokřínek, *Enriched categorical aspects of homological perturbation theory*, arXiv:2412.21182v1, final Remark in §5 after Theorem 10](https://arxiv.org/html/2412.21182v1#S5): the comparison \(\alpha\beta^{-1}\overline\alpha^{-1}\overline\beta\) need not be the identity. The old \(h\) can fail to be a homotopy even over finite rank free integral complexes, with nonzero retract and with \((\delta h)^2=(h\delta)^2=0\). The two methods still produce the identical deformed SDR; that theorem is untouched.

Let \(A=B\oplus K\) where \(B=\mathbb Z\) in degree 0 with zero differential, and \(K=(\mathbb Z^2\xrightarrow{I_2}\mathbb Z^2)\) in homological degrees 1 and 0. Let \(f,g\) be projection and inclusion for \(B\), and let \(h\) vanish on \(B\) and on \(K_1\), and be \(I_2:K_0\to K_1\). Then \(Df=Dg=0,\ Dh=1-gf,\ fg=1,\ fh=hg=h^2=0\).

Take \(\delta:K_1\to K_0\) to be the integral matrix \(N=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)\) and zero otherwise. The Maurer–Cartan equation holds because \(D\delta=d\delta+\delta d=0=\delta^2\). The products \(\delta h\) and \(h\delta\) are \(N\) on \(K_0\) and \(K_1\) respectively and are zero elsewhere. Thus \(1+\delta h\) and \(1+h\delta\) are invertible with inverses \(1-\delta h\) and \(1-h\delta\). All the questions' hypotheses hold, including finite Neumann series if desired.

Set \(P=gf\). In this example \(\delta P=P\delta=0\), so the source's two graded comparison factors are exactly
\[
 \alpha\beta^{-1}=1+\delta h-\widehat h\,\delta P=1+\delta h,\qquad
 \overline\alpha^{-1}\overline\beta=1+h\delta-P\delta\widehat h=1+h\delta.
\]
Their product is the identity on \(B\) and \(I_2+N\) on each degree of \(K\), since the two nonzero blocks act in different degrees. It is a genuine nonidentity chain automorphism of \(A_\delta\): the new differential \(I_2+N:K_1\to K_0\) commutes with these two identical blocks. In particular one does not need to appeal only to the homotopy-equation reformulation.

Equivalently \(\widehat f=f,\ \widehat g=g\), while \([d+\delta,h]+\widehat g\widehat f\) has \(I_2+N\) on the two \(K\) degrees. The corrected homotopy is \(\widehat h=(I_2-N):K_0\to K_1\) with the other components zero, giving \([d+\delta,\widehat h]+\widehat g\widehat f=1\) directly. The obstruction here is entirely on an acyclic summand and persists even though the transferred differential on the retained summand is zero.

Vokřínek's v1 §5 already displays the comparison formula and anticipates failure; it leaves the equality with no proof or example there. The standard [Crainic perturbation lemma](https://arxiv.org/abs/math/0403266) and the author's cited Gugenheim–Lambe–Stasheff approach give a corrected homotopy, which by itself does not decide whether the two particular push/pull maps agree. The source arXiv version record, cited algorithmic topology repository and targeted source/title/Lean search showed no exact prior witness in the checked materials.
