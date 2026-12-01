# Five-variable counterexample to the Gaussian faithlessness conjecture

**Mathematics checked, prior coverage under review**

## Original problem

Let G be a DAG with node set [n], let i,j be distinct nodes, and let K be a subset of [n] excluding i and j such that i and j are not d-separated by K in G. Let M_G be the Gaussian linear structural-equation model on G, and let M_{G,i ⟂⟂ j|K}={Sigma in M_G: X_i ⟂⟂ X_j | X_K under the centered Gaussian distribution with covariance Sigma}. Write global(G)={A ⟂⟂ B | C: A,B,C are pairwise disjoint subsets of [n] and A and B are d-separated by C in G}. Is every singleton CI statement a ⟂⟂ b | C, for distinct a,b in [n] and C subset of [n] excluding a,b, that holds for every Sigma in M_{G,i ⟂⟂ j|K} derivable from global(G) union {i ⟂⟂ j | K} using, for all distinct r,s,t in [n] and L subset of [n] excluding r,s,t, the four Gaussian gaussoid rules: r ⟂⟂ s|L and r ⟂⟂ t|sL imply r ⟂⟂ t|L and r ⟂⟂ s|tL; r ⟂⟂ s|tL and r ⟂⟂ t|sL imply r ⟂⟂ s|L and r ⟂⟂ t|L; r ⟂⟂ s|L and r ⟂⟂ t|L imply r ⟂⟂ s|tL and r ⟂⟂ t|sL; and r ⟂⟂ s|L and r ⟂⟂ s|tL imply r ⟂⟂ t|L or s ⟂⟂ t|L? This is known to hold when G has four nodes.

As in the cited section of the paper; the draft statement above is the catalogue formalization (check against the paper before claiming).

[Section 5, Implications in Gaussian Almost-Graphical CI Models; quote: "Conjecture 5.1. Let G be a DAG and i ⊥⊥ j|K be a conditional independence statement such that i ̸⊥G j|K. If a ⊥⊥ b|C holds for all Σ ∈ MG,i⊥⊥j|K, then a ⊥⊥ b|C is implied by app…](https://arxiv.org/abs/2404.05306)

## Result

Take precisely the five arrows $1\to4,2\to4,3\to4,1\to5,4\to5$. With independent centred nondegenerate Gaussian noises, write $X_i=\epsilon_i$ for $i=1,2,3$ and

$$
X_4=aX_1+bX_2+cX_3+\epsilon_4,\qquad X_5=dX_1+eX_4+\epsilon_5.
$$

Every $a,b,c,d,e\in\mathbb R$ and positive diagonal noise variances are permitted. Set $v_i=\operatorname{Var}\epsilon_i>0$ and $C$ equal either to the empty set or to $\{3\}$. All the following Gaussian conditional covariances are deterministic. Independence of the roots gives

$$
\sigma_{24\mid C}=bv_2,\qquad
\sigma_{25\mid C}=ebv_2,\qquad
\sigma_{45\mid C}=ad v_1+e\sigma_{44\mid C},\qquad
\sigma_{55\mid C}=d^2v_1+2dea v_1+e^2\sigma_{44\mid C}+v_5.
$$

In particular,

$$
\sigma_{55\mid C}\ \sigma_{24\mid C,5}
 =bv_2(\sigma_{55\mid C}-e\sigma_{45\mid C})
 =bv_2\big[v_5+d(d+ea)v_1\big].
$$

The denominators are strictly positive, including when $C=\{3\}$. The right side is the same for both $C$. Thus $2\perp4\mid35$ implies $2\perp4\mid5$ at every admissible covariance (indeed there is equivalence). The added statement is not a graphical separation because of the direct arrow $2\to4$. Both equalities can hold when every arrow coefficient is nonzero, for example $v_i=1$, $a=-2$ and $b=c=d=e=1$.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
