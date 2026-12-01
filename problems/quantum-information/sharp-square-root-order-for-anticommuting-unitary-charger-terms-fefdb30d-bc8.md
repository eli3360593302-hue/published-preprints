# Sharp square-root order for anticommuting unitary charger terms

**Result with limited scope**

## Original problem

Determine the asymptotic order of F(k_B)=sup ∥[H_B,H_C]∥/(k_C^eff g_B∥H_C∥) for a k_B-local not-necessarily-commuting qubit battery, all system sizes and nonzero denominators. Does the worst case grow linearly, at the square-root scale, or at intermediate order?

H_B=Σ_X h_X, supplied decomposition with |X|≤k_B and g_B=max_iΣ_{X∋i}∥h_X∥. Supplied H_C decomposition labels battery-active sites, max k_C^eff; allow finite auxiliary system as in Mathew's parity-even fermionic charger, and compute total H_C operator norm on battery plus auxiliary. No sums of charger term norms in denominator. Ask instantaneous commutator norm, not dynamics from a restricted initial product state. Battery-only charger without auxiliary is a narrower variant.

[IQOQI Open Quantum Problems, PO4, Statement and Caveat](https://openquantumproblems.com/np/PO4)

## Result

Sharp square-root order for anticommuting unitary charger terms.

Any $k_B$-local qubit battery $H_B=\sum_X h_X$ with its supplied $g_B$-extensive decomposition, and any supplied charger $H_C=\sum_{j} a_jQ_j$ with at most one battery-active site per term, where $Q_j$ are mutually anticommuting Hermitian involutions (arbitrary auxiliary interactions are allowed). Then

$$
\|[H_B,H_C]\|\le 2 g_B\sqrt{k_B}\,\|H_C\|.
$$

Mathew's original matching example supplies the matching square-root lower order in this class. This is a partial result for the unrestricted [OQP PO4](https://openquantumproblems.com/np/PO4), which also permits charger terms that do not anticommute and arbitrary effective locality. In particular it does not bound the unrestricted $F(k_B)$ by $O(\sqrt{k_B})$.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
