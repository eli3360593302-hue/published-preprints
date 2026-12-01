# Exact sequential and smaller arbitrary-order error constants for deformable butterfly factorization

**Independently checked answer**

## Original problem

Let L >= 1 and let \arch=(\pi_\ell)_{\ell=1}^L be a chainable butterfly architecture over R or C: each \pi_\ell=(a_\ell,b_\ell,c_\ell,d_\ell) has positive-integer entries and specifies factors X_\ell of size a_\ell b_\ell d_\ell by a_\ell c_\ell d_\ell with supp(X_\ell) contained in supp(I_{a_\ell}\otimes 1_{b_\ell\times c_\ell}\otimes I_{d_\ell}); consecutive factor sizes are compatible, and, for every 1 <= \ell < L, a_\ell c_\ell/a_{\ell+1}=b_{\ell+1}d_{\ell+1}/d_\ell is a positive integer, a_\ell divides a_{\ell+1}, and d_{\ell+1} divides d_\ell. For every compatible target matrix A, define E^\arch(A)=min{||A-X_1\cdots X_L||_F : X_\ell has pattern \pi_\ell for all 1 <= \ell <= L}. The proposed modified hierarchical butterfly algorithm is proved to return factors with error at most (max(L,2)-1)E^\arch(A) for an arbitrary permutation of the L-1 successive two-factor splits, and at most sqrt(max(L,2)-1)E^\arch(A) when that permutation is (1,...,L-1). Are these respective architecture-only constants tight; if either is not, can the guarantee for the proposed algorithm be sharpened by refined analysis, or does another butterfly-factorization algorithm achieve a strictly smaller constant in the corresponding bound uniformly for all such A?

[Section 9](https://arxiv.org/abs/2411.04506)

## Result

Every chainable architecture of depth L≥1 over R or C, arbitrary matrix, all split orders and minimizing choices of Algorithm 4, with the source's unchanged redundancy reduction at §6.1. The depth-only monotone-order constant in (23) is exact at every depth, in both directions of monotone order. For every L≥3 the arbitrary-order constant in (22) admits a strict reduction for the same algorithm, to \sqrt{2}\lfloor(L-1)/2\rfloor+((L-1)\bmod 2). L=1,2 remain exactly 1. This answers both the original tightness question and its conditional sharpening question.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
