# Entropy-rate immediate delivery from maximally mixed imports

**Independently checked answer**

## Original problem

For arbitrary fixed nonflat-probe Φ∈F, does immediate delivery with sublinear Q and maximally mixed imports hold at asymptotic exchange H(Φ)/2, where H is maximum output entropy of a minimal complementary channel, for errors ε_n with log(1/ε_n)=o(n)?

Same full adaptive reference error and entropy deficits as §2.3. Interpret the author's exchange rate as limsup J/n≤H(Φ)/2, allowing sublinear slack; retain P≤Q as in principal constructions. Nonflat means maximum complementary entropy H(Φ)<log₂r.

[Douglas–Mghirbi, Problem 9.3 second question](https://finite.works/papers/immediate-delivery-v1.0.0.pdf)

## Result

**Theorem.** Fix any finite-dimensional channel $\Phi\in\mathcal F$, and let $h=H(\Phi)=\max_\rho S(\Phi^c(\rho))$. For every sequence $0<\epsilon_n\le1$ with $\log_2(1/\epsilon_n)=o(n)$, there exist $n$-round causal services in the model of §2.3 with complete adaptive error at most $\epsilon_n$, $Q_n=o(n)$ allocated qubits, independently maximally mixed imports (so $C_n=0$), $P_n\le Q_n$, and

$$
J_n\le\left\lfloor (n-1)h/2\right\rfloor.
$$

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
