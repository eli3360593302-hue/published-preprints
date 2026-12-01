# Exact recurrences in both orientations of the A233217 complement-exclusion array

**Independently checked answer**

## Original problem

Prove all 13 explicitly reported empirical signed lags on their infinite domains, determine earliest legal starts and eventual minimum recurrence orders, and assess Barker companion claims.

Positive n-by-k arrays 0..5, complementary neighbors forbidden in H and antidiagonal directions only, with the native northwest/first-appearance requirements. Equality permitted.

[A233217 %F columns 1–7 and rows 1–6, A233211–16 and A233218–22 native signed companions.](https://oeis.org/A233217)

## Result

The recurrence ensures every later Hankel block is obtained from its predecessor by an invertible companion update because the last lag is nonzero. A lower order with any delayed onset would force all sufficiently late determinants of size d to be zero. This proves minimal eventual orders.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
