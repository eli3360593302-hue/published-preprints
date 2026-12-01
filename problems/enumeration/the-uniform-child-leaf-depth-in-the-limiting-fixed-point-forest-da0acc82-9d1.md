# The uniform-child leaf depth in the limiting fixed-point forest

**Independently checked answer**

## Original problem

Determine the distribution of the number of steps to a leaf when repeatedly choosing a uniformly random child in the local limit tree.

The original Poisson-based rooted directed local limit, bumps and labels as specified, uniform among all currently available children at each step. Annealed over tree and path choices.

[Johnson–Schilling–Slivken, Local limit of the fixed point forest, Electron J Probab 22 (2017) #18, DOI 10.1214/17-EJP36, published Question 6.3 p24. Tree Definition §1.2 and left/right paths §5.](https://arxiv.org/pdf/1605.09777v3#page=24)

## Result

This answers [Johnson–Schilling–Slivken, *Local limit of the fixed point forest*, Question 6.3, EJP 22 (2017) paper 18, p. 24](https://arxiv.org/pdf/1605.09777v3#page=24). At each visited vertex choose one of its children uniformly, and let $L$ be the number of steps until reaching a vertex with no children. The tree has the prescribed distribution of Definition 2.4. The probability below includes the randomness in the point processes and in the child choices. We give explicit finite-dimensional integrals for the entire distribution and finite rational coefficients with a uniform factorial error bound for every probability.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
