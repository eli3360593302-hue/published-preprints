# The largest components of the fixed-point forest

**Independently checked answer**

## Original problem

How many initial permutations are sent to the identity by McKinley's head-to-home shift? Give an exact count or a substantive improved bound, and where possible determine the normalized asymptotic asked by JSS. Account for broad JSS component-comparison clause distinctly.

Every permutation in S_n, iterative first-card insertion at its own index until 1 is front, exact identity target. Uniform initial law for asymptotic.

[Parlett, Fixed Point Homing Shuffles, DMTCS 27(1) #9 (2025), §7 Question 1 p14; JSS EJP 22 #18 Q6.1 p24; McKinley 2015 §4 Theorem23 and Propositions24–25 pp18–19.](https://arxiv.org/pdf/2410.22548#page=14)

## Result

The rule moves the current first label $x>1$ to absolute position $x$; positions $2,\ldots,x$ shift one step left. The process stops when 1 is first. A card that is to the right of 1 never becomes first and its position is nonincreasing thereafter. Its relative order with other cards already to the right of 1 never changes. Thus we can speak of exits, namely the first moves that take active cards from before 1 to behind it. If $x$ exits and a larger $y>x$ exits later, $x$ has position at most $x$ just before $y$ is played and is shifted farther left by that move. It cannot be fixed at the base. Conversely when exits are decreasing, an exited $x$ can never be shifted by any later move: the position of 1 is now below $x$, so any later played value $>x$ would be an out-of-order exit. All exiting cards therefore stay fixed; the other cards fill the complementary positions correctly exactly when their preserved relative order is increasing. This proves the old criterion and will also justify the failure tests used below.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
