# detailed balance through the chiral Gram operator

**Result with limited scope**

## Original problem

Let N be the number of internal spins and consider the open XXZ Hamiltonian H_D=sum_{n=1}^{N-1}(sigma_n^x sigma_{n+1}^x+sigma_n^y sigma_{n+1}^y+Delta sigma_n^z sigma_{n+1}^z)+h_1+h_N, with Delta=cos(gamma), h_1=sigma_1^x, and h_N=sigma_N^x cos((N+1-2M)gamma)+sigma_N^y sin((N+1-2M)gamma). For each integer M in {2,...,N+1}, restrict to its chiral invariant subspace G_M, of dimension binom(N+1,M), whose eigenstates are parametrized by M rapidities {u_j}_{j=1}^M satisfying [sinh(u_j+i gamma/2)/sinh(u_j-i gamma/2)]^(2N+2)[cosh(u_j-i gamma/2)/cosh(u_j+i gamma/2)]^2=product_{sigma=+/-}product_{k not equal j}sinh(u_j+sigma u_k+i gamma)/sinh(u_j+sigma u_k-i gamma), for j=1,...,M. Prove that the Zeno-NESS eigenvalues in G_M have the additive form nu_alpha proportional to exp[-sum_{j=1}^M tilde_epsilon(u_{j,alpha})], with tilde_epsilon(u)=2 log|cosh(u+i gamma/2)cosh(u-i gamma/2)/[sinh(u+i gamma/2)sinh(u-i gamma/2)]|, thereby proving for every M>1 the dissipatively dressed dispersion relation that is analytically derived in the M=1 sector.

Source §III setting (Zeno/strong boundary dissipation; phantom Bethe roots).

[Section III, XXZ model with chiral invariant subspace](https://arxiv.org/abs/2505.16776)

## Result

For every real 0<γ<π, N>=1 and all 0<=M<=N+1, the Hamiltonian in the original chiral sector is similar to a Hermitian free-boundary XXZ Hamiltonian on N+1 kink locations, with no boundary magnetic fields. Its conjugating map has an exact cosine-height Gram operator commuting with this Hermitian Hamiltonian. For the source Pauli-rate system restricted to this sector, the unique stationary probabilities in a joint eigenbasis are the squared Gram eigenvalues after normalizing. The identification of these eigenvalues with the original Bethe product for arbitrary M, and the treatment of full-Hamiltonian energy degeneracies in the physical Zeno limit, remain open in this argument.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
