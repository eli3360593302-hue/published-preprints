# Hardin–McNeil A184548: the exact degree for every palette and width

**Independently checked answer**

## Original problem

Prove for every k,z and all n≥1 exact polynomial degree z*k+z(z+1)(z+5)/6, retaining binary source exact column polys and known Barker branch attributions; general local square size if natural.

n,k≥1, z≥0, (n+2)×(k+2) alphabet 0..z, every consecutive 3×3 has rows and columns lex weakly nondecreasing internally.

[Both empirical statements incl full z*k+z(z+1)(z+5)/6 arbitrary palette z and every column; A185477/A185435/A186096 specializations same original.](https://oeis.org/A184548)

## Result

**Theorem.** Fix $\ell\ge2$, physical width $W\ge\ell$, and largest label $z\ge0$. For height $n+\ell-1,\ n\ge1$, impose both weak lex orders on each consecutive $\ell\times\ell$ block. The exact count for every $n\ge1$ is a polynomial of degree

$$
D=z(W-\ell)+\binom{z+\ell}{\ell}-1.
$$

At $\ell=3,W=k+2$ this is $zk+z(z+1)(z+5)/6$, the full original conjecture. The binary eight printed columns and eight Barker fractions hold exactly. The width-five recurrence starts at positive index 7; the source's $n>5$ includes $n=6$, which requires the polynomial extrapolation $a(0)=31$ to hold.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
