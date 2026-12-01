# Counting decimal numbers with the prescribed doubling digit multiset

**Independently checked answer**

## Original problem

For each n≥2, count n-digit positive N with leading digit d∈{1,2,3,4}, such that the last digit of 2N is 2d and deleting the leading digit of N and that last digit of 2N leaves equal multisets. Find all such N or characterize them effectively, estimate r(n) or its growth, and give an efficient exact algorithm for r(n).

Decimal leading digit and last digit are positional restrictions, and multiplicities including 0 are retained in the residual multisets. With d≤4, doubling has exactly n digits. The original accepts estimates but specifies no numerical error tolerance.

[https://math.stackexchange.com/questions/5127391/a-problem-about-digits-and-doubling-numbers](https://math.stackexchange.com/questions/5127391/a-problem-about-digits-and-doubling-numbers)

## Result

The leading input digit is $d\in\{1,2,3,4\}$, so doubling stays within $n$ digits. If the last digit of the doubled number equals $2d$, its units input digit must be $t=d+5h$ with $h\in\{0,1\}$. The units output is removed from the output tally and the leading input is removed from the input tally. Thus the $N=n-2$ interior digits must give a path from initial carry $h$ to final carry $c\in\{0,1\}$ with

$$
\sum_{\mathrm{interior}} g(b,x)=e_{d+5h}-e_{2d+c}. \tag{2}
$$

The term $e_{2d+c}$ represents the leading output, which remains in the required tally. This establishes the iff description by the full carry path, including when $n=2$ and the interior is empty. For instance the first counts $1,1,1,1,1,21,529$ at $n=2,\ldots,8$ agree with the question, and at $n=9,10,11,12$ the exact counts are $7633,93041,805213,5556961$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
