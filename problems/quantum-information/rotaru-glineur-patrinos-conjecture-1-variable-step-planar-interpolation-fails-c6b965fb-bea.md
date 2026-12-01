# Rotaru–Glineur–Patrinos Conjecture 1 — variable-step planar interpolation fails

**Independently checked answer**

## Original problem

Let L>0, μ<0, κ=μ/L, N be a positive integer, and let γ_0,…,γ_{N−1} be predefined stepsizes satisfying 1<γ_iL≤γ̄L_1(κ):=3/(1+κ+sqrt(1−κ+κ²)) for every i. For gradient descent x_{i+1}=x_i−γ_i∇f(x_i) on a bounded-below f:R²→R in F_{μ,L}, where (L/2)||x||²−f(x) and f(x)−(μ/2)||x||² are convex, is there an f and a trajectory whose triplets (x_i,g_i,f_i):=(x_i,∇f(x_i),f(x_i)) satisfy, for some U>0, ||g_i||²=U² for i=0,…,N; <g_i,g_{i+1}>/U²=c_i:=[1+(1−γ_iμ)(1−γ_iL)]/[2−γ_iL−γ_iμ] for i=0,…,N−1; g_{i+1}=R((-1)^{i+1} arccos(c_i))g_i, where R(θ) is planar rotation by θ; and f_i=f_N+(U²/(2L))sum_{j=i}^{N−1}[γ_jL(2−γ_jL)(2−γ_jμ)/(2−γ_jL−γ_jμ)]? Equivalently, can these prescribed triplets be F_{μ,L}-interpolated so that (1/(2L))min_{0≤i≤N}||∇f(x_i)||²=(f(x_0)−f(x_N))/sum_{i=0}^{N−1}[γ_iL(2−γ_iL)(2−γ_iμ)/(2−γ_iL−γ_iμ)], thereby establishing tightness in this stepsize range?

[Section 2.4, Performance bounds for non-strongly convex functions and variable stepsizes](https://arxiv.org/abs/2406.17506v2)

## Result

To replay an enclosure by hand, replace each positive square root $\sqrt{u}$ by $[m/10^{12},(m+1)/10^{12}]$, where $m=\operatorname{isqrt}(\lfloor10^{24}u\rfloor)$. Apply interval addition, subtraction, and the minimum and maximum of the four endpoint products for multiplication in the formulas above. The signs and arithmetic are strict. For example, writing $a=g_0\cdot g_2$, $b=g_0\cdot g_3$, and $c=g_1\cdot g_3$, the three relevant slacks reduce to
$$
 S_{20}=\frac{23a}{22}-\frac{51568219}{62405200},\quad
 S_{30}=\frac{69a}{44}+\frac{23b}{22}+\frac{101c}{1100}-\frac{5721556563}{3120260000},\quad
 S_{31}=\frac{1101c}{1100}-\frac{1857458613}{3120260000}.
$$
One strictly negative pair is sufficient for each row. The alternating row refutes Conjecture 1 as stated, and using all four rows also excludes any exact planar extremizer at these steps even without the alternating ansatz. The higher-dimensional optimal value and whether equality is approached without a planar extremizer are separate questions.

Evidence · Counterexample checked independently within the stated scope.

[Browse topics](../README.md)
