# Both asymmetric Showcase Showdown thresholds increase with the player count

**Independently checked answer**

## Original problem

For every integer n>1, consider the no-information n-player Showcase Showdown game in which each player repeatedly adds independent Uniform[0,1] spins to an initial total 0, may stop after any spin, and receives final score 0 if the total exceeds 1; otherwise the final score is the stopped total. The highest final score wins, and if all final scores are 0 the designated advantaged player A_n wins. A threshold strategy with threshold kappa in (0,1) continues until the running total exceeds kappa. Let (epsilon_n,delta_n), with delta_n>epsilon_n, be the unique solution (x,y) in [0,1]x[0,1] of (1+e^x(-1+x))^(n-2)=[e^y(-1+(1+e^x(-1+y))^n)+ne^x]/[ne^x(1+e^y(-1+y))(1+e^x(-2+n+x))] and (1+e^x(-1+x))^(n-1)=e^(-x)[ne^x(e^x(y-1)+1)^(n-1)+(e^x(y-1)+1)^n-1]/(ny); these are respectively the Nash thresholds of each non-advantaged player and of A_n. Prove that epsilon_{n+1}>epsilon_n and delta_{n+1}>delta_n for every integer n>1.

[Section 7](https://arxiv.org/abs/2504.08822)

## Result

For every integer $n\ge2$ and for the original Lemma 9 system (18), both $\epsilon_{n+1}>\epsilon_n$ and $\delta_{n+1}>\delta_n$. No bound on the number of players is required.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
