# Positive finite duality gap with Douglas–Rachford shadow objective converging to the primal value

**Independently checked answer**

## Original problem

For every pair of closed, proper, convex f,g: R^n → R∪{+∞}, let p*=inf_x [f(x)+g(x)] and d*=sup_ν [−f*(ν)−g*(−ν)]. For γ>0 and z^0∈R^n, Douglas–Rachford splitting is x^{k+1/2}=Prox_{γf}(z^k), x^{k+1}=Prox_{γg}(2x^{k+1/2}−z^k), z^{k+1}=z^k+x^{k+1}−x^{k+1/2}. The source proves that DRS "works" when strong duality holds (p*=d*∈[−∞,∞]). Conjecture: if strong duality fails, i.e. d*<p*, then every DRS run fails, in the sense that liminf_{k→∞}[f(x^{k+1/2})+g(x^{k+1})] < p* (strict). Equivalently, strong duality is necessary and sufficient for DRS to work.

Finite dimension; f,g closed proper convex; any γ>0 and any starting point; failure measured by the liminf of the objective along the iterates being strictly below p*.

[Section 1 (Introduction, conjecture) and Section 6 (empirical evidence, low-dimensional pathological families)](https://arxiv.org/abs/1801.06618v3)

## Result

The closest example is the original §6 author experiment, taken there from [17], with a symmetric exponent $\sqrt{xy}$ and constraint $y=0$. The author reports an interior shadow limit between the dual and primal values in that experiment. The counterexample changes the exponent to an asymmetric weighted geometric mean, and verifies the limit by the exact proximal recursion. The other original §6 SDP case solved in supports the conjecture for one fixed pair and has a separate proof. Related work [arXiv:1706.02374](https://arxiv.org/abs/1706.02374) analyzes minimal-displacement information and detection certificates. Bauschke–Moursi et al. [arXiv:2106.11547](https://arxiv.org/abs/2106.11547), §§1.2–1.3 and 5–6, treats shadow convergence through solvability of normal problems, without this finite-positive-gap objective counterexample. Checked original, journal, author pages, related arXiv and Math. Programming works and exact-ID/phrase/unequal-powers searches including public source repositories and Lean. The existing positive gap construction at the level of the objective does not alone decide its DRS trajectory.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
