# The four Showcase Showdown thresholds

**Independently checked answer**

## Original problem

For every integer n>=2, consider the no-information unlimited-spin Showcase Showdown game in which each of n players independently and repeatedly adds U[0,1] spins to an initial total 0, uses a greed threshold t in (0,1) by continuing while the current total is at most t, and receives final score 0 if a spin makes the total exceed 1 and otherwise stops with the first total exceeding t. The player with the largest final score wins; a global all-zero outcome has no payoff in the non-constant-sum game (whose winner is paid 1 externally) and in the zero-sum game (whose winner receives 1, funded equally by the other n-1 players), while in the asymmetric constant-sum game it is won by a designated advantaged player. Let alpha_n be the unique root in (0,1) of (1+e^x(x-1))^(n-1)=[1-(1+e^x(x-1))^n]/(n e^x), and let gamma_n be the unique root in (0,1) of (1+e^x(x-1))^(n-1)=1/[1+e^x(n-1)]; these are the symmetric Nash thresholds in the first two games. Let (epsilon_n,delta_n), with 0<=epsilon_n<delta_n<=1, be the unique solution of (1+e^x(x-1))^(n-2)=[e^y(-1+(1+e^x(y-1))^n)+n e^x]/[n e^x(1+e^y(y-1))(1+e^x(n-2+x))] and (1+e^x(x-1))^(n-1)=e^(-x)[n e^x(e^x(y-1)+1)^(n-1)+(e^x(y-1)+1)^n-1]/(n y); these are respectively the common Nash threshold of the n-1 disadvantaged players and the Nash threshold of the advantaged player in the asymmetric game. Is it true that epsilon_2 is the smallest of {alpha_2,gamma_2,epsilon_2,delta_2} and gamma_2 is the largest, whereas for every integer n>=3, epsilon_n is the smallest and delta_n is the largest of {alpha_n,gamma_n,epsilon_n,delta_n}?

Thresholds are unique roots in (0,1) of explicit equations (source).

[Section 7, Conclusions and future perspectives](https://arxiv.org/abs/2504.08822)

## Result

$\epsilon_2$ is strictly smallest and $\gamma_2$ strictly largest, and for every integer $n\ge3$, $\epsilon_n<\alpha_n<\gamma_n<\delta_n$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
