# 27408 · The sharp uniform threshold for Stirling-column log-convexity

**Independently checked answer**

## Original problem

For every integer k≥2 and n≥floor((e−1)k), prove that c(n,k)^2≤c(n−1,k)c(n+1,k), where c is the ordinary unsigned Stirling number of the first kind. Verify the claimed sharpness in the precise sense that lowering the proposed uniform threshold by one fails for some k.

Ordinary unsigned c(n,k)=[x^k] x(x+1)...(x+n−1), integers k≥2 and n in the stated range. A valid disproof must be an exact negative centered Turán comparison at some n≥floor((e−1)k). The author comment on possibly earlier transition in certain individual columns is a stronger different claim.

[René Gy, A question about the columns in the triangle of Stirling numbers of the first kind, Math Stack Exchange question 5149932, displayed threshold and sentence immediately after it.](https://math.stackexchange.com/questions/5149932/)

## Result

The inequality holds strictly at every original $(n,k)$. The example $k=3,\ n=\lfloor3\beta\rfloor-1=4$ violates it. More precisely, for every $k\ge2$ the transition index $N_k$ belongs to $\{\lfloor\beta k\rfloor-1,\lfloor\beta k\rfloor\}$. Thus $\beta$ is the optimal leading constant as well. As $k\to\infty$, the natural density of the earlier transition is $\beta^2-\beta/2-2$, and the complementary density is that of the later transition.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
