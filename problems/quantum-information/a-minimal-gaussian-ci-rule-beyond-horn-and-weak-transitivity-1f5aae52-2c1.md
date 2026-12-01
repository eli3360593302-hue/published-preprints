# A minimal Gaussian CI rule beyond Horn and weak transitivity

**Independently checked answer**

## Original problem

Exhibit a minimal valid inference rule for regular positive-definite Gaussian CI over R that is not logically implied by the valid Horn rules together with weak transitivity (G.iv), or show that the Horn-plus-weak-transitivity system is complete.

Finite ground set, atomic pairwise CI facts (ij|K), positive-definite covariance matrices over R, arbitrary finite conjunction of antecedents and finite disjunction of consequents; Horn rules use singleton consequents (conjunctions can be split).

[Tobias Boege, Geometry and Inference of Gaussian Conditional Independence, Conjecture 7.7, printed p.128; deposited alternate https://d-nb.info/1261439422/34](https://d-nb.info/1261439422/34)

## Result

A minimal Gaussian CI rule beyond Horn and weak transitivity.

**Answer.** With $S=\{2,3,4\}$ and $T=\{1,5\}$, the following five-variable rule settles the original conjecture:

$$
\left[\bigwedge_{\{i,j\}\subset S}(ij\mid\varnothing)\right]
\wedge
\left[\bigwedge_{\{i,j\}\subset S}(ij\mid T)\right]
\quad\Longrightarrow\quad
(12\mid\varnothing)\ \vee\ (13\mid\varnothing)\ \vee\ (14\mid\varnothing).
\tag{1}
$$

All pairs in the conjunction are unordered pairs of distinct indices.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
