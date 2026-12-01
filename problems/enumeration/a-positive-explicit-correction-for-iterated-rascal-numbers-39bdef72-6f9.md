# A positive explicit correction for iterated rascal numbers

[Read the full proof](../../proof-notes/2026-12-01/enumeration/a-positive-explicit-correction-for-iterated-rascal-numbers-39bdef72-6f9.md)

**Independently checked answer**

## Original problem

Prove the determinant E(n,k,j)=R_j(n,k)R_j(n−2,k−1)−R_j(n−1,k)R_j(n−1,k−1) is nonnegative on all meaningful interior cells, give explicit formula if possible and settle boundary convention. Strict legal negative example would refute.

n≥2, 0≤k≤n, j≥1. Generalized rascal array with R_j(n,k)=∑_{r=0}^j binom(k,r)binom(n−k,r), exact definitions from JIS. Inclusive endpoint typography must be handled using original boundary values, not taken alone as disproof.

[Gibbs and Miceli, JIS 27 (2024) 24.8.2, last Conj.25, compared with Fleron and the generalized binary model.](https://cs.uwaterloo.ca/journals/JIS/VOL27/Miceli/miceli9.pdf#page=20)

## Result

Equation (1) holds with an explicit $E\ge0$ throughout the displayed range $n\ge2,0\le k\le n,j\ge1$, including the boundary values of the paper. The fraction in the original form holds at every interior position $1\le k<n$, and the outer entries are the separately prescribed $1$'s. In the interior the correction is a positive integer, grows strictly with the cap until saturation, and equals $1$ at $j=1$.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
