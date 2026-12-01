# Counterexample to Peng–Shlossberg Question 4.1

[Research question card](../../../problems/quantum-information/counterexample-to-peng-shlossberg-question-4-1-4eac48e1-742.md)

## Original problem

For every connected Lie group G, let Z(G) be its centre, let q:G→G/Z(G) be the quotient map, and let Inn(H) denote the group of inner automorphisms of a locally compact group H equipped with the Birkhoff topology, i.e. the coarsest group topology making its natural action on H continuous. Assume that G/Z(G) is centre-free. Must the canonical continuous group isomorphism ψ:Inn(G)→Inn(G/Z(G)), defined by ψ(I_g)=I_{q(g)} for every g∈G, be open, and hence be a topological group isomorphism?

[Section 4](https://arxiv.org/abs/2309.17065)

## Result

Upstairs fix $h=(0,1,0,0)$. Direct multiplication gives $g_n h g_n^{-1}=(0,1,t_n,0)$, which fails to tend to $h$. Evaluation at $h$ is continuous in the Birkhoff topology, so $I_{g_n}$ does not tend to the identity. If $\psi$ were open, its inverse would be continuous and would send $I_{q(g_n)}\to1$ to $I_{g_n}\to1$, a contradiction.

## Proof and verification

Original: Dekui Peng and Menachem Shlossberg, *Minimality of the inner automorphism group*, [arXiv:2309.17065v2 §4 Question 4.1](https://arxiv.org/html/2309.17065v2#S4), also Question 4.1 in *Topology and its Applications* 370 (2025), 109425, [journal version](https://doi.org/10.1016/j.topol.2025.109425). The question asks whether the canonical continuous isomorphism of Lemma 3.26 must be open for a connected Lie group with centre-free central quotient, with the Birkhoff topologies on both inner automorphism groups. The construction below gives a negative answer even for a simply connected solvable group.

## Construction and centre

Write \(R_x\) for planar rotation by the angle \(x\) in radians. Set \(V=\mathbb R^8\) and define the representation of the additive group \(\mathbb R^2\) by

\[
\rho(t,s)=\operatorname{diag}(R_t,R_{\sqrt2t},R_s,R_{\sqrt2s}).
\]

It is faithful: if both \(t\) and \(\sqrt2t\) lie in \(2\pi\mathbb Z\), then \(t=0\), and the same reasoning gives \(s=0\). Its common fixed subspace in \(V\) is zero: varying \(t\) removes fixed vectors in the first two planes and varying \(s\) removes them in the other two.

On \(G=\mathbb R^3\times V\) put the Lie group law

\[
(t,s,z,v)(t',s',z',v')=(t+t',s+s',z+z'+ts',v+\rho(t,s)v').
\]

This is the semidirect product of the real Heisenberg group with the additive group \(V\), using its abelianization coordinates \((t,s)\). In particular it is a connected, simply connected, solvable Lie group. Forgetting \(z\) gives an open surjective Lie group homomorphism \(q\) onto \(H=\mathbb R^2\ltimes_\rho V\). Its kernel is central. An element \(((t,s),v)\) in the centre of \(H\) must commute with \(((0,0),w)\) for every \(w\in V\). This implies \(\rho(t,s)=I\) and hence \((t,s)=0\). Commuting with \(((t',s'),0)\) for all \((t',s')\) then puts \(v\) in the common fixed subspace, so \(v=0\). Thus \(Z(H)=1\), and the kernel of \(q\) is exactly \(Z(G)\).

## The two Birkhoff topologies

With \(I_g(x)=gxg^{-1}\), the homomorphism \(\psi(I_g)=I_{q(g)}\) is a continuous bijection by the hypotheses of Lemma 3.26. Let \(p_n,q_n\in\mathbb Z\) be the coefficients in \((1+\sqrt2)^n=p_n+q_n\sqrt2\). Its conjugate gives \(p_n-q_n\sqrt2=(1-\sqrt2)^n\to0\). In particular, \(q_n\to+\infty\). Put \(t_n=2\pi q_n\) and \(g_n=(t_n,0,0,0)\). Then \(\rho(t_n,0)\to I\), and its inverse converges to \(I\) as well.

Downstairs \(I_{q(g_n)}(a,w)=(a,\rho(t_n,0)w)\) for \(a\in\mathbb R^2\), \(w\in V\). The differences from identity in the Birkhoff definition are especially simple. If \(A=\rho(\pm t_n,0)\) and \(x=(a,w)\), then \((a,Aw)x^{-1}=(0,(A-I)w)\). For any fixed compact set of \(x\)'s the \(w\) coordinates are bounded, so both the automorphisms and their inverses have these differences uniformly tending to the identity on that set. This is exactly convergence to the identity in the Birkhoff topology (Section 3, basic neighborhoods \(\mathcal B(C,U)\)).

Upstairs fix \(h=(0,1,0,0)\). Direct multiplication gives \(g_n h g_n^{-1}=(0,1,t_n,0)\), which fails to tend to \(h\). Evaluation at \(h\) is continuous in the Birkhoff topology, so \(I_{g_n}\) does not tend to the identity. If \(\psi\) were open, its inverse would be continuous and would send \(I_{q(g_n)}\to1\) to \(I_{g_n}\to1\), a contradiction.

As a consequence using only Theorem 3.27 of the source, this example also rules out the weaker minimality criterion using centre-freeness alone for \(\operatorname{Inn}(G)\): its centre is trivial by abstract bijectivity to the centre-free \(\operatorname{Inn}(H)\), yet it is nonminimal. This consequence belongs to the same problem, and is not a second result count.

## Prior checks and evidence boundary

- The current published Question 4.1 and arXiv v2 specify the canonical map explicitly. The arXiv v1 title is *More on z-minimality of topological groups*, so the question locator here uses v2 rather than assuming the numbers are unchanged.
- The closest direct facts in the same paper are Lemma 3.26 (continuity and the algebraic isomorphism) and Theorem 3.27 (criterion conditional on a topological isomorphism). Theorem 3.16 covers discrete centres. The centre here is a real line. Goto's classical work on dense imbeddings and closed adjoint groups supplies the general setting for the recurrent rotation representation. The proof above directly calculates the central shear and the topology on both sides.
- Public checks on 2026-12-01 used the exact article title, v2/Q4.1, centre-free central quotient, (CA) adjoint topology, Heisenberg extension, authors and arXiv identifier, including GitHub and Lean source aliases. No same-contract solution was located in those results. This is a search statement, subject to independent review.
