# Exact seven-point rigidity and a finite switching test for minimal projective toric 2-designs

**Result with limited scope**

## Original problem

Let X ⊂ P(T^n) be a uniform 2-design with |X| = n(n−1)+1. Must X be a subgroup (necessarily up to translation, since the design property is translation invariant)?

Uniform weights; 2-design as defined in the source.

[§5 Conclusion, 'Minimal projective toric designs' (published Quantum 8, 1546 (2024))](https://arxiv.org/abs/2311.13479)

## Result

Multiplication by $x$ is unitary on functions on the seven design points. Its known columns send $x^{-1}\mapsto1$, $1\mapsto x$, $y\mapsto xy$, and $x^{-1}y^{-1}\mapsto y^{-1}$. In the remaining domain ordered as $(x,xy,y^{-1})$ and remaining range ordered as $(y,x^{-1},x^{-1}y^{-1})$, its unitary block is

$$
\begin{pmatrix}
a&0&b\\c&d&a\\d&e&0
\end{pmatrix},\qquad
(a,b,c,d,e)=(m_{2,-1},m_{1,-2},m_{3,0},m_{3,1},m_{3,2}).
$$

The zeros are each $m_{2,0}=0$. Orthogonality of its second and third columns gives $\overline d a=0$. If $a=0$, unit norm of the first row gives $|b|=1$, hence $xy^{-2}=1$ on the whole design, by equality in the triangle inequality and the presence of the identity point. Put $t=y$. If $d=0$, the second column gives $|e|=1$, so $x^3y^2=1$; put $t=x^{-1}y^{-1}$, giving $x=t^2$, $y=t^{-3}$. In either case the seven basis functions are exactly the powers $t^{-3},\ldots,t^3$ in some order. The $t$-values are distinct because they determine both coordinates. Orthogonality gives $\sum t^j=0$ for $j=1,\ldots,6$; Newton identities force their monic polynomial to be $T^7-c$. The identity point gives $c=1$. The image in $(x,y)$ is therefore a cyclic subgroup. For n=2 the same power-sum argument uses the three basis functions $1,t,t^{-1}$ and the moments 1 and 2. Dimension one is immediate.

Evidence · Author result awaiting independent confirmation.

[Browse topics](../README.md)
