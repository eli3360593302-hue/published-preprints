# Low-weight support exclusions for Kasai's C10 code

**Result with limited scope**

## Original problem

Determine d=min(d_X,d_Z) for Kasai’s exact C10 affine-lift CSS code, P=768, seed 17592239305062458, n=9216, k=4612. Current primary and independently replayed evidence restricts it to 20,22,24.

[C10 catalog seed 17592239305062458; Kasai arXiv:2604.15307v1; QArena #2](https://qarena.ai/b/lightop/leaderboard?i=c10-9216)

## Result

For the catalogued C10 code of length 9,216 and dimension 4,612, neither the X nor the Z check has a nonzero zero-syndrome vector of weight at most 22 supported on at most three affine column blocks. In the separate class with fixed column-block pairings in each check row and a connected pairing graph, weight 22 is excluded and weight 20 requires ten active blocks carrying exactly two coordinates each. The unrestricted weights 20 and 22 remain unresolved.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
