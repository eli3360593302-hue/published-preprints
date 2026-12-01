# Three exact recurrences for the A204056 diagonal disjunction

**Independently checked answer**

## Original problem

Resolve all three signed empirical column recurrences at all stated sizes, including exact validity cutoff and minimal tail order. Mother original count once.

Positive n and physical fixed widths 3,4,5. Arrays over at most four colors 0..3 normalized by first occurrence. Each 3-by-3 window has all its three positions on the main diagonal equal, or all its three positions on the anti-diagonal equal, inclusive OR. Both can hold. No other restrictions. Running physical height n+2.

[A204056 mother, companion native signed recurrences A204049 (9), A204050 (26, n>27), A204051 (33, n>34), with source b-files.](https://oeis.org/A204056)

## Result

Exact published signatures for $w=3,4,5$ at every prescribed unbounded height; sharp least positive-index recurrence onsets 10, 28 and 35; minimum eventual orders 9, 26 and 33. These often permit a smaller transfer than propagating every pair of consecutive rows. The signatures are three parts of one mother family.

Evidence · Proof checked independently within the stated scope.

[Browse topics](../README.md)
