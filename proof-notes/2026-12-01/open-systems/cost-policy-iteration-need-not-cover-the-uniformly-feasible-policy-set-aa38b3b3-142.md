# Cost policy iteration need not cover the uniformly feasible policy set

[Research question card](../../../problems/open-systems/cost-policy-iteration-need-not-cover-the-uniformly-feasible-policy-set-aa38b3b3-142.md)

## Original problem

Let (X,A,P,R,C) be a discounted CMDP with finite state set X, finite action set A, nonempty admissible-action sets A(x), and deterministic stationary policies Π. For π∈Π, let J^π(x)=E[∑_{k=0}^∞ β^k C(X_k,π(X_k))|X_0=x], with β∈(0,1), and fix a threshold policy π_c∈Π; define Φ(π_c)={g∈Π:J^g(x)≤J^{π_c}(x) for every x∈X}. Generate π_1=π_c,π_2,...,π_n by policy iteration applied to the cost MDP (X,A,P,C), so that J^{π_c}≥J^{π_2}≥...≥J^{π_n} pointwise. For each π_t, set α_{π_t}(x)={a∈A(x):C(x,a)+β∑_{y∈X}P_{xy}^aJ^{π_t}(y)≤J^{π_c}(x)} and Π_{π_t}={g∈Π:g(x)∈α_{π_t}(x) for every x∈X}. Does ∪_{t=1}^n Π_{π_t}=Φ(π_c), i.e. do these induced policy sets cover all uniformly π_c-feasible policies?

[Section III.A](https://arxiv.org/abs/2308.03297)

## Result

Cost policy iteration need not cover the uniformly feasible policy set.

With the source's own two slack choices, neither induced union need cover all uniformly feasible deterministic stationary policies, even when exact cost policy iteration reaches the optimum in one strict improvement. The induced sets can also miss the unique constrained reward optimum by an arbitrary reward gap. With the card's fixed-threshold rule, complete exact cost policy iteration does guarantee coverage as an inclusion, but the union can strictly contain the feasible set.

## Proof and verification

Hyeong Soo Chang, [*Approximate Constrained Discounted Dynamic Programming with Uniform Feasibility and Optimality*, arXiv:2308.03297v1, Section III.A](https://arxiv.org/pdf/2308.03297v1#page=9). The coverage suggestion is at the end of page 10 of the PDF. The author's sets are defined on page 9, Eq. (2), with two specified slack rules. the problem statement also asks equality for a fixed-right-hand-side relaxation of Eq. (2).

**Scope.** With the source's own two slack choices, neither induced union need cover all uniformly feasible deterministic stationary policies, even when exact cost policy iteration reaches the optimum in one strict improvement. The induced sets can also miss the unique constrained reward optimum by an arbitrary reward gap. With the card's fixed-threshold rule, complete exact cost policy iteration does guarantee coverage as an inclusion, but the union can strictly contain the feasible set.

## 1. Exact original failure under both slack choices

Let $X=\{x,y\}$ with all transitions deterministic and $\beta=1/2$. The threshold policy $c$ uses a self-loop costing $1/2$ at each state. At $x$ the other actions are $o_x$, moving to $y$ at cost $0$, and $g_x$, moving to $y$ at cost $1$. At $y$ there is one additional action $o_y$, a self-loop at cost $0$. There are no other actions. Thus $J^c=(1,1)$, $J^o=(0,0)$ for $o=(o_x,o_y)$, and $J^g=(1,0)$ for $g=(g_x,o_y)$. In particular $g$ is uniformly $c$-feasible.

One step of exact policy iteration from $c$ chooses $o$ uniquely at both states: action costs plus discounted continuation are $1,1/2,3/2$ at $x$ for $c_x,o_x,g_x$, and $1,1/2$ at $y$ for $c_y,o_y$. At $o$ the greedy policy stays at $o$, again uniquely.

The exact source test for the branch at $x$ is
$$
C(x,a)+\beta P_aJ^\pi(x)\le J^\pi(x)+\Theta^\pi(x),
\qquad \Theta^\pi=0
\quad\hbox{or}\quad
\Theta^\pi=(1-\beta)(J^c-J^\pi).
$$
Here $P_aJ^\pi(x)$ denotes the expected next-state value under the row for $a$ at state $x$. For $g_x$ at $c$, the left side is $3/2$ and the right side $1$ for both choices. At $o$ the left side is $1$ and the right side $0$ or $1/2$. Thus $g$ is absent from the entire union under either choice, even if the now constant optimal tail is included. This also refutes coverage for any fixed choice switching between the two slack rules by state or iteration.

To see the failure in objective value, assign any $M>0$ in immediate reward to $g_x$ and zero to all other actions, with arbitrary reward discount $\gamma\in(0,1)$ and initial state $x$. Policy $g$ is then the unique uniformly feasible policy attaining reward $M$ at $x$. Indeed $g_x$ with $c_y$ has value $1+\beta J^c(y)>1$ for the cost at $x$; every policy without $g_x$ has zero reward. All policies in the source union have zero reward. This concerns the representational coverage of the union, independently of whether an external multi-policy improvement operator might step outside it.

## 2. Exact card formulation

The card's relaxed rule uses $C(x,a)+\beta P_aJ^\pi(x)\le J^c(x)$. Write $T_hv=C_h+\beta P_hv$. The induced sets are nested along decreasing cost values and their union equals the final induced set. If the cost iteration is carried to optimality, its final value $J^*$ satisfies $J^*\le J^h$ for every stationary policy $h$. For $h\in\Phi(c)$,
$$
T_hJ^*\le T_hJ^h=J^h\le J^c,
$$
so $h$ is in the final induced set. An early truncated chain need not cover: the initial cost policy $c$ alone misses $g$ in the preceding example.

Equality with the feasible set still fails after convergence. Take one state, three self-loop actions of costs $0,1,3/2$, $\beta=1/2$, and the cost $1$ action as $c$. Then $J^c=2$. The unique cost-greedy action of cost $0$ is optimal and the last induced set contains the cost $3/2$ action because its continuation at $J^*=0$ is zero. Iterating that action costs $3>2$, violating feasibility. The difference is the use of the threshold on the right, which corresponds to $\Theta^\pi=J^c-J^\pi$, not either stated source choice except where the gap vanishes.

## 3. Additional scope of the slack estimate

For variable slack, the consequence of Eq. (2) is $J^h-J^\pi\le (I-\beta P_h)^{-1}\Theta^\pi$: subtract $J^\pi$, then use the nonnegative geometric resolvent. Replacing that resolvent by $\Theta^\pi(x)/(1-\beta)$ pointwise is generally invalid. For example choose threshold self-loop costs $1/2$ at $x$, $1$ at $y$, and use optimal zero-cost self-loops at both states. A test policy goes from $x$ to $y$ at cost $1/2$ and self-loops at $y$ at cost $1$. It passes the source consumable-slack rule at the optimal reference, with endpoint allowances $(1/2,1)$, yet its actual cost at $x$ is $3/2>1=J^c(x)$. This is separate from the missed-feasible-policy example and does not enter it. A constant slack $\theta$ does yield the paper's pointwise expression because $P_h\mathbf1=\mathbf1$.

## Prior comparison

Chang's earlier multipolicy work and policy-set iteration concern unconstrained value improvement or set-chain models. They do not decide Eq. (2) coverage for the deterministic stationary uniformly threshold-feasible set. The author university [journal record](https://scholarworks.sogang.ac.kr/item/0498b79e-7979-45f8-bf0a-8f3a0a42ca8f) identifies the shorter IEEE TAC 70(6), 4031–4036 (DOI 10.1109/TAC.2024.3523847). Its full text was not available in the inspected route. Research and correction claims here bind to the public arXiv v1, whose Eq. (2) and coverage paragraph were checked. Searches with the identifier, article title, uniform feasibility and multipolicy terms, and GitHub/Lean did not surface these exact coverage examples.
