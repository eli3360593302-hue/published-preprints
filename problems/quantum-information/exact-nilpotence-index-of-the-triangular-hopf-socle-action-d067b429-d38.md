# Exact nilpotence index of the triangular Hopf socle action

**Independently checked answer**

## Original problem

Let k have characteristic 2 and let n>=2. In the induction step for Ver_{2^n}=C_{2n-2}, realize C_{2n-1}=Ver_{2^n}^+ as modules in C_{2n-2} over the triangular Hopf algebra H=(wedge X_{n-1},R), where R=1 tensor 1+tau+a tensor a, tau generates the invariant subobject of X_{n-1} tensor X_{n-1}, and a generates the socle of H. For every graded H-module Y, let A=Sym(Y) in C_{2n-1}, let B be its image as an H-module algebra in C_{2n-2}, and write B^{inv}=Hom(1,B). Is it true that, for every x in B^{inv}, the action a(x) satisfies a(x)^{2^{n-1}}=0? Equivalently in the generator construction y_i=x_i^2-a(x_i)x_i, does this bound always give y_i^{2^{n-1}}=x_i^{2^n}?

[Section 9.4, footnote](https://arxiv.org/abs/2306.09745)

## Result

Over an algebraically closed field $k$ of characteristic two, let $A_j=\wedge X_j$ be the triangular Hopf algebra in $\mathcal C_{2j}$ of Benson–Etingof, with $\mathcal C_{2j+1}=(A_j,R)\text{-mod}(\mathcal C_{2j})$, $j\ge0$. For every graded $A_j$-module $Y$, every $x:\mathbf1\to B$ in the underlying category $\mathcal C_{2j}$ of $B=\operatorname{Sym}_{\mathcal C_{2j+1}}(Y)$, and any fixed nonzero generator $a:\mathbf1\to A_j$ of the top-degree socle, one has $a(x)^{2^{j+1}}=0$. The exponent $2^{j+1}$ is sharp at every $j$: for the graded regular module $Y=A_j$ and its free generator $x$ in symmetric degree one, $a(x)^m\ne0$ for every $1\le m<2^{j+1}$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
