# Triangular matrix coefficient assignment fails to imply full assignment over R

[Read the full proof](../../proof-notes/2026-12-01/open-systems/triangular-matrix-coefficient-assignment-fails-to-imply-full-assignment-over-r-dc99cf8c-8d9.md)

**Independently checked answer**

## Original problem

Let K be R or C, let n,m,k,s be positive integers, and consider the block input-output system dot{x}=Fx+Gu, y=Hx, with F in M_{ns}(K), G in M_{ns,ms}(K), H in M_{ks,ns}(K), and linear static output feedback u=Qy, Q in M_{ms,ks}(K), so that the closed-loop matrix is F+GQH. For Gamma_1,...,Gamma_n in M_s(K), let Phi(Gamma_1,...,Gamma_n) be the ns-by-ns lower block companion matrix with I_s on its first block superdiagonal, zero elsewhere above the last block row, and last block row [-Gamma_n,-Gamma_{n-1},...,-Gamma_1]. Is the AMCA property that, for every (Gamma_1,...,Gamma_n) in M_s(K)^n, some Q in M_{ms,ks}(K) makes F+GQH similar to Phi(Gamma_1,...,Gamma_n), equivalent to the apparently weaker property that this similarity can be achieved for every (Gamma_1,...,Gamma_n) in T_s(K)^n, where T_s(K) is the set of upper-triangular s-by-s matrices over K?

[Section 4](https://arxiv.org/abs/2509.03040)

## Result

If γ=0, the characteristic polynomial of A(Q) is the product of two real monic cubics, so A(Q) has a real eigenvalue. If γ≠0, consider any eigenspace of A(Q) over C. In its first component the first two equations give $x_2=z x_1$, $x_3=z^2 x_1$. If $x_1=0$, then x=0, and the top right coupling forces $hy=0$. The bottom equation becomes $Jy=zy$; $hy=y_1=0$ and the two shift equations give y=0. Hence $(x,y)\mapsto x_1$ is injective on the eigenspace, whose dimension is at most one. Both possibilities contradict similarity to the specified target. This is a plant-level counterexample using actual $GQH$, not just the existence of a target without a triangular representative.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
