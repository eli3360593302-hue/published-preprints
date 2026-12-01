# Classification of quadratic brackets with log-normal corner minors

[Read the full proof](../../proof-notes/2026-12-01/quantum-information/classification-of-quadratic-brackets-with-log-normal-corner-minors-c4260fb8-0e3.md)

**Independently checked answer**

## Original problem

Classify quadratic brackets {L⊗L}=AL1L2+L1BL2+L2CL1+L1L2D on gl(n) for which every e_ij is log-canonical with the upper-right and lower-left antidiagonal minors Δ_k^±; must each be (A+S)L1L2+L1(B−S)L2+L2(−B−S)L1+L1L2(−A+S) with the stated A,B,S (parameters w,a_ij,b_ij,s_ij)?

Brackets of the given quadratic tensor form satisfying the Jacobi identity.

[Remark 2.4](https://arxiv.org/abs/2502.16925v1)

## Result

For a constant matrix $X$ let $\lambda_X(L)=XL$, and for $Y$ let $\rho_Y(L)=LY$. Take

$$
\pi=\lambda_{E_{11}}\wedge\lambda_{E_{22}}.
$$

Here and below a wedge of two fields gives $\{f,g\}=U(f)V(g)-V(f)U(g)$. This is (2) with $A=E_{11}\otimes E_{22}-E_{22}\otimes E_{11}$ and $B=C=D=0$. The two fields commute, so this is Poisson. Each entry is a weight vector for row scaling and any corner minor is a row-scaling character, with a factor for each row used in the minor. In particular the bracket of any entry with each required minor is a constant times their product, as in (15). At $I$,

$$
\{L_{11},L_{22}\}(I)=1.
$$

Every bracket in (11)–(12) vanishes at $I$, since its four constant coefficients add to zero. Thus $\pi$ is outside (11)–(12), as a bivector and under any tensor representation of the same actual bracket. It is defined for every $n\ge2$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
